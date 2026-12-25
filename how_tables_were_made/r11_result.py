"""python r11_result.py     rules in PREREG.md: reference by eqs. 26 and 27 of arXiv:1607.03663, parts relative to it, in two conventions"""
import json, sys
import numpy as np
import r4_result as r
from jetscope.scan import BLOCKS
C = r.C
BINS = {"50-100": (0, 1, 2, 3), "100-200": (4, 5, 6), "200-300": (7,), "300-500": (8,), "500-1000": (9,)}
REF = (6, 7)      # 150 to 300 GeV
fr = json.load(open("experiments/R11_reference/fractions.json")); n = np.array(fr["counts"])[2:].sum(0)[:4]; F = dict(zip("gqcb", n / n.sum())); nF = n.sum()
print("mixture at 150 to 300 GeV:", {k: round(v, 3) for k, v in F.items()}, "from", int(nF), "jets, no label:", int(np.array(fr["counts"])[2:].sum(0)[4]))
DIRECT, eDIRECT = -0.324, 0.126
IN_USE = {"50-100": 1.44, "100-200": 1.11, "200-300": 0.92}
S = {}
for s, rec, hi in (("H", "63116", "63076"), ("P", "63118", "63078")):
    a = np.load(f"answers/r6_{rec}.npz"); m = r.blocks("mj", rec); h = r.blocks("hi", hi)
    for k, v in (("g", a["g"]), ("q", a["q"]), ("c", m[4]), ("b", m[5]), ("B", h[5])): S[s + k] = v
top = {k: (r.blocks("tt", k), r.events(k)) for k in ("67840", "67992", "67800")}; share = {"67840": 0.457, "67992": 0.438, "67800": 0.105}
S["Ht"] = r.blocks("tt", "68046")[5]; S["Pt"] = sum(share[k] / n_ * 2e5 * v[5] for k, (v, n_) in top.items())
G = {"kaons": [0, 1, 5], "protons, neutrons": [2, 3], "hyperons": [4], "photons, e, mu": [6, 7], "number, hardest": [8, 9]}


def weight(g, cells):
    w = np.zeros(C); w[list(cells)] = np.diag(g)[list(cells)]; return w / w.sum()


def flavour(h, p, w, far):
    """total, fault, five groups with charged pions as the baseline, five with the average particle as the baseline, sum of the ten terms"""
    tot, _, fault, _ = r.parts(h, p, r.FULL, far, w)
    m = lambda g: w @ (g[:C][:, C + np.arange(10)] / np.maximum(np.diag(g)[:C], 1e-9)[:, None])
    a, b, s = m(h), m(p), r.slopes(p, r.TEN + far)[:10]
    mean = s[:8] @ (a[:8] + b[:8]) / 2      # slope of the average particle; charged pions have slope 0
    s2 = s.copy(); s2[:8] -= mean; pion = -mean * ((1 - a[:8].sum()) - (1 - b[:8].sum()))
    one, two = [s[i] @ (a - b)[i] for i in G.values()], [s2[i] @ (a - b)[i] for i in G.values()]
    return np.r_[tot, fault, one, two, pion, s @ (a - b)]


def everything(T):
    ref_w = weight(T["Hg"], REF)
    each = {f: flavour(T["H" + f], T["P" + f], ref_w, [r.K0]) for f in "gqcb"}
    mix = sum(F[f] * each[f] for f in "gqcb")
    out = [mix] + [each[f] for f in "gqcb"]
    for f, bins in (("g", ("50-100", "100-200", "200-300")), ("q", ("100-200",)), ("b", ("50-100", "100-200", "200-300")), ("B", ("300-500", "500-1000")), ("t", ("50-100", "100-200", "200-300"))):
        for b in bins:
            far = [r.K0, r.A1] if f == "t" else [r.K0]; x = flavour(T["H" + f], T["P" + f], weight(T["Hg" if f in "gq" else "H" + f], BINS[b]), far); out += [x, x - mix]
    return 100 * np.array(out)


names = ["mixture 150-300"] + [f"{n} 150-300" for n in ("gluon", "u, d, s", "c", "b")]
for f, bins in (("gluon", ("50-100", "100-200", "200-300")), ("u, d, s", ("100-200",)), ("b multijet", ("50-100", "100-200", "200-300", "300-500", "500-1000")), ("b top pairs", ("50-100", "100-200", "200-300"))):
    for b in bins: names += [f"{f} {b} alone", f"{f} {b} relative to mixture"]
tot = {k: v.sum(0) for k, v in S.items()}; V = everything(tot); var = 0
for group in (["Hg", "Hq", "Hc", "Hb"], ["Pg", "Pq", "Pc", "Pb"], ["HB"], ["PB"], ["Ht"], ["Pt"]):      # one sample each: its flavours are left out together
    l = np.array([everything({**tot, **{k: tot[k] - S[k][i] for k in group}}) for i in range(BLOCKS)]); var = var + (BLOCKS - 1) / BLOCKS * ((l - l.mean(0)) ** 2).sum(0)
E = np.sqrt(var); each = V[1:5]; eF = np.sqrt(sum((0.02 * (each[i] - V[0])) ** 2 for i in range(4)))      # 0.02 on each fraction
for i, nme in enumerate(names):
    v, e = V[i], np.hypot(E[i], eF if ("mixture" in nme) else 0)
    lab = 0.1 if "gluon" in nme else 0
    print(f"{nme:42s} total {v[0]:+.2f} +- {np.hypot(e[0], lab):.2f}, fault {v[1]:+.2f}, without fault {v[0] - v[1]:+.2f}")
    if nme.startswith(("mixture", "gluon", "u, d, s 100")):
        print("      for charged pions:      " + ", ".join(f"{q} {v[2 + k]:+.2f} +- {e[2 + k]:.2f}" for k, q in enumerate(G)) + f" | sum {v[13]:+.2f} +- {e[13]:.2f}, rest {v[0] - v[1] - v[13]:+.2f}")
        print("      for the average particle: " + ", ".join(f"{q} {v[7 + k]:+.2f} +- {e[7 + k]:.2f}" for k, q in enumerate(G)) + f", charged pions {v[12]:+.2f}")
    if nme.startswith("gluon") and "relative" in nme:
        b = nme.split()[1]; x, ex = v[0], np.hypot(e[0], lab); print(f"      in use {IN_USE[b]:+.2f}:", "IN USE IS LARGER" if IN_USE[b] - abs(x) > 2 * ex else "not excluded")
print(f"direct reference (jet opposite the Z): {DIRECT:+.3f} +- {eDIRECT:.3f}")
json.dump(dict(names=names, value=V.tolist(), error=E.tolist(), fractions=F), open("experiments/R11_reference/result.json", "w"))
