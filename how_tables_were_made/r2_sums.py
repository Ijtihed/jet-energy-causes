"""python r2_sums.py SET SAMPLE      sums per event block of all columns, all flavours, odd and even file pieces apart. See PREREG.md"""
import glob, os, sys, types
import multiprocessing as mp
import numpy as np
import jetscope.table as T
from jetscope.scan import CELLS

EDGES = np.array([0, .5, 1, 2, 4, 8, 16, 32, 1e9])
GROUP = [(211,), (321, 2212), (22,), (130, 310, 2112), (3122, 3112, 3222, 3312, 3322, 3334)]
CHARGED = (211, 321, 2212, 11, 13, 3112, 3222, 3312, 3334)
FIVE = ["width charged", "width all", "charged core share", "charged within 0.1", "charged number"]
FAR = [(311, 2.94), (20213, 3.59)]
Y = ["response", "charged", "neutral", "photon"]


def columns(t):
    p, n = t.particle, len(t)
    pt = p["share"] * t.pt[p["jet"]]
    q = np.clip(np.digitize(pt, EDGES) - 1, 0, len(EDGES) - 2)
    add = lambda m, w=None: np.bincount(p["jet"][m], None if w is None else w[m], n)
    f = p["final"]
    fine = [add(f & np.isin(p["id"], g) & (q == k), p["share"]) for g in GROUP for k in range(len(EDGES) - 1)]
    c = f & np.isin(p["id"], CHARGED)
    d, hard = p["distance"], pt > 0.5
    five = [add(c, p["share"] * d), add(f, p["share"] * d), add(c & (d < 0.05), p["share"]), add(c & hard & (d < 0.1)) / 20, add(c & hard) / 20]
    far = [t.share((s,), r) for s, r in FAR]
    raw = [t.extra["reco_e_" + k] / np.cosh(t.extra["reco_eta"]) / t.pt for k in ("charged", "neutral", "photon")]
    return np.column_stack([t.content] + fine + five + far + [t.response] + raw)


def work(job):
    files, _ = job
    T.glob = types.SimpleNamespace(glob=lambda pattern: files)
    t = T.load("x", None, (float(os.environ.get("PTMIN", 50)), float(os.environ.get("PTMAX", 300))))
    X, cell, out = columns(t), np.digitize(t.pt, CELLS[1:-1]), {}
    Z = np.column_stack([np.eye(len(CELLS) - 1)[cell], X])
    for fl in (0, 4, 5):
        out[fl] = np.array([Z[m].T @ Z[m] for m in ((t.flavour == fl) & (t.block == k) for k in range(T.BLOCKS))])
    return out


if __name__ == "__main__":
    s, r = sys.argv[1:3]
    files = sorted(glob.glob(f"scope/{r}/[0-9]*.npz"))
    half = [files[0::2], files[1::2]]
    jobs = [(h[i:i + 5], k) for k, h in enumerate(half) for i in range(0, len(h), 5)]
    total = {}
    with mp.Pool(int(os.environ.get("PROCS", 3))) as pool:
        for (_, k), out in zip(jobs, pool.imap(work, jobs)):
            for fl, b in out.items():
                total[f"{fl}_{k}"] = total.get(f"{fl}_{k}", 0) + b
    np.savez_compressed(f"answers/r2/{s}_{r}.npz", **total)
    print(s, r, len(files), "pieces", {k: int(v.sum(0)[:10, :10].trace()) for k, v in total.items()}, flush=True)
