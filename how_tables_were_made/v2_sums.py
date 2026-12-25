"""v2_sums.py mj|tt|hi herwig|pythia     one part; v2_sums.py join     puts the parts together. From the per-jet tables (answers/e1, answers/e2) to the small tables of the second version of the table of causes. Writes to demo_tables/
others.npz    per Herwig set: block sums of (share of other copies) times the 68 columns of flavours_*.npz, and times itself
flavours_tl.npz    block sums of the light-quark (1) and gluon jets (21) of top pairs with their true label, same 68 columns
responses.npz    per set and program: histograms [blocks, cells, 170 steps of 0.01 from 0.3 to 2], as simulated and (_clean) with the copies taken out jet by jet, factor 0.925
number_of_b.npz    b jets with one and with more b hadrons: per block and cell the jets, sum of response, of K0 copies, of other copies, of generated and reconstructed momentum"""
import sys
import numpy as np
sys.path.insert(0, "demo")
from jetscope.scan import CELLS
C, B, COPY = 10, 40, .925
SHARE = {"67840": .457, "67992": .438, "67800": .105}
SETS = {"gl_1": "mj", "gl_21": "mj", "mj_4": "mj", "mj_5": "mj", "tt_4": "tt", "tt_5": "tt", "tl_1": "tt", "tl_21": "tt", "hi_4": "hi", "hi_5": "hi"}
FILES = {("mj", "herwig"): {"63116": 1}, ("mj", "pythia"): {"63118": 1}, ("tt", "herwig"): {"68046": 1}, ("tt", "pythia"): SHARE, ("hi", "herwig"): {"63076": 1}, ("hi", "pythia"): {"63078": 1}}


def sample(which, program):
    """all jets of a sample: columns X (61 of r2_sums), extra (v2_extra), momentum cell, block, weight, flavour, label, true label of top pairs"""
    out = []
    for r, v in FILES[which, program].items():
        low = 300 if which == "hi" else 50; z = np.load(f"answers/e1/{r}_{low}.npz"); x = np.load(f"answers/e1/{r}_{low}_extra.npy"); n = len(z["pt"]); true = np.zeros(n, int)
        if which == "tt": e = np.load(f"answers/e2/{r}.npz"); true = np.where((e["w_dr"] < .25) & (e["w_id"] >= 1) & (e["w_id"] <= 3), 1, np.where((e["x_id"] == 21) & (e["x_dr"] < 1) & (e["w_dr"] > .4), 21, 0))
        out.append((z["X"].astype("f8"), x.astype("f8"), np.digitize(z["pt"], CELLS[1:-1]), z["block"].astype(int), np.full(n, 1.0 if v == 1 else v / float(z["events"]) * 2e5), z["flavour"].astype(int), z["label"].astype(int), true, z["pt"].astype("f8")))
    return [np.concatenate(a) for a in zip(*out)]


def choose(name, flavour, label, true):
    s, k = name.split("_"); k = int(k)
    if s == "tl": return (flavour == 0) & (true == k)
    if s == "gl": return (flavour == 0) & ((label == 21) if k == 21 else (label >= 1) & (label <= 3))
    return flavour == k


def blocks(b): order = np.argsort(b, kind="stable"); cut = np.searchsorted(b[order], np.arange(B + 1)); return [order[cut[q]:cut[q + 1]] for q in range(B)]


if __name__ == "__main__":
    if sys.argv[1] == "join":
        for n in ("others", "flavours_tl", "responses", "number_of_b"):
            t = {}
            for which, program in FILES:
                with np.load(f"answers/v2/{which}_{program}.npz") as f: t.update({k.split(":")[1]: f[k] for k in f.files if k.startswith(n + ":")})
            np.savez_compressed(f"demo_tables/{n}.npz", **t); print(n, len(t), {k: v.shape for k, v in list(t.items())[:2]})
        sys.exit()
    others, light, response, number = {}, {}, {}, {}
    for (which, program) in [tuple(sys.argv[1:3])]:
        X, x, c, b, w, fl, lab, true, pt = sample(which, program)
        for name in [n for n, s in SETS.items() if s == which]:
            i = choose(name, fl, lab, true); y, k, o = X[i, 57], X[i, 55], x[i, 0]; copies = COPY * (k + o) if program == "herwig" else 0 * y; part = blocks(b[i])
            grid = (np.arange(B + 1) - .5, np.arange(C + 1) - .5, np.linspace(.3, 2, 171))
            response[f"{name}_{program}"] = np.histogramdd((b[i], c[i], y), grid, weights=w[i])[0].astype("f4")
            if program == "herwig": response[f"{name}_{program}_clean"] = np.histogramdd((b[i], c[i], np.clip(y - copies, .3001, 1.9999)), grid, weights=w[i])[0].astype("f4")
            Z = np.column_stack([np.eye(C)[c[i]], X[i, :58]])
            if program == "herwig": others[name] = np.array([np.r_[o[q] @ Z[q], (o[q] ** 2).sum()] for q in part])
            if which == "tt" and name[:2] == "tl": light[f"{program}_{name[3:]}"] = np.array([(Z[q] * w[i][q, None]).T @ Z[q] for q in part])
            for tag, m in (("one", x[i, 2] == 1), ("more", x[i, 2] > 1)) if name.endswith("_5") else ():
                S = np.zeros((B, C, 6)); np.add.at(S, (b[i][m], c[i][m]), np.column_stack([np.ones(m.sum()), y[m], k[m], o[m], pt[i][m], pt[i][m] * y[m]]) * w[i][m, None]); number[f"{name}_{program}_{tag}"] = S
            # one-off checks: ratio of means against mean of ratios per cell
            if name in ("mj_5", "gl_21", "tt_5", "hi_5"): print(name, program, i.sum(), "ratio of means minus mean of ratios, % per cell:", [round(100 * float((w[i] * pt[i] * y)[c[i] == q].sum() / (w[i] * pt[i])[c[i] == q].sum() - np.average(y[c[i] == q], weights=w[i][c[i] == q])), 3) if (c[i] == q).any() else None for q in range(C)], flush=True)
    import os; os.makedirs("answers/v2", exist_ok=True)
    np.savez_compressed(f"answers/v2/{which}_{program}.npz", **{f"{n}:{k}": v for n, t in (("others", others), ("flavours_tl", light), ("responses", response), ("number_of_b", number)) for k, v in t.items()}); print("PART_DONE", which, program, flush=True)
