"""Events with one very hard jet, from collision data or simulation: reconstructed jets and visible K0_S and Lambda candidates.

python -m jetscope.collide OUTDIR RECORD MAXEVENTS [--processes 3]

Only reconstructed quantities are read, so data and simulation go through the same lines of code.
"""
import argparse
import json
import multiprocessing as mp
import os
import time
import urllib.request

import awkward as ak
import numpy as np
import uproot
from uproot import AsDtype, AsJagged

from .read import PIECE, RECO, energy_fractions, four, read
from .strange import VERTICES, candidates

HARD = 500.0


def identity(tree, lo, hi):
    """Run, luminosity section and event number (offsets 35, 39, 43 of the 129-byte block)."""
    raw = tree["EventAuxiliary"].array(AsJagged(AsDtype("u1")), entry_start=lo, entry_stop=hi)
    t = np.stack([np.asarray(x, "u1") for x in raw])
    assert t.shape[1] == 129, "unexpected layout of EventAuxiliary"
    f = lambda a, n, kind: t[:, a:a + n].copy().view(kind).ravel()
    return f(35, 4, ">u4").astype("i4"), f(39, 4, ">u4").astype("i4"), f(43, 8, ">u8").astype("i8")


def piece(tree, lo, hi):
    jet = four(tree, RECO, lo, hi)
    n = ak.num(jet["pt"])
    f = energy_fractions(tree, n, lo, hi)
    jet.update({k: ak.unflatten(f[:, i], n) for i, k in enumerate(("e_charged", "e_neutral", "e_photon", "e_electron", "e_muon"))})
    jet = ak.zip(jet)
    keep = ak.to_numpy(ak.fill_none(ak.any((jet.pt > HARD) & (abs(jet.eta) < 2.4), axis=1), False))
    number = np.where(keep, np.cumsum(keep) - 1, -1)
    run, lumi, event = identity(tree, lo, hi)
    out = {"event.run": run[keep], "event.lumi": lumi[keep], "event.event": event[keep]}
    for k in "XYZ":
        v = read(tree, VERTICES, "obj.position_.fCoordinates.f" + k, lo, hi)
        out[f"event.v{k.lower()}"] = ak.to_numpy(ak.fill_none(ak.firsts(v), 0.0)).astype("f4")[keep]
    out["event.vertices"] = ak.to_numpy(ak.num(v)).astype("i2")[keep]
    jet = jet[keep]
    jet = jet[jet.pt > 20]
    out["jet.event"] = np.repeat(np.arange(keep.sum(), dtype="i4"), ak.to_numpy(ak.num(jet)))
    out.update({f"jet.{k}": ak.to_numpy(ak.flatten(jet[k])).astype("f4") for k in jet.fields})
    for short, name in (("K", "Kshort"), ("L", "Lambda")):
        c = candidates(tree, name, lo, hi)
        c["event"] = number[c["event"] - lo].astype("i4") if len(c["event"]) else c["event"]
        ok = (c["event"] >= 0) & (c["pt"] > 0.5) & (np.abs(c["eta"]) < 1.9)
        out.update({f"{short}.{k}": v[ok] for k, v in c.items()})
    return out


def work(job):
    url, lo, path = job
    if os.path.exists(path):
        return path, -1, 0
    message = ""
    for attempt in range(5):
        try:
            with uproot.open(url, timeout=90) as f:
                tree = f["Events"]
                hi = min(tree.num_entries, lo + PIECE)
                if lo >= hi:
                    return path, 0, 0
                step = PIECE >> attempt
                chunks, base = [], 0
                for a in range(lo, hi, step):
                    c = piece(tree, a, min(a + step, hi))
                    for k in ("jet.event", "K.event", "L.event"):
                        c[k] = c[k] + base
                    base += len(c["event.run"])
                    chunks.append(c)
            np.savez_compressed(path + ".tmp.npz", events=hi - lo, first=lo, **{k: np.concatenate([c[k] for c in chunks]) for k in chunks[0]})
            os.replace(path + ".tmp.npz", path)
            return path, hi - lo, base
        except AssertionError:
            raise
        except Exception as e:
            message = repr(e)[:160]
            print("retry", path, attempt, message, flush=True)
            time.sleep(3 * (attempt + 1))
    return path, "FAILED " + message, 0


def record(number, folder):
    """Record of the portal, kept on disk because the portal can take a minute to answer."""
    path = os.path.join(folder, f"record_{number}.json")
    if not os.path.exists(path):
        meta = json.load(urllib.request.urlopen(f"https://opendata.cern.ch/api/records/{number}", timeout=180))["metadata"]
        with open(path, "w") as f:
            json.dump(meta, f)
    with open(path) as f:
        return json.load(f)


def main():
    p = argparse.ArgumentParser()
    p.add_argument("outdir"), p.add_argument("record"), p.add_argument("maxevents", type=int), p.add_argument("--processes", type=int, default=3)
    a = p.parse_args()
    out = os.path.join(a.outdir, a.record)
    os.makedirs(out, exist_ok=True)
    meta = record(a.record, a.outdir)
    files = [f for index in meta["_file_indices"] for f in index["files"]]
    per_event = sum(f["size"] for f in files) / meta["distribution"]["number_events"]
    jobs, events = [], 0
    for i, f in enumerate(files):
        for lo in range(0, int(1.15 * f["size"] / per_event) + PIECE, PIECE):
            if events < a.maxevents:
                jobs.append((f["uri"], lo, f"{out}/c_{i:04d}_{lo:07d}.npz"))
                events += PIECE
    start = time.time()
    with mp.get_context("spawn").Pool(a.processes, maxtasksperchild=8) as pool:
        for k, (path, n, kept) in enumerate(pool.imap_unordered(work, jobs), 1):
            print(f"{k}/{len(jobs)} {os.path.basename(path)} {n} events, {kept} kept, {time.time() - start:.0f} s", flush=True)
    print("READ_DONE", flush=True)


if __name__ == "__main__":
    main()
