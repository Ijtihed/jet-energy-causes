"""Reads public CMS MiniAOD files over the network into two tables per piece: jets, and all generated particles inside them.

python -m jetscope.read OUTDIR RECORD MAXEVENTS [--pt 50 1000] [--eta 1.3] [--processes 2]

Nothing about any suspected cause is built in. A particle is either `final` (reaches the detector, from packedGenParticles)
or an intermediate one (decayed inside the generator, from prunedGenParticles), with the status code its generator gave it.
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

os.environ.setdefault("XRD_NETWORKSTACK", "IPv4")
PIECE = 4000        # events per piece; larger combined reads are refused by the server
RECO, GEN = "patJets_slimmedJets__PAT.", "recoGenJets_slimmedGenJets__PAT."
PACKED, PRUNED = "patPackedGenParticles_packedGenParticles__PAT.", "recoGenParticles_prunedGenParticles__PAT."
P4, XYZ = "obj.m_state.p4Polar_.fCoordinates.f", "obj.m_state.vertex_.fCoordinates.f"
NEUTRINOS = (12, 14, 16)


def branch(tree, collection, name):
    top = [b for b in tree[collection].branches if b.name.endswith("obj")][0]
    return next(b for key, b in top.iteritems(recursive=True) if key.split("/")[-1] == collection + name)


def read(tree, collection, name, lo, hi, interpretation=None):
    kw = {} if interpretation is None else {"interpretation": interpretation}
    return branch(tree, collection, name).array(entry_start=lo, entry_stop=hi, **kw)


def four(tree, collection, lo, hi):
    return {k.lower(): read(tree, collection, P4 + k, lo, hi) for k in ("Pt", "Eta", "Phi")}


def dphi(a, b):
    return (a - b + np.pi) % (2 * np.pi) - np.pi


def half(x):
    return ak.to_numpy(ak.flatten(x)).astype("u2").view("f2").astype("f8")


def energy_fractions(tree, count, lo, hi):
    """Charged hadron, neutral hadron, photon, electron, muon energy per reconstructed jet (20 numbers of 4 bytes after a counter)."""
    raw = read(tree, RECO, "obj.specificPF_", lo, hi, AsJagged(AsDtype("u1")))
    rows = []
    for event, n in zip(raw, ak.to_list(count)):
        if n:
            w = np.asarray(event, "u1")[8:].tobytes()
            table = np.frombuffer(w, ">u4").reshape(n, 21)
            assert (table[:, 0] == 1).all(), "unexpected layout of specificPF_"
            rows.append(np.frombuffer(table[:, 1:].astype(">u4").tobytes(), ">f4").reshape(n, 20)[:, :5])
    return np.concatenate(rows).astype("f4") if rows else np.zeros((0, 5), "f4")


def final_particles(tree, lo, hi):
    count = ak.num(read(tree, PACKED, "obj.pdgId_", lo, hi))
    pid = np.abs(ak.to_numpy(ak.flatten(read(tree, PACKED, "obj.pdgId_", lo, hi)))).astype(int)
    pt, mass = half(read(tree, PACKED, "obj.packedPt_", lo, hi)), half(read(tree, PACKED, "obj.packedM_", lo, hi))
    y = ak.to_numpy(ak.flatten(read(tree, PACKED, "obj.packedY_", lo, hi))).astype("u2").view("i2") * 6.0 / 32767
    phi = ak.to_numpy(ak.flatten(read(tree, PACKED, "obj.packedPhi_", lo, hi))).astype("u2").view("i2") * 3.2 / 32767
    eta = np.arcsinh(np.sqrt(pt**2 + mass**2) * np.sinh(y) / np.maximum(pt, 1e-6))
    part = ak.zip({"pt": ak.unflatten(pt, count), "eta": ak.unflatten(eta, count), "phi": ak.unflatten(phi, count), "id": ak.unflatten(pid, count)})
    neutrino = (part.id == 12) | (part.id == 14) | (part.id == 16)
    return part[~neutrino & (part.pt > 0.05)]


def intermediate_particles(tree, lo, hi):
    """Hadrons and taus that the generator decayed (any status except 1), once each."""
    q = four(tree, PRUNED, lo, hi)
    pid, status = abs(read(tree, PRUNED, "obj.m_state.pdgId_", lo, hi)), read(tree, PRUNED, "obj.m_state.status_", lo, hi)
    x, y = (read(tree, PRUNED, XYZ + k, lo, hi) for k in "XY")
    part = ak.zip({"pt": q["pt"], "eta": q["eta"], "phi": q["phi"], "id": pid, "status": status, "r": np.hypot(x, y)})
    return part[(status != 1) & (((pid > 100) & (pid < 1000000)) | (pid == 15)) & (part.pt > 0.2)]


def inside(jets, particles):
    """Flat index of the jet for every particle within 0.4 of a jet axis, and the particle fields."""
    pair = ak.cartesian({"j": jets, "p": particles}, axis=1)
    pair = pair[np.hypot(pair.j.eta - pair.p.eta, dphi(pair.j.phi, pair.p.phi)) < 0.4]
    return ak.flatten(pair.j), ak.flatten(pair.p)


def piece(tree, lo, hi, cut):
    gen = ak.zip(four(tree, GEN, lo, hi))
    n_near = ak.cartesian({"a": gen, "b": gen[gen.pt > 15]}, axis=1, nested=True)
    distance = np.hypot(n_near.a.eta - n_near.b.eta, dphi(n_near.a.phi, n_near.b.phi))
    gen["isolation"] = ak.fill_none(ak.min(ak.where(distance > 1e-6, distance, 99.0), axis=2), 99.0)
    jets = gen[(gen.pt > cut["pt"][0]) & (gen.pt < cut["pt"][1]) & (abs(gen.eta) < cut["eta"])]
    count = ak.num(jets.pt)
    n = int(ak.sum(count))
    jets["row"] = ak.unflatten(np.arange(n), count)

    reco = four(tree, RECO, lo, hi)
    n_reco = ak.num(reco["pt"])
    fractions = energy_fractions(tree, n_reco, lo, hi)
    reco.update({k: ak.unflatten(fractions[:, i], n_reco) for i, k in enumerate(("e_charged", "e_neutral", "e_photon", "e_electron", "e_muon"))})
    reco.update({k: read(tree, RECO, "obj." + b, lo, hi) for k, b in (("area", "mJetArea"), ("hadron_flavour", "jetFlavourInfo_.m_hadronFlavour"), ("parton_flavour", "jetFlavourInfo_.m_partonFlavour"))})
    reco = ak.zip(reco)
    pair = ak.cartesian({"g": jets, "r": reco}, axis=1, nested=True)
    distance = np.hypot(pair.g.eta - pair.r.eta, dphi(pair.g.phi, pair.r.phi))
    best = ak.firsts(pair.r[ak.argmin(distance, axis=2, keepdims=True)], axis=2)
    flat = lambda v, empty=0.0: ak.to_numpy(ak.fill_none(ak.flatten(v), empty))

    out = {"event": np.repeat(np.arange(lo, hi), ak.to_numpy(count))}
    out.update({f"gen_{k}": flat(jets[k]).astype("f4") for k in ("pt", "eta", "phi", "isolation")})
    out.update({f"reco_{k}": flat(best[k]).astype("f4") for k in ("pt", "eta", "area", "e_charged", "e_neutral", "e_photon", "e_electron", "e_muon")})
    out.update({k: flat(best[k]).astype("i2") for k in ("hadron_flavour", "parton_flavour")})
    out["match_distance"] = flat(ak.min(distance, axis=2), 99.0).astype("f4")

    parts = []
    for final, particles in ((True, final_particles(tree, lo, hi)), (False, intermediate_particles(tree, lo, hi))):
        j, p = inside(jets, particles)
        m = len(j)
        parts.append({"jet": ak.to_numpy(j.row), "id": ak.to_numpy(p.id).astype("i4"), "final": np.full(m, final),
                      "share": (ak.to_numpy(p.pt) / ak.to_numpy(j.pt)).astype("f4"), "distance": np.hypot(ak.to_numpy(j.eta - p.eta), dphi(ak.to_numpy(j.phi), ak.to_numpy(p.phi))).astype("f4"),
                      "status": np.ones(m, "i2") if final else ak.to_numpy(p.status).astype("i2"), "r": np.full(m, -1, "f4") if final else ak.to_numpy(p.r).astype("f4")})
    return out, {k: np.concatenate([a[k] for a in parts]) for k in parts[0]}


def work(job):
    url, lo, path, cut = job
    if os.path.exists(path):
        return path, -1
    for attempt in range(5):
        try:
            with uproot.open(url, timeout=90) as f:
                tree = f["Events"]
                hi = min(tree.num_entries, lo + PIECE)
                if lo >= hi:
                    return path, 0
                step, chunks, offset = PIECE >> attempt, [], 0
                for a in range(lo, hi, step):
                    jets, particles = piece(tree, a, min(a + step, hi), cut)
                    particles["jet"] = particles["jet"] + offset
                    offset += len(jets["event"])
                    chunks.append((jets, particles))
                size = int(f.file.source.num_requested_bytes)
            tables = [{k: np.concatenate([c[i][k] for c in chunks]) for k in chunks[0][i]} for i in (0, 1)]
            np.savez_compressed(path + ".tmp.npz", events=hi - lo, bytes=size, **{f"jet.{k}": v for k, v in tables[0].items()}, **{f"particle.{k}": v for k, v in tables[1].items()})
            os.replace(path + ".tmp.npz", path)
            return path, hi - lo
        except Exception as e:      # network trouble: smaller reads, then try again
            message = repr(e)[:160]
            print("retry", path, attempt, message, flush=True)
            time.sleep(3 * (attempt + 1))
    return path, "FAILED " + message


def main():
    p = argparse.ArgumentParser()
    p.add_argument("outdir"), p.add_argument("record"), p.add_argument("maxevents", type=int)
    p.add_argument("--pt", nargs=2, type=float, default=(50, 1000)), p.add_argument("--eta", type=float, default=1.3), p.add_argument("--processes", type=int, default=2)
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
                jobs.append((f["uri"], lo, f"{out}/{i:04d}_{lo:07d}.npz", {"pt": tuple(a.pt), "eta": a.eta}))
                events += PIECE
    json.dump({"record": a.record, "title": meta["title"], "doi": meta.get("doi"), "pt": a.pt, "eta": a.eta, "files": sorted({j[0] for j in jobs})}, open(f"{out}/source.json", "w"), indent=1)
    start, missing = time.time(), 0
    with mp.get_context("spawn").Pool(a.processes, maxtasksperchild=4) as pool:
        for k, (path, n) in enumerate(pool.imap_unordered(work, jobs), 1):
            missing += str(n).startswith("FAILED")
            print(f"{k}/{len(jobs)} {os.path.basename(path)} {n} events, {time.time() - start:.0f} s", flush=True)
    if missing:
        raise SystemExit(f"{missing} of {len(jobs)} pieces are missing. Run the same command again: finished pieces are kept.")
    print("READ_DONE", flush=True)


if __name__ == "__main__":
    main()
