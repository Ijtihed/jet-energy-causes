"""python r6_sums.py RECORD     sums per event block of all columns of R2, by jet type: 21 gluon, 1 quark (u, d, s), 5 b, 4 c, 0 light without parton, -1 light in events without label"""
import glob, os, sys, types
import multiprocessing as mp
import numpy as np
import jetscope.table as T
from jetscope.scan import CELLS
from r2_sums import columns

r = sys.argv[1]
TYPES = {"g": lambda l, f: (l == 21) & (f == 0), "q": lambda l, f: (l >= 1) & (l <= 3) & (f == 0), "none": lambda l, f: (l == 0) & (f == 0), "unlabelled": lambda l, f: (l == -1) & (f == 0), "labelled": lambda l, f: (l >= 0) & (f == 0)}


def work(path):
    T.glob = types.SimpleNamespace(glob=lambda pattern: [path])
    t = T.load("x", None, (50, 300))
    with np.load(path) as f:
        key = f["jet.event"].astype("i8") * 2**32 + f["jet.gen_pt"].astype("f4").view("u4")
    lab = np.load(f"scope_labels/{r}/{os.path.basename(path)[:-4]}.npy")
    o = np.argsort(key); mine = t.extra["event"].astype("i8") * 2**32 + t.extra["gen_pt"].astype("f4").view("u4")
    k = np.searchsorted(key[o], mine); assert (key[o][k] == mine).all()
    lab = lab[o][k]
    # columns 0-9 content (table.py), 10-49 fine, 50-54 shape, 55 far kaon, 56 a1, 57 response, 58-60 raw
    Z = np.column_stack([np.eye(len(CELLS) - 1)[np.digitize(t.pt, CELLS[1:-1])], columns(t)])
    return {n: np.array([Z[m].T @ Z[m] for m in (f(lab, t.flavour) & (t.block == b) for b in range(T.BLOCKS))]) for n, f in TYPES.items()}


if __name__ == "__main__":
    files = [p for p in sorted(glob.glob(f"scope/{r}/[0-9]*.npz")) if ".tmp" not in p and os.path.exists(f"scope_labels/{r}/{os.path.basename(p)[:-4]}.npy")]
    total = {}
    with mp.Pool(3) as pool:
        for out in pool.imap(work, files):
            for n, b in out.items(): total[n] = total.get(n, 0) + b
    np.savez_compressed(f"answers/r6_{r}.npz", **total)
    print(r, len(files), "pieces", {k: int(v.sum(0)[:10, :10].trace()) for k, v in total.items()})
