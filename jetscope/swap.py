"""The swap test: the same events through the CMS detector simulation with one kind of particle handed over as charged pions (cases/22_swap)

python -m jetscope.swap        prints it

The table of causes comes from a fit: jets with more kaons have a lower response. A fit shows what goes together. Here the kaons are really exchanged, so the change of the response is an effect.

tables/swap.npz    jets: one row per gluon jet of 100 to 200 GeV: event, momentum, momentum shares of K0_L, K0_S, neutrons, hyperons, response as generated, response with neutral kaons as pions (K), response with neutrons and hyperons as pions (N)
"""
import functools

import numpy as np

from . import causes
from .stored import table

SHARES, BASE = slice(2, 6), 6
SWAPS = {"K": ("neutral kaons", 7, (1, 1, 0, 0)), "N": ("neutrons and hyperons", 8, (0, 0, 1, 1))}
KINDS = ("K0_L", "K0_S", "neutrons", "hyperons")


@functools.lru_cache(None)
def predicted(sample="tl"):
    """Change of the response per unit of momentum share when the particle becomes a charged pion: minus the slopes of the table, gluon jets of Pythia in top pairs (tl) or multijet events (gl)"""
    s = causes.fit(causes.load()["pythia", sample, 21][0].sum(0))[[0, 1, 2, 4]]
    return -np.round(s, 3)          # the rule of the test names three digits


def columns(swap, sample="tl"):
    """Per jet: predicted change, measured change, share of the exchanged kinds"""
    t, (_, i, use) = table("swap")["jets"], SWAPS[swap]
    x = t[:, SHARES] * use
    return x @ predicted(sample), t[:, i] - t[:, BASE], x.sum(1)


def factor(p, d, event, draws=1000):
    """Measured over predicted change: sum(p d) / sum(p p), 1 if the table is right, 0 if the slope has nothing to do with the particles. Error: events drawn with replacement"""
    _, where = np.unique(event, return_inverse=True)
    n = where.max() + 1
    pd, pp = np.bincount(where, p * d, n), np.bincount(where, p * p, n)
    w = np.random.default_rng(4).multinomial(n, np.full(n, 1 / n), draws)
    return pd.sum() / pp.sum(), ((w @ pd) / (w @ pp)).std()


@functools.lru_cache(None)
def result(swap, jets="all", sample="tl"):
    p, d, x = columns(swap, sample)
    keep = {"all": x >= 0, "low": x < .15, "high": x >= .15}[jets]
    return factor(p * keep, d * keep, table("swap")["jets"][:, 0])


def untouched(swap):
    """Mean change in percent of jets in which the exchanged kinds carry less than 1%: must be zero"""
    _, d, x = columns(swap)
    d = 100 * d[x < .01]
    return d.mean(), d.std() / np.sqrt(len(d))


def steps(swap, edges=(0, .01, .06, .12, .18, .25, .35, 1)):
    """For the graph: mean share, predicted and measured mean change in percent, its error, jets"""
    p, d, x = columns(swap)
    cut = [(x >= a) & (x < b) for a, b in zip(edges, edges[1:])]
    return [(100 * x[c].mean(), 100 * p[c].mean(), 100 * d[c].mean(), 100 * d[c].std() / np.sqrt(c.sum()), int(c.sum())) for c in cut if c.sum() > 5]


def verdict(a, e):
    """The rule of cases/22_swap/PREREG.md"""
    if abs(a - 1) >= 3 * e:
        return "WRONG SIZE"
    return "CONFIRMED" if abs(a - 1) < 2 * e and e < .25 and a > 4 * e else "UNCLEAR"


def main():
    t = table("swap")["jets"]
    print(f"{len(t)} jets of 100 to 200 GeV in {len(np.unique(t[:, 0]))} events, each simulated three times")
    for swap, (name, _, _) in SWAPS.items():
        a, e = result(swap)
        print(f"\n{name} as charged pions: measured over predicted change {a:.2f} +- {e:.2f}   {verdict(a, e)}")
        for jets, text in (("low", "share below 15%"), ("high", "share above 15%")):
            print("   %s: %.2f +- %.2f" % (text, *result(swap, jets)))
        print("   with the slopes of multijet events: %.2f +- %.2f" % result(swap, "all", "gl"))
        print("   jets without them (share below 1%%): change %+.2f +- %.2f%%" % untouched(swap))
        for x, p, d, e, n in steps(swap):
            print(f"   share {x:5.1f}%   predicted {p:+6.2f}%   measured {d:+6.2f} +- {e:.2f}%   {n} jets")


if __name__ == "__main__":
    main()
