"""The table of causes, FIRST VERSION, kept for the record and for the checks that were made with it. The current one is causes.py.

python -m jetscope.causes_v1         prints it

Parts: 'fault' particles simulated twice, kaons and a few other hadrons (minus the same fault inside the mixture), 'kaons' and 'nucleons' (protons, neutrons) in the place of charged pions, 'other_content' hyperons, photons, leptons, number and hardest particle,
'rest' what nobody has explained. Parts and total use the same zero point, so the parts add up to the total.
"""
import functools

import numpy as np

from . import flavours as f
from . import gluons as g
from .stored import BLOCKS, table

ROWS = [(name, sample, kind, m) for name, sample, kind, steps in (
    ("u, d, s jets, multijet events", "gl", 1, ("50-100", "100-200", "200-300")),
    ("c jets, top pairs", "tt", 4, ("50-100", "100-200", "200-300")),
    ("c jets, multijet events", "mj", 4, ("50-100", "100-200", "200-300")), ("c jets, multijet events", "hi", 4, ("300-500", "500-1000")),
    ("b jets, top pairs", "tt", 5, ("50-100", "100-200", "200-300")),
    ("b jets, multijet events", "mj", 5, ("50-100", "100-200", "200-300")), ("b jets, multijet events", "hi", 5, ("300-500", "500-1000")),
    ("gluon jets, multijet events", "gl", 21, ("50-100", "100-200", "200-300"))) for m in steps]
IN_USE = {5: {"50-100": -.48, "100-200": -.48, "200-300": -.48, "300-500": -.49, "500-1000": -.50}, 4: {"50-100": -.19, "100-200": -.19, "200-300": -.19, "300-500": -.20, "500-1000": -.21}, 1: {"50-100": -.23, "100-200": -.23, "200-300": -.23}, 21: {"50-100": 1.44, "100-200": 1.11, "200-300": .92}}      # public CMS table Summer19UL16_V7_MC, FlavorPure sources


PARTS = g.PARTS + ("without",)      # the last one: total without the fault


def one(h, p, spectrum, cells, n):
    """Total and parts for one flavour, in percent, order of PARTS. n: the other hadrons that are simulated twice (flavours.other_copies)"""
    w = np.zeros(f.C)
    w[list(cells)] = np.diag(spectrum)[list(cells)]
    w /= w.sum()
    total, _, fault, _ = f.parts(h, p, f.TERMS["55"], [f.KAON], w)
    fault += f.copy_part(n, w)
    x = f.slopes(p, f.TERMS["ten"] + [f.KAON])[:10] * (w @ (g.shares(h) - g.shares(p)))
    a = [x[i].sum() for i in g.GROUPS.values()] + [fault]
    return 100 * np.array(a + [total - sum(a), total, total - fault])


def vary(value, sample, kind):
    """value(q, m): numbers from the sums q of the four flavours of the mixture and the sums m of the jets.
    Returns them, their covariance matrix from leaving out blocks (all tables of one program at once), q and m."""
    names = ("herwig", "pythia")
    t = {(n, k): table("flavours_" + k[0])[f"{n}_{k[1]}"] for n in names for k in g.FLAVOURS}
    own = {n: table("flavours_" + sample)[f"{n}_{kind}"] for n in names}
    for k in g.FLAVOURS:
        t["copies", k] = f.other_copies(*k)
    own["copies"] = f.other_copies(sample, kind)
    same = sample in ("gl", "mj")            # the jets come from the sample that gives the reference
    source = {"herwig": ("herwig", "copies"), "pythia": ("pythia",)}
    q, mine, cov = {k: v.sum(0) for k, v in t.items()}, {n: v.sum(0) for n, v in own.items()}, 0
    for n in names:
        for part in (("both",) if same else ("reference", "jets")):
            rows = []
            for i in range(BLOCKS):
                r = q if part == "jets" else {k: v - t[k][i] if k[0] in source[n] else v for k, v in q.items()}
                m = mine if part == "reference" else {k: v - own[k][i] if k in source[n] else v for k, v in mine.items()}
                rows.append(value(r, m))
            d = np.array(rows) - np.mean(rows, 0)
            cov = cov + (BLOCKS - 1) / BLOCKS * d.T @ d
    return value(q, mine), cov, q, mine


def mixture(q):
    """Parts of the four flavours of the mixture at the momentum of the reference"""
    return np.array([one(q["herwig", k], q["pythia", k], q["herwig", g.FLAVOURS[0]], f.MOMENTUM["150-300"], q["copies", k]) for k in g.FLAVOURS])


@functools.lru_cache(None)
def row(sample, kind, momentum):
    share = g.fractions()
    v, cov, q, mine = vary(lambda q, m: one(m["herwig"], m["pythia"], m["herwig"], f.MOMENTUM[momentum], m["copies"]) - share @ mixture(q), sample, kind)
    each = mixture(q)
    e = np.sqrt(np.diag(cov) + (g.SHARE ** 2 * (each - share @ each) ** 2).sum(0))
    w = np.diag(mine["herwig"])[list(f.MOMENTUM[momentum])]
    e[[3, 4, 6]] = np.hypot(e[[3, 4, 6]], 100 * f.COPY_ERROR * f.copy_part(mine["copies"][list(f.MOMENTUM[momentum])], w / w.sum()))
    if kind == 21:
        e[5] = np.hypot(e[5], 0.1)          # error of the repaired gluon label
    return v, e


def main():
    print("Herwig 7 minus Pythia 8 in percent of the response, relative to the Z + jet mixture")
    print(f"{'':31s}{'GeV':>9s} {'total':>15s} |" + "".join(f"{q:>17s}" for q in PARTS[:5]) + f"{'without fault':>17s} | in use")
    for name, sample, kind, m in ROWS:
        v, e = row(sample, kind, m)
        use = IN_USE.get(kind, {}).get(m)
        print(f"{name:31s}{m:>9s} {v[5]:+6.2f} +- {e[5]:.2f}  |" + "".join(f"   {v[i]:+6.2f} +- {e[i]:.2f}" for i in (0, 1, 2, 3, 4, 6)) + f" | {'' if use is None else format(use, '+.2f')}")


if __name__ == "__main__":
    main()
