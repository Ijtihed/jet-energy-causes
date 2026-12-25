"""Visible strange particles: K0_S -> pi pi and Lambda -> p pi candidates that CMS stores in every MiniAOD file, in data and simulation.

python -m jetscope.strange OUTDIR RECORD MAXEVENTS [--processes 4]      same pieces as read.py, files v0_*.npz

A K0 becomes K0_S or K0_L with equal chance, so the K0_S spectrum fixes the K0_L spectrum, and K0_L is what no detector can name.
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

from .read import PACKED, PIECE, final_particles, read

VERTICES = "recoVertexs_offlineSlimmedPrimaryVertices__PAT."
RECORD = 86         # bytes per candidate in the unsplit block: decay point at 26 (3 floats), pt eta phi mass at 58 (4 floats)


def candidates(tree, name, lo, hi):
    b = tree[f"recoVertexCompositePtrCandidates_slimmed{name}Vertices__PAT."].branches[1]
    raw = b.array(AsJagged(AsDtype("u1")), entry_start=lo, entry_stop=hi)
    rows, event = [], []
    for i, x in enumerate(raw):
        x = np.asarray(x, "u1")
        n = int(x[8:12].view(">u4")[0]) if len(x) >= 12 else 0
        if n:
            rows.append(x[12:12 + RECORD * n].reshape(n, RECORD))
            event += [lo + i] * n
    t = np.concatenate(rows) if rows else np.zeros((0, RECORD), "u1")
    point, p4 = (t[:, a:a + 4 * k].copy().view(">f4").astype("f4").reshape(-1, k) for a, k in ((26, 3), (58, 4)))
    out = {"event": np.array(event, "i4"), "x": point[:, 0], "y": point[:, 1], "z": point[:, 2], "pt": p4[:, 0], "eta": p4[:, 1], "phi": p4[:, 2], "mass": p4[:, 3]}
    lowest, highest = (0.42, 0.58) if name == "Kshort" else (1.05, 1.19)
    assert not len(t) or ((out["mass"] > lowest) & (out["mass"] < highest)).all(), "unexpected layout of the candidates"
    return out


def piece(tree, lo, hi):
    out = {}
    for short, name in (("K", "Kshort"), ("L", "Lambda")):
        out.update({f"{short}.{k}": v for k, v in candidates(tree, name, lo, hi).items()})
    for k in "XYZ":
        v = read(tree, VERTICES, "obj.position_.fCoordinates.f" + k, lo, hi)
        out[f"vertex.{k.lower()}"] = ak.to_numpy(ak.fill_none(ak.firsts(v), 0.0)).astype("f4")
    out["vertex.number"] = ak.to_numpy(ak.num(v)).astype("i2")
    if any(b.name.startswith(PACKED) for b in tree.branches):
        p = final_particles(tree, lo, hi)
        p = p[((p.id == 310) | (p.id == 3122)) & (p.pt > 0.3) & (abs(p.eta) < 1.9)]
        out["truth.event"] = np.repeat(np.arange(lo, hi, dtype="i4"), ak.to_numpy(ak.num(p)))
        out.update({f"truth.{k}": ak.to_numpy(ak.flatten(p[k])).astype("i4" if k == "id" else "f4") for k in ("id", "pt", "eta", "phi")})
    return out


def work(job):
    url, lo, path = job
    if os.path.exists(path):
        return path, -1
    for attempt in range(5):
        try:
            with uproot.open(url, timeout=90) as f:
                tree = f["Events"]
                hi = min(tree.num_entries, lo + PIECE)
                if lo >= hi:
                    return path, 0
                step = PIECE >> attempt
                chunks = [piece(tree, a, min(a + step, hi)) for a in range(lo, hi, step)]
            np.savez_compressed(path + ".tmp.npz", events=hi - lo, first=lo, **{k: np.concatenate([c[k] for c in chunks]) for k in chunks[0]})
            os.replace(path + ".tmp.npz", path)
            return path, hi - lo
        except AssertionError:
            raise
        except Exception as e:
            message = repr(e)[:160]
            print("retry", path, attempt, message, flush=True)
            time.sleep(3 * (attempt + 1))
    return path, "FAILED " + message


def main():
    p = argparse.ArgumentParser()
    p.add_argument("outdir"), p.add_argument("record"), p.add_argument("maxevents", type=int), p.add_argument("--processes", type=int, default=2)
    a = p.parse_args()
    out = os.path.join(a.outdir, a.record)
    os.makedirs(out, exist_ok=True)
    meta = json.load(urllib.request.urlopen(f"https://opendata.cern.ch/api/records/{a.record}", timeout=120))["metadata"]
    files = [f for index in meta["_file_indices"] for f in index["files"]]
    per_event = sum(f["size"] for f in files) / meta["distribution"]["number_events"]
    jobs, events = [], 0
    for i, f in enumerate(files):
        for lo in range(0, int(1.15 * f["size"] / per_event) + PIECE, PIECE):
            if events < a.maxevents:
                jobs.append((f["uri"], lo, f"{out}/v0_{i:04d}_{lo:07d}.npz"))
                events += PIECE
    start = time.time()
    with mp.get_context("spawn").Pool(a.processes, maxtasksperchild=4) as pool:
        for k, (path, n) in enumerate(pool.imap_unordered(work, jobs), 1):
            print(f"{k}/{len(jobs)} {os.path.basename(path)} {n} events, {time.time() - start:.0f} s", flush=True)
    print("READ_DONE", flush=True)


if __name__ == "__main__":
    main()
