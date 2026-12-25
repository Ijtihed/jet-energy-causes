"""H2, looking for the place where the programs differ (exploration after the second design failed; no rule).
python h2_explore.py collect SAMPLE | result
kinds: 0 no label, 1 gluon, 2 u or d, 3 c, 4 s, -1 event without label"""
import os
import sys

import numpy as np

sys.path.insert(0, "demo"), sys.path.insert(0, "experiments/H2_kaon_design")
import h2_result as A
import h2_second as B

OUT, HI = "answers/h2", 80


def collect(sample):
    """as h2_second, but jets of 50 to 300 GeV, kaons of 1 to 80 GeV, decays within 40 cm, and strange quarks apart"""
    record, top = A.SAMPLES[sample], sample.startswith("tt")
    jets, seen, true, first = [], [], [], 0
    for path in A.pieces(f"scope/{record}"):
        name = os.path.basename(path)
        if not os.path.exists(f"scope/{record}/v0_{name}"):
            continue
        with np.load(path) as z:
            j = {k[4:]: z[k] for k in z.files if k.startswith("jet.")}
            p = {k[9:]: z[k] for k in ("particle.jet", "particle.id", "particle.final", "particle.share")}
        with np.load(f"scope/{record}/v0_{name}") as z:
            v = {k[2:]: z[k] for k in z.files if k.startswith("K.")}
            i = v["event"] - int(z["first"])
            v["r"] = np.hypot(v["x"] - z["vertex.x"][i], v["y"] - z["vertex.y"][i])
            t = {k[6:]: z[k] for k in z.files if k.startswith("truth.")}
        n, y = len(j["event"]), j["reco_pt"] / j["gen_pt"]
        lepton = p["final"] & np.isin(p["id"], (11, 13))
        good = (j["match_distance"] < .2) & (y > .3) & (y < 2) & (j["gen_pt"] > 50) & (j["gen_pt"] < 300) & (np.bincount(p["jet"][lepton], p["share"][lepton], n) < .5) & (j["hadron_flavour"] != 5)
        kind, light = np.zeros(n, int), j["hadron_flavour"] == 0
        if top:
            with np.load(f"scope_e2/{record}/{name}") as e:
                w = light & (e["w_dr"] < .25)
                kind[w & np.isin(e["w_id"], (1, 2))], kind[w & (e["w_id"] == 3)] = 2, 4
                kind[light & (e["w_dr"] > .4) & (e["x_dr"] < .25) & (e["x_id"] == 21)] = 1
        else:
            label = np.load(f"scope_labels/{record}/{name[:-4]}.npy")
            for a, b in ((21, 1), (1, 2), (2, 2), (3, 4)):
                kind[light & (label == a)] = b
            kind[label == -1] = -1
        kind[(j["hadron_flavour"] == 4) & (kind >= 0)] = 3
        share = lambda ids: np.bincount(p["jet"][m := p["final"] & np.isin(p["id"], ids)], p["share"][m], n)
        v = {k: x[(v["r"] > .5) & (v["r"] < 40) & (v["pt"] > 1) & (v["pt"] < HI)] for k, x in v.items()}
        t = {k: x[(np.abs(t["id"]) == 310) & (t["pt"] > .3)] for k, x in t.items()}
        q, c = B.pairs(j, v, good)
        off = np.abs(v["mass"][c] - A.MASS)
        w = np.where(off < A.WIDTH, 1., np.where((off > 1.5 * A.WIDTH) & (off < 2.5 * A.WIDTH), -1., 0.))
        h, d = B.pairs(j, t, good)
        row = np.cumsum(good) - 1 + first
        jets.append(np.column_stack([(j["event"] + 7919 * int(name[:4])) % 40, kind, j["gen_pt"], share((310,)), share((130, 310)), share((321,))])[good].astype("f4"))
        seen.append(np.column_stack([row[q], v["pt"][c], w, v["r"][c]])[w != 0]), true.append(np.column_stack([row[h], t["pt"][d]]))
        first += int(good.sum())
    np.savez(f"{OUT}/wide_{sample}.npz", jets=np.concatenate(jets), seen=np.concatenate(seen), true=np.concatenate(true))
    print(sample, first, "jets", flush=True)


def result():
    d = {k: np.load(f"{OUT}/wide_{k}.npz") for k in A.SAMPLES}
    d = {k: (v["jets"], v["seen"], v["true"]) for k, v in d.items()}
    edges, Z = ((50, 70), (70, 100), (100, 200), (200, 300)), np.array([.3, 1, 2, 4, 8, 13, 20, 40, 300])
    print("K0_S momentum share in percent of the jet, by kaon momentum", Z.tolist())
    for lo, hi in edges:
        print(f"jets {lo} to {hi} GeV")
        for s, kinds in (("mj", (1, 2, 4, 3)), ("tt", (1, 2, 4, 3))):
            for k in kinds:
                line = []
                for p in ("herwig", "pythia"):
                    j, _, t = d[f"{s}_{p}"]
                    m = (j[:, 1] == k) & (j[:, 2] > lo) & (j[:, 2] < hi)
                    i = t[:, 0].astype(int)
                    use = m[i]
                    x = [np.histogram(t[use, 1], Z, weights=100 * (t[use, 1] / j[i[use], 2]) ** q)[0] for q in (1, 2)]
                    line.append((x[0] / m.sum(), np.sqrt(x[1] * (100 if 1 else 1)) / m.sum(), m.sum(), 100 * j[m, 3].mean()))
                h, q = line
                print(f"  {s} {({1: 'gluon', 2: 'u, d', 3: 'c', 4: 's'})[k]:6s} jets {h[2]:6d} {q[2]:6d} | Herwig " + " ".join(f"{v:.2f}" for v in h[0]) + f" sum {h[0].sum():.2f} | Pythia " + " ".join(f"{v:.2f}" for v in q[0]) + f" sum {q[0].sum():.2f} | H-P " + " ".join(f"{a:+.2f}({np.hypot(b, c):.2f})" for a, b, c in zip(h[0] - q[0], h[1], q[1])))


if __name__ == "__main__":
    collect(sys.argv[2]) if sys.argv[1] == "collect" else result()
