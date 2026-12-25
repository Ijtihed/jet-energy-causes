"""v2_extra.py RECORD PTMIN PTMAX    columns that the table of E1 (answers/e1) does not have, same jets in the same order:
0 momentum share of other hadrons (not K0) that Herwig hands over twice (status 11, made beyond 2.94 cm; rho and K* only if no other such hadron sits at the same radius)
1 |eta|   2 number of b hadrons that decay weakly   3 number of c hadrons that decay weakly   4 |parton flavour| stored by CMS   5 distance to the reconstructed jet"""
import glob, os, sys, types
import multiprocessing as mp
import numpy as np
sys.path.insert(0, "demo")
import jetscope.table as T
r, lo, hi = sys.argv[1], float(sys.argv[2]), float(sys.argv[3])
WEAK = {2: (511, 521, 531, 541, 5122, 5132, 5232, 5332), 3: (411, 421, 431, 4122, 4132, 4232, 4332)}


def others(t):
    p = t.particle; m = ~p["final"] & (p["status"] == 11) & (p["id"] > 100) & (p["id"] != 311) & (p["r"] >= 2.94); j, i, rad, s = (p[k][m] for k in ("jet", "id", "r", "share"))
    low = np.isin(i, (113, 213, 313, 323)); heavy = set(zip(j[~low].tolist(), rad[~low].tolist())); keep = np.array([not (a and (x, y) in heavy) for a, x, y in zip(low, j.tolist(), rad.tolist())], bool) if len(j) else np.zeros(0, bool)
    return np.bincount(j[keep], s[keep], len(t))


def work(path):
    T.glob = types.SimpleNamespace(glob=lambda pattern: [path]); t = T.load("x", None, (lo, hi)); p = t.particle; n = len(t)
    different = lambda m: np.unique(np.column_stack([p["jet"][m], np.round(p["share"][m] * 1e5).astype("i8")]), axis=0)[:, 0]      # Herwig lists some hadrons two or three times with the same momentum
    count = [np.bincount(different(~p["final"] & np.isin(p["id"], ids)), minlength=n) for ids in WEAK.values()]
    return np.column_stack([others(t), np.abs(t.extra["gen_eta"])] + count + [np.abs(t.extra["parton_flavour"]), t.extra["match_distance"]]).astype("f4"), t.pt.astype("f4")


if __name__ == "__main__":
    files = [p for p in sorted(glob.glob(f"scope/{r}/[0-9]*.npz")) if ".tmp" not in p]
    with mp.Pool(2) as pool: a = [np.concatenate(x) for x in zip(*pool.imap(work, files))]
    z = np.load(f"answers/e1/{r}_{lo:.0f}.npz"); assert len(z["pt"]) == len(a[1]) and (z["pt"] == a[1]).all(), "not the same jets"
    np.save(f"answers/e1/{r}_{lo:.0f}_extra.npy", a[0]); f = z["flavour"]
    print(r, len(f), "jets; mean share of other copies per flavour", {int(k): round(float(a[0][f == k, 0].mean()), 5) for k in (0, 4, 5)}, "| b jets with 1, 2 b hadrons", [int(((f == 5) & (a[0][:, 2] == n)).sum()) for n in (0, 1, 2, 3)], flush=True)
