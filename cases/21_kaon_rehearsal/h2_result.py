"""H2: python h2_result.py sums SAMPLE   (four samples, one process each)
      python h2_result.py result       rules in PREREG.md

Sums per block [40, class, quantity]; classes: G (multijet, no b hadron), gluon, uds, c (top pairs, true labels).
Quantities: jets, true K0_S share, true share of all neutral kaons, visible K0_S share for each stress variant, square of the visible share, gluon label (multijet)."""
import glob
import json
import os
import sys

import numpy as np

sys.path.insert(0, "demo")
from jetscope import flavours as f
from jetscope import settings
from jetscope.table import BLOCKS, load
from jetscope.stored import table

OUT = "answers/h2"
SAMPLES = {"mj_herwig": "63116", "mj_pythia": "63118", "tt_herwig": "68046", "tt_pythia": "67992"}
CLASSES = ("G", "gluon", "uds", "c")
MASS, WIDTH = 0.4976, 0.015
CHARGED = (11, 13, 211, 321, 2212)
VARIANTS = ("as it is", "20% lower everywhere", "30% lower at 20 cm", "momentum tilt +0.1", "momentum tilt -0.1", "1% lower per charged particle above 25")
FIXED = 5                                   # columns before the variants
PT = (100, 200)


def dphi(a, b):
    return (a - b + np.pi) % (2 * np.pi) - np.pi


def pieces(folder):
    return sorted(p for p in glob.glob(f"{folder}/[0-9]*.npz") if ".tmp" not in p)


def one(path, top, record):
    name = os.path.basename(path)
    with np.load(path) as z:
        j = {k[4:]: z[k] for k in z.files if k.startswith("jet.")}
        p = {k[9:]: z[k] for k in ("particle.jet", "particle.id", "particle.final", "particle.share")}
    with np.load(f"scope/{record}/v0_{name}") as z:
        v = {k[2:]: z[k] for k in z.files if k.startswith("K.")}
        i = v["event"] - int(z["first"])
        r = np.hypot(v["x"] - z["vertex.x"][i], v["y"] - z["vertex.y"][i])
    n, y = len(j["event"]), j["reco_pt"] / j["gen_pt"]
    lepton = p["final"] & np.isin(p["id"], (11, 13))
    good = (j["match_distance"] < .2) & (y > .3) & (y < 2) & (j["gen_pt"] > PT[0]) & (j["gen_pt"] < PT[1]) & (np.bincount(p["jet"][lepton], p["share"][lepton], n) < .5) & (j["hadron_flavour"] != 5)
    kind, glue = np.full(n, -1), np.zeros(n)
    if top:
        with np.load(f"scope_e2/{record}/{name}") as e:
            light = j["hadron_flavour"] == 0
            kind[light & (e["w_dr"] < .25) & np.isin(e["w_id"], (1, 2, 3))] = 2
            kind[light & (e["w_dr"] > .4) & (e["x_dr"] < .25) & (e["x_id"] == 21)] = 1
            kind[j["hadron_flavour"] == 4] = 3
    else:
        kind[:] = 0
        glue = (np.load(f"scope_labels/{record}/{name[:-4]}.npy") == 21).astype(float)
    kind[~good] = -1
    share = lambda ids: np.bincount(p["jet"][m := p["final"] & np.isin(p["id"], ids)], p["share"][m], n)
    charged = np.bincount(p["jet"][m := p["final"] & np.isin(p["id"], CHARGED)], minlength=n)
    ok = (r > .5) & (r < 20) & (v["pt"] > 1) & (v["pt"] < 20)
    v, r = {k: x[ok] for k, x in v.items()}, r[ok]
    order = np.argsort(j["event"], kind="stable")
    a, b = (np.searchsorted(j["event"][order], v["event"], s) for s in ("left", "right"))
    c = np.repeat(np.arange(len(r)), b - a)
    q = order[np.concatenate([np.arange(x, y) for x, y in zip(a, b) if y > x])] if len(c) else np.zeros(0, int)
    near = (np.hypot(j["gen_eta"][q] - v["eta"][c], dphi(j["gen_phi"][q], v["phi"][c])) < .4) & (kind[q] >= 0)
    q, c = q[near], c[near]
    off = np.abs(v["mass"][c] - MASS)
    w = np.where(off < WIDTH, 1., np.where((off > 1.5 * WIDTH) & (off < 2.5 * WIDTH), -1., 0.)) * v["pt"][c] / j["gen_pt"][q]
    weight = (1, .8, 1 - .3 * r[c] / 20, (v["pt"][c] / 4) ** .1, (v["pt"][c] / 4) ** -.1, np.clip(1 - .01 * np.maximum(charged[q] - 25, 0), .5, 1))
    seen = np.column_stack([np.bincount(q, w * x, n) for x in weight])
    columns = np.column_stack([np.ones(n), share((310,)), share((130, 310)), seen[:, 0] ** 2, glue, seen])
    sums, use = np.zeros((BLOCKS, len(CLASSES), columns.shape[1])), kind >= 0
    np.add.at(sums, ((j["event"][use] + 7919 * int(name[:4])) % BLOCKS, kind[use]), columns[use])
    return sums


def make(sample):
    record = SAMPLES[sample]
    files = [p for p in pieces(f"scope/{record}") if os.path.exists(f"scope/{record}/v0_{os.path.basename(p)}")]
    total = sum(one(p, sample.startswith("tt"), record) for p in files)
    os.makedirs(OUT, exist_ok=True)
    np.savez(f"{OUT}/{sample}.npz", sums=total)
    print(sample, len(files), "pieces, jets", dict(zip(CLASSES, total[:, :, 0].sum(0).astype(int).tolist())), flush=True)


FLAVOURS = np.array(json.load(open("demo/tables/mixture.json"))["counts"], float)[1:3].sum(0)[:3]      # gluon, uds, c opposite a Z boson
FLAVOURS = FLAVOURS / FLAVOURS.sum()


def ratio(mj, tt, column):
    """share in G over share in the quark-rich mixture"""
    return (mj[0, column] / mj[0, 0]) / (FLAVOURS @ (tt[1:, column] / tt[1:, 0]))


def jackknife(value, *samples):
    whole, var = [s.sum(0) for s in samples], 0
    for i, s in enumerate(samples):
        left = np.array([value(*[w - b if k == i else w for k, w in enumerate(whole)]) for b in s])
        var = var + (BLOCKS - 1) / BLOCKS * ((left - left.mean(0)) ** 2).sum(0)
    return value(*whole), np.sqrt(var)


def pure(R, fg, fq):
    """ratio of a gluon jet to a quark jet behind the ratio R of two mixtures with gluon fractions fg and fq"""
    return (1 - fg - R * (1 - fq)) / (R * fq - fg)


def result():
    d = {k: np.load(f"{OUT}/{k}.npz")["sums"] for k in SAMPLES}
    H, P = [d["mj_herwig"], d["tt_herwig"]], [d["mj_pythia"], d["tt_pythia"]]
    show = lambda name, x: print(f"  {name:62s} {x[0]:.3f} +- {x[1]:.3f}")
    print("1. truth, visible and found (100 to 200 GeV, no b)")
    R = {}
    for name, s in (("Herwig", H), ("Pythia", P)):
        R[name] = jackknife(lambda m, t: ratio(m, t, 1), *s)
        show(f"{name}: true ratio, K0_S", R[name])
        show(f"{name}: true ratio, all neutral kaons", jackknife(lambda m, t: ratio(m, t, 2), *s))
        show(f"{name}: visible ratio", jackknife(lambda m, t: ratio(m, t, FIXED), *s))
        show(f"{name}: found fraction in G over found fraction in Q  (E)", jackknife(lambda m, t: ratio(m, t, FIXED) / ratio(m, t, 1), *s))
        for i, c in enumerate(CLASSES):
            x = s[0] if i == 0 else s[1]
            show(f"{name}: found fraction in {c}", jackknife(lambda a: a[i, FIXED] / a[i, 1], x))
    gap = R["Herwig"][0] - R["Pythia"][0]
    print(f"  distance between the programs in the true ratio: {gap:.3f}; a third of it: {gap / 3:.3f}")
    print("2. rehearsal")
    closes = []
    for name, data, mc in (("Herwig as data, corrected with Pythia", H, P), ("Pythia as data, corrected with Herwig", P, H)):
        corrected = lambda a, b, c, e, k=FIXED: ratio(a, b, k) * ratio(c, e, 1) / ratio(c, e, FIXED)
        show(name + ": corrected ratio", jackknife(corrected, *data, *mc))
        x = jackknife(lambda a, b, c, e: corrected(a, b, c, e) - ratio(a, b, 1), *data, *mc)
        show("    minus truth", x)
        closes.append(abs(x[0]) < 2 * x[1])
    print("3. wrong efficiency that the correction does not know: shift of the corrected ratio")
    tracking = {}
    for i, v in enumerate(VARIANTS[1:], 1):
        x = [jackknife(lambda a, b, c, e: ratio(a, b, FIXED + i) / ratio(a, b, FIXED) * ratio(a, b, 1) - ratio(a, b, 1), *s, *s) for s in (H, P)]
        tracking[i] = max(abs(a[0]) for a in x)
        print(f"  {v:42s} Herwig {x[0][0]:+.4f}  Pythia {x[1][0]:+.4f}")
    track = np.sqrt(tracking[2] ** 2 + max(tracking[3], tracking[4]) ** 2 + tracking[5] ** 2)
    print(f"  tracking error of the plan: {track:.4f}")
    print("4. events: 68,900 jets opposite a Z boson")
    stat = []
    for name, s in (("Herwig", H), ("Pythia", P)):
        t = s[1].sum(0)[1:]
        mean, square = FLAVOURS @ (t[:, FIXED] / t[:, 0]), FLAVOURS @ (t[:, 3] / t[:, 0])
        one_jet = np.sqrt(square - mean ** 2) / mean
        stat.append(one_jet / np.sqrt(68900) * R[name][0])
        print(f"  {name}: spread of one jet {one_jet:.1f} times the mean, error of R {stat[-1]:.4f}")
    stat = max(stat)
    total = np.hypot(track, stat)
    print(f"  total error of R: {total:.4f} ({100 * total:.1f}%), distance over error {gap / total:.1f}")
    decides = total < gap / 3 and all(closes)
    print("5. from the mixtures to pure jets")
    g = {n: s[0].sum(0) for n, s in (("Herwig", H), ("Pythia", P))}
    fq = FLAVOURS[0]
    pures, errors = {}, {}
    for n in g:
        fg = g[n][0, 4] / g[n][0, 0]
        rho = pure(R[n][0], fg, fq)
        e = {"events": abs(pure(R[n][0] + stat, fg, fq) - rho), "tracking": abs(pure(R[n][0] + track, fg, fq) - rho), "gluon fraction of G": abs(pure(R[n][0], fg - .05, fq) - rho), "gluon fraction of Q": abs(pure(R[n][0], fg, fq + .05) - rho)}
        pures[n], errors[n] = rho, e
        print(f"  {n}: gluon fraction of G {fg:.3f}, of Q {fq:.3f}; pure ratio {rho:.3f}; errors " + ", ".join(f"{k} {v:.3f}" for k, v in e.items()) + f"; together {np.sqrt(sum(v * v for v in e.values())):.3f}")
    print("6. worth for the gluon row")
    p = {k: table("flavours_gl")[f"pythia_{k}"].sum(0) for k in (21, 1)}
    cells = list(f.MOMENTUM["100-200"])
    n = np.diag(p[21])[cells]
    neutral = [0, 1]
    k = [np.r_[f.TERMS["ten"], f.KAON]][0]
    slope = f.slopes(p[21], k)[:10][neutral]
    quark = (n / n.sum()) @ (p[1][np.ix_(cells, [f.C + i for i in neutral])] / np.diag(p[1])[cells][:, None])
    per_unit = 100 * (1 - fq) * float(slope @ quark)
    print(f"  slopes of K0_L and K0_S {slope.round(2).tolist()}, their momentum share in quark jets {(100 * quark).round(2).tolist()}%")
    print(f"  change of the gluon row for one unit of the pure ratio: {per_unit:+.2f}%; between the programs (true labels in this sample): {per_unit * (pures['Herwig'] - pures['Pythia']):+.2f}% from neutral kaons alone")
    worth = {}
    for n in errors:
        worth[n] = {a: abs(per_unit) * b for a, b in errors[n].items()}
        print(f"  {n}: error of the kaon part: " + ", ".join(f"{a} {b:.2f}%" for a, b in worth[n].items()) + f"; together {np.sqrt(sum(b * b for b in worth[n].values())):.2f}%")
    last = max(np.sqrt(sum(b * b for b in w.values())) for w in worth.values())
    print("RULE 1:", "DECIDES" if decides else "DOES NOT DECIDE", "| closes in both directions", closes, "| RULE 2:", "SHRINKS" if last < .25 else "DOES NOT SHRINK", f"({last:.2f}% against 0.25%)")


if __name__ == "__main__":
    make(sys.argv[2]) if sys.argv[1] == "sums" else result()
