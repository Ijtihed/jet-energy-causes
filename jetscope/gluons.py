"""Gluon jets and light-quark jets: Herwig 7 minus Pythia 8 by cause, and which program agrees with LEP.

python -m jetscope.gluons        prints the tables

tables/flavours_gl.npz   as in flavours.py, for multijet events with the matrix-element parton as label: 21 = gluon, 1 = u, d, s
tables/pure_jets.npz     per block and momentum cell: number of jets and ten content terms, pure gluon (G) and pure quark (U) scattering; T Herwig with coupling 0.118, M with 0.1244, P Pythia
tables/mixture.json      flavour of the jet opposite a Z boson in Pythia (counts per momentum step), for the reference of CMS
tables/lep_three_jet.npz per block: jets, charged particles, pions, kaons, protons; first row jets 2 and 3 of all events, second row gluon jets
"""
import functools
import json
import os

import numpy as np

from . import flavours as f
from .stored import BLOCKS, TABLES, table

GROUPS = {"kaons": [0, 1, 5], "nucleons": [2, 3], "rest": [4, 6, 7, 8, 9]}      # columns of the ten content terms
IN_USE = ((50, 80, 100, 200, 500), (1.8177, 1.3922, 1.2530, 0.9604, 0.7622))       # FlavorPureGluon of the public CMS tables, percent
MIDDLE = np.sqrt(np.array([50, 60, 70, 85, 100, 125, 150, 200, 300, 500]) * np.array([60, 70, 85, 100, 125, 150, 200, 300, 500, 1000]))
# DELPHI, hep-ex/0106063, Table 3, Y events: value, statistical, systematic. First gluon jets, then quark jets
DELPHI = {"g": {"all": (8.573, .026, .086), "K": (.841, .010, .015), "p": (.485, .009, .008)}, "q": {"all": (7.077, .031, .071), "K": (.737, .012, .013), "p": (.332, .010, .004)}}
SELECTION = 0.03      # error for the simplified copy of the selection, fixed in the rules


def jackknife(value, *samples):
    """value(sums...) and its error, leaving out one block of one sample at a time."""
    whole = [s.sum(0) for s in samples]
    var = 0
    for i, s in enumerate(samples):
        left = np.array([value(*[w - b if k == i else w for k, w in enumerate(whole)]) for b in s])
        var = var + (BLOCKS - 1) / BLOCKS * ((left - left.mean(0)) ** 2).sum(0)
    return value(*whole), np.sqrt(var)


def split(momentum="100-200"):
    """Rows gluon, quark, gluon minus quark; columns total, content, faults, rest."""
    return f.compare("gl", 21, 1, momentum=momentum)


def relative_to_z(momentum="100-200"):
    """Gluon jets relative to the Z + jet mixture, error with 0.1% for the label, and the number in use at the same momentum."""
    v, e = split(momentum)
    zero, e_zero = f.reference()
    n = np.diag(table("flavours_gl")["herwig_21"].sum(0))[list(f.MOMENTUM[momentum])]
    middle = n @ MIDDLE[list(f.MOMENTUM[momentum])] / n.sum()
    return v[0, 0] - zero, np.sqrt(e[0, 0] ** 2 + e_zero ** 2 + 0.1 ** 2), np.interp(np.log(middle), np.log(IN_USE[0]), IN_USE[1])


def fractions():
    """Shares of gluon, u/d/s, c and b jets opposite a Z boson, 150 to 300 GeV."""
    n = np.array(json.load(open(os.path.join(TABLES, "mixture.json")))["counts"])[2:].sum(0)[:4]
    return n / n.sum()


FLAVOURS = (("gl", 21), ("gl", 1), ("mj", 4), ("mj", 5))
PARTS = ("kaons", "nucleons", "other_content", "fault", "rest", "total")
SHARE = 0.02      # error of each flavour share, fixed in the rules


@functools.lru_cache(None)
def cms_formula(momentum="100-200"):
    """The CMS quantity by eqs. 26 and 27 of arXiv:1607.03663. The reference is the difference of each flavour at 150 to 300 GeV times its share in the Z + jet mixture.
    Rows: gluon jets alone, the reference, gluon minus reference, b jets minus reference. Columns: PARTS. Kaons and nucleons count as put in place of charged pions."""
    share = fractions()
    samples = [{k: table("flavours_" + k[0])[f"{s}_{k[1]}"] for k in FLAVOURS} for s in ("herwig", "pythia")]

    def one(h, p, w):
        total, _, fault, _ = f.parts(h, p, f.TERMS["55"], [f.KAON], w)
        x = f.slopes(p, f.TERMS["ten"] + [f.KAON])[:10] * (w @ (shares(h) - shares(p)))
        a = [x[GROUPS["kaons"]].sum(), x[GROUPS["nucleons"]].sum(), x[GROUPS["rest"]].sum(), fault]
        return np.array(a + [total - sum(a), total])

    def spectrum(g, cells):
        w = np.zeros(f.C)
        w[list(cells)] = np.diag(g)[list(cells)]
        return w / w.sum()

    def value(h, p):
        g, b = FLAVOURS[0], FLAVOURS[3]
        zero = sum(s * one(h[k], p[k], spectrum(h[g], f.MOMENTUM["150-300"])) for s, k in zip(share, FLAVOURS))
        gluon, bottom = (one(h[k], p[k], spectrum(h[k], f.MOMENTUM[momentum])) for k in (g, b))
        return 100 * np.array([gluon, zero, gluon - zero, bottom - zero])

    h, p = ({k: v.sum(0) for k, v in s.items()} for s in samples)
    left = [np.array([value({k: h[k] - samples[0][k][i] for k in h}, p) for i in range(BLOCKS)]), np.array([value(h, {k: p[k] - samples[1][k][i] for k in p}) for i in range(BLOCKS)])]
    e = np.sqrt(sum((BLOCKS - 1) / BLOCKS * ((v - v.mean(0)) ** 2).sum(0) for v in left))
    each = 100 * np.array([one(h[k], p[k], spectrum(h[FLAVOURS[0]], f.MOMENTUM["150-300"])) for k in FLAVOURS])
    e[1:] = np.hypot(e[1:], SHARE * np.sqrt(((each - share @ each) ** 2).sum(0)))
    e[[0, 2], 5] = np.hypot(e[[0, 2], 5], 0.1)          # error of the repaired gluon label
    return value(h, p), e


@functools.lru_cache(None)
def b_formula(sample, momentum):
    """b jets of one sample (tt top pairs, mj and hi multijet) minus the same reference: ((with the fault, error), (fault removed from both, error)), percent."""
    share = fractions()
    t = {(n, k): table("flavours_" + k[0])[f"{n}_{k[1]}"] for n in ("herwig", "pythia") for k in FLAVOURS}
    H, P = (table("flavours_" + sample)[f"{n}_5"] for n in ("herwig", "pythia"))
    far = f.FAULTS.get((sample, 5), [f.KAON])

    def one(h, p, g, cells, faults):
        w = np.zeros(f.C)
        w[list(cells)] = np.diag(g)[list(cells)]
        total, _, fault, _ = f.parts(h, p, f.TERMS["55"], faults, w / w.sum())
        return np.array([total, total - fault])

    def flavours(q):
        return np.array([one(q["herwig", k], q["pythia", k], q["herwig", FLAVOURS[0]], f.MOMENTUM["150-300"], [f.KAON]) for k in FLAVOURS])

    def value(q, h, p):
        return 100 * (one(h, p, h, f.MOMENTUM[momentum], far) - share @ flavours(q))

    q, h, p = {k: v.sum(0) for k, v in t.items()}, H.sum(0), P.sum(0)
    left = []
    for n in ("herwig", "pythia"):            # one program at a time; the b jets of the multijet sample are left out together with the reference
        for own in (False, True):
            if own and sample == "mj":
                continue
            rows = []
            for i in range(BLOCKS):
                r = q if own else {k: v - t[k][i] if k[0] == n else v for k, v in q.items()}
                hh = h - H[i] if n == "herwig" and (own or sample == "mj") else h
                pp = p - P[i] if n == "pythia" and (own or sample == "mj") else p
                rows.append(value(r, hh, pp))
            left.append(np.array(rows))
    e = np.sqrt(sum((BLOCKS - 1) / BLOCKS * ((v - v.mean(0)) ** 2).sum(0) for v in left))
    each = 100 * flavours(q)
    e = np.hypot(e, SHARE * np.sqrt(((each - share @ each) ** 2).sum(0)))
    return tuple(zip(value(q, h, p), e))


def weights(cells=range(8)):
    n, w = np.diag(table("flavours_gl")["herwig_21"].sum(0)), np.zeros(f.C)
    w[list(cells)] = n[list(cells)]
    return w / w.sum()


def shares(g):
    return g[:f.C][:, f.C:f.C + 10] / np.maximum(np.diag(g)[:f.C], 1e-9)[:, None]


def content(kind=21):
    """Response through the content, public samples, 50 to 300 GeV: kaons, nucleons, everything else, sum. And the ratio Herwig over Pythia of the ten terms."""
    t, w = table("flavours_gl"), weights()

    def value(h, p):
        a, b = w @ shares(h), w @ shares(p)
        x = 100 * f.slopes(p, f.TERMS["ten"]) * (a - b)
        return np.r_[[x[i].sum() for i in GROUPS.values()], x.sum(), a / b]
    return jackknife(value, t[f"herwig_{kind}"], t[f"pythia_{kind}"])


def pure(a="T", b="P", process="G"):
    """The same for pure gluon (G) or quark (U) scattering without a detector, slopes of the public Pythia sample."""
    t, w = table("pure_jets"), weights()
    slope = f.slopes(table("flavours_gl")["pythia_" + ("21" if process == "G" else "1")].sum(0), f.TERMS["ten"])
    mean = lambda s: w @ (s[:, 1:] / np.maximum(s[:, :1], 1e-9))

    def value(x, y):
        d = 100 * slope * (mean(x) - mean(y))
        return np.r_[[d[i].sum() for i in GROUPS.values()], d.sum(), mean(x) / mean(y)]
    return jackknife(value, t[a + process], t[b + process])


@functools.lru_cache(None)
def lep(program="herwig"):
    """Simulation over measurement, per charged particle: {(jet, particle): (ratio, error)}. Quark jets: twice the mean of jets 2 and 3 minus the gluon jet."""
    def value(s):
        g = s[1, 1:] / s[1, 0]
        q = 2 * s[0, 1:] / s[0, 0] - g
        return np.array([g[2] / g[0], g[3] / g[0], q[2] / q[0], q[3] / q[0]])
    v, e = jackknife(value, table("lep_three_jet")[program])
    out = {}
    for k, (jet, x) in enumerate((("g", "K"), ("g", "p"), ("q", "K"), ("q", "p"))):
        (a, *ea), (b, *eb) = DELPHI[jet][x], DELPHI[jet]["all"]
        m, em = a / b, a / b * np.hypot(np.hypot(*ea) / a, np.hypot(*eb) / b)
        out[jet, x] = v[k] / m, np.sqrt((e[k] / m) ** 2 + (v[k] / m * em / m) ** 2 + SELECTION ** 2)
    return out


def with_lep_rates(momentum="100-200"):
    """Herwig minus Pythia for gluon and quark jets when kaons, protons and neutrons carry the rates measured at LEP in the same kind of jet. {jet: (as simulated, corrected)}"""
    t, w, out = table("flavours_gl"), weights(f.MOMENTUM[momentum]), {}
    total = split(momentum)[0]
    for row, (jet, kind) in enumerate((("g", 21), ("q", 1))):
        h, p = (t[f"{s}_{kind}"].sum(0) for s in ("herwig", "pythia"))
        slope, move = f.slopes(p, list(range(10, 18))), []
        for name, g in (("herwig", h), ("pythia", p)):
            rate, old = lep(name), shares(g)[:, :8]
            new = old.copy()
            new[:, [0, 1, 5]] /= rate[jet, "K"][0]
            new[:, [2, 3]] /= rate[jet, "p"][0]
            free = [4, 6, 7]                 # the other species take the freed momentum in proportion
            changed = [0, 1, 2, 3, 5]
            new[:, free] *= ((1 - new[:, changed].sum(1)) / np.maximum(1 - old[:, changed].sum(1), 1e-9))[:, None]
            move.append(100 * w @ (new - old) @ slope)
        out[jet] = total[row, 0], total[row, 0] + move[0] - move[1]
    return out


def main():
    print("Herwig 7 minus Pythia 8 in percent, multijet events, central jets")
    for m in ("50-100", "100-200", "200-300"):
        v, e = split(m)
        print(m, "GeV")
        for i, n in enumerate(("gluon", "u, d, s", "gluon minus u, d, s")):
            print(f"   {n:20s}" + ", ".join(f"{q} {v[i, k]:+.2f} +- {e[i, k]:.2f}" for k, q in enumerate(f.NAMES)))
        a, b, c = relative_to_z(m)
        x, y = cms_formula(m)
        print(f"   gluon relative to the Z + jet mixture, CMS formula {x[2, 5]:+.2f} +- {y[2, 5]:.2f}, with the measured jet opposite the Z {a:+.2f} +- {b:.2f}, number in use {c:+.2f}")
        print("      parts: " + ", ".join(f"{q} {x[2, k]:+.2f} +- {y[2, k]:.2f}" for k, q in enumerate(PARTS[:5])))
    names = list(GROUPS) + ["sum"]
    for label, (v, e) in (("public samples", content()), ("pure gluon jets", pure()), ("pure gluon jets, higher coupling", pure("M"))):
        print(f"gluon jets, {label}: " + ", ".join(f"{n} {v[k]:+.2f} +- {e[k]:.2f}" for k, n in enumerate(names)) + f" | rates Herwig / Pythia: K+- {v[9]:.3f}, proton {v[7]:.3f}")
    for p in ("herwig", "pythia"):
        print(f"LEP three-jet events, {p} over DELPHI: " + ", ".join(f"{'gluon' if j == 'g' else 'quark'} jets {x} {r:.2f} +- {e:.2f}" for (j, x), (r, e) in lep(p).items()))
    for j, (a, b) in with_lep_rates().items():
        print(f"{'gluon' if j == 'g' else 'quark'} jets, 100 to 200 GeV: as simulated {a:+.2f}, with LEP rates {b:+.2f}")


if __name__ == "__main__":
    main()
