"""e2_table.py RECORD    joins the true labels (scope_e2) to the table of E1 (answers/e1/RECORD_50.npz: same jets, same order). Writes answers/e2/RECORD.npz"""
import glob, os, sys
import multiprocessing as mp
import numpy as np
sys.path.insert(0, "demo")
r = sys.argv[1]


def work(path):
    """the same choice of jets as jetscope.table.load(folder, None, (50, 300))"""
    with np.load(path) as f: j = {k[4:]: f[k] for k in ("jet.gen_pt", "jet.reco_pt", "jet.match_distance")}; p = {k: f["particle." + k] for k in ("jet", "id", "share", "final")}
    y = j["reco_pt"] / j["gen_pt"]; m = p["final"] & np.isin(p["id"], (11, 13))
    good = (j["match_distance"] < .2) & (y > .3) & (y < 2) & (j["gen_pt"] > 50) & (j["gen_pt"] < 300) & (np.bincount(p["jet"][m], p["share"][m], len(y)) < .5)
    with np.load(f"scope_e2/{r}/{os.path.basename(path)}") as e: a = [e[k][good] for k in ("w_id", "w_dr", "x_id", "x_dr")]; count = e["count"]
    return [j["gen_pt"][good]] + a, count


if __name__ == "__main__":
    files = [p for p in sorted(glob.glob(f"scope/{r}/[0-9]*.npz")) if ".tmp" not in p]
    with mp.Pool(3) as pool: out = pool.map(work, files)
    a = [np.concatenate(x) for x in zip(*(o[0] for o in out))]; z = np.load(f"answers/e1/{r}_50.npz"); count = np.sum([o[1] for o in out], 0)
    assert len(a[0]) == len(z["pt"]) and np.allclose(a[0], z["pt"]) and count[0] == z["events"], "not the same jets"
    os.makedirs("answers/e2", exist_ok=True); np.savez(f"answers/e2/{r}.npz", w_id=a[1], w_dr=a[2], x_id=a[3], x_dr=a[4], count=count); print(r, len(files), "pieces,", len(a[0]), "jets, counts", count.tolist(), flush=True)
