"""The method on the programs behind the number in use: does it give that number? (cases/18_older_programs)

python -m jetscope.older        gluon minus light-quark jets, 50 to 100 GeV

tables/older_programs.npz, sums of products per block of events, public multijet samples of 2015. Names: herwigpp (Herwig++, CUETHS1), pythia6 (Z2*), pythia8 (CUETP8M1),
each for gluon jets (_g) and light-quark jets (_q). Columns: 0-9 momentum cell, 10-19 ten content terms, 20 momentum share of far kaons, 21 response
"""
import functools

import numpy as np

from .stored import table

C, Y = 10, 21
STEP = {"50-100": [0, 1, 2, 3], "100-200": [4, 5, 6]}
IN_USE = {"50-100": 1.85, "100-200": 1.38}      # Herwig++ 2.3 minus Pythia 6.4, at the momentum spectrum of these samples, cases/18_older_programs/PREREG.md
KAONS = [10, 11, 15]


def one(h, p, cells):
    """Difference of the mean response, and its kaon part with the slopes of the Pythia of the pair"""
    n = np.diag(h)[cells]
    mean = lambda g: (n / n.sum()) @ (g[cells] / np.diag(g)[cells][:, None])
    d, live = mean(h) - mean(p), np.flatnonzero(np.diag(p)[:20] > 0)
    s = np.zeros(20)
    s[live] = np.linalg.lstsq(p[np.ix_(live, live)], p[live, Y], rcond=None)[0]
    return 100 * np.array([d[Y], s[KAONS] @ d[KAONS]])


@functools.lru_cache(None)
def result(pythia="pythia6", momentum="50-100"):
    """Rows gluon jets, light-quark jets, their difference. Columns total, kaon part. Values and errors."""
    t, cells = table("older_programs"), STEP[momentum]

    def value(hg, pg, hq, pq):
        g, q = one(hg, pg, cells), one(hq, pq, cells)
        return np.array([g, q, g - q])
    return together(value, [[t["herwigpp_g"], t["herwigpp_q"]], [t[pythia + "_g"], t[pythia + "_q"]]])


def together(value, programs):
    """Leave out one block of events at a time. Gluon and quark jets of one program come from the same events, so they lose the same block."""
    order = lambda h, p: (h[0], p[0], h[1], p[1])
    whole, var = [[x.sum(0) for x in p] for p in programs], 0
    for i, p in enumerate(programs):
        left = np.array([value(*order(*[[a - b[k] for a, b in zip(whole[i], p)] if j == i else whole[j] for j in (0, 1)])) for k in range(len(p[0]))])
        var = var + (len(left) - 1) / len(left) * ((left - left.mean(0)) ** 2).sum(0)
    return value(*order(*whole)), np.sqrt(var)


def main():
    for pythia, name in (("pythia6", "Pythia 6 Z2*"), ("pythia8", "Pythia 8 CUETP8M1")):
        for momentum in STEP:
            v, e = result(pythia, momentum)
            print(f"Herwig++ CUETHS1 minus {name}, {momentum} GeV: gluon minus light-quark jets {v[2, 0]:+.2f} +- {e[2, 0]:.2f}, gluon jets alone {v[0, 0]:+.2f} +- {e[0, 0]:.2f}, their kaon part {v[0, 1]:+.2f} +- {e[0, 1]:.2f}")
    print("in use at CMS, Herwig++ 2.3 minus Pythia 6.4:", IN_USE)


if __name__ == "__main__":
    main()
