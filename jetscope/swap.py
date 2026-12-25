"""The swap test: the same events through the CMS detector simulation with one kind of particle handed over as charged pions (cases/22_swap, cases/23_swap_quark)

python -m jetscope.swap        prints it

The table of causes comes from a fit: jets with more kaons have a lower response. A fit shows what goes together. Here the particles are really exchanged, so the change of the simulated response is an effect. It tests how sensitive the response is to these particles, not how many of them there are.

tables/swap.npz    one row per jet of 100 to 200 GeV: event, momentum, momentum shares of K0_L, K0_S, neutrons, hyperons, response as generated, response with neutral kaons as pions (K), response with neutrons and hyperons as pions (N)
    gluon          jets of gg -> gg, events with at least 15% of kaons, or of neutrons and hyperons, in one jet
    quark          u, d, s jets of qq -> qq, all events
    all_gluon      before the choice of events: gluon jets, those above 15% in either, and those below in both that are in a chosen event
"""
import functools

import numpy as np

from . import causes
from .stored import table

SHARES, BASE = slice(2, 6), 6
SWAPS = {"K": ("neutral kaons", 7, (1, 1, 0, 0)), "N": ("neutrons and hyperons", 8, (0, 0, 1, 1))}
PARTON = {"gluon": 21, "quark": 1}


@functools.lru_cache(None)
def slopes(sample="tl", jets="gluon"):
    """Change of the response per unit of momentum share when K0_L, K0_S, neutron or hyperon becomes a charged pion: minus the slopes of the table, Pythia, top pairs (tl) or multijet events (gl). And the 40 values with one block left out"""
    g, use = causes.load()["pythia", sample, PARTON[jets]][0], [0, 1, 2, 4]
    return -causes.fit(g.sum(0))[use], np.array([-causes.fit(g.sum(0) - x)[use] for x in g])


def predicted(sample="tl", jets="gluon"):
    return np.round(slopes(sample, jets)[0], 3)          # the rules of the tests name three digits


def columns(swap, sample="tl", jets="gluon"):
    """Per jet: predicted change, measured change, share of the exchanged kinds"""
    t, (_, i, use) = table("swap")[jets], SWAPS[swap]
    x = t[:, SHARES] * use
    return x @ predicted(sample, jets), t[:, i] - t[:, BASE], x.sum(1)


def drawn(event, draws, seed=4):
    """Weights of the jets when events are drawn with replacement, and where each jet belongs"""
    _, where = np.unique(event, return_inverse=True)
    n = where.max() + 1
    return np.random.default_rng(seed).multinomial(n, np.full(n, 1 / n), draws), where


def factor(p, d, event, draws=1000, weight=1.0):
    """Measured over predicted change: sum(p d) / sum(p p), 1 if the table is right, 0 if the slope has nothing to do with the particles. Error: events drawn with replacement"""
    w, where = drawn(event, draws)
    pd, pp = np.bincount(where, weight * p * d), np.bincount(where, weight * p * p)
    return pd.sum() / pp.sum(), ((w @ pd) / (w @ pp)).std()


@functools.lru_cache(None)
def result(swap, share="all", sample="tl", jets="gluon"):
    p, d, x = columns(swap, sample, jets)
    keep = {"all": x >= 0, "low": x < .15, "high": x >= .15}[share]
    return factor(p * keep, d * keep, table("swap")[jets][:, 0])


@functools.lru_cache(None)
def free(swap, jets="gluon"):
    """The same with a line that need not go through zero: (factor, error), (intercept in percent, error)"""
    p, d, _ = columns(swap, jets=jets)
    w, where = drawn(table("swap")[jets][:, 0], 4000, 7)
    n, sp, sd, spp, spd = (np.bincount(where, q) for q in (np.ones(len(p)), p, d, p * p, p * d))
    def line(v):
        N, P, D, PP, PD = (v @ q for q in (n, sp, sd, spp, spd))
        a = (N * PD - P * D) / (N * PP - P * P)
        return a, 100 * (D - a * P) / N
    (a, b), (la, lb) = line(np.ones(w.shape[1])), line(w)
    return (a, la.std()), (b, lb.std())


@functools.lru_cache(None)
def from_slopes(swap, jets="gluon"):
    """Error of the factor that comes from the error of the slopes in the table (40 blocks). The other errors treat the slopes as exact"""
    t = table("swap")[jets]
    _, d, _ = columns(swap, jets=jets)
    a = [(p * d).sum() / (p * p).sum() for p in ((t[:, SHARES] * SWAPS[swap][2]) @ s for s in slopes(jets=jets)[1])]
    return float(np.sqrt((len(a) - 1) / len(a) * ((a - np.mean(a)) ** 2).sum()))


def interval(swap, jets="gluon"):
    """95% interval, the middle of the drawn events; errors of events only"""
    p, d, _ = columns(swap, jets=jets)
    w, where = drawn(table("swap")[jets][:, 0], 4000, 7)
    return np.percentile((w @ np.bincount(where, p * d)) / (w @ np.bincount(where, p * p)), [2.5, 97.5])


def both(swap):
    """Weighted mean of gluon and quark jets, its error, and the chi-square of the two (one degree of freedom)"""
    (a, ea), (b, eb) = (result(swap, jets=k) for k in PARTON)
    w, v = ea ** -2, eb ** -2
    return (a * w + b * v) / (w + v), (w + v) ** -.5, (a - b) ** 2 / (ea ** 2 + eb ** 2)


def ordinary(swap):
    """Gluon jets, weighted back to jets that nobody chose: jets below 15% in both kinds count more, because most of them were in events that were not simulated"""
    t = table("swap")["gluon"]
    everything, above, chosen_below = table("swap")["all_gluon"]
    p, d, _ = columns(swap)
    below = (t[:, 2:4].sum(1) < .15) & (t[:, 4:6].sum(1) < .15)
    return factor(p, d, t[:, 0], weight=np.where(below, (everything - above) / chosen_below, 1.0))


def untouched(swap, jets="gluon"):
    """Mean change in percent of jets in which the exchanged kinds carry less than 1%: must be zero"""
    _, d, x = columns(swap, jets=jets)
    d = 100 * d[x < .01]
    return d.mean(), d.std() / np.sqrt(len(d))


def average(swap, jets="gluon"):
    """Mean change in percent: predicted, measured, measured minus predicted, error of that difference (events drawn with replacement). Every jet counts the same here; in factor() jets with a large share count more"""
    p, d, _ = columns(swap, jets=jets)
    w, where = drawn(table("swap")[jets][:, 0], 4000, 7)
    n, s = np.bincount(where), np.bincount(where, d - p)
    return 100 * p.mean(), 100 * d.mean(), 100 * (d - p).mean(), 100 * ((w @ s) / (w @ n)).std()


def steps(swap, jets="gluon", edges=(0, .01, .06, .12, .18, .25, .35, 1)):
    """For the graph: mean share, predicted and measured mean change in percent, its error, jets"""
    p, d, x = columns(swap, jets=jets)
    cut = [(x >= a) & (x < b) for a, b in zip(edges, edges[1:])]
    return [(100 * x[c].mean(), 100 * p[c].mean(), 100 * d[c].mean(), 100 * d[c].std() / np.sqrt(c.sum()), int(c.sum())) for c in cut if c.sum() > 5]


def verdict(a, e):
    """The rule of cases/22_swap/PREREG.md and cases/23_swap_quark/PREREG.md"""
    if abs(a - 1) >= 3 * e:
        return "WRONG SIZE"
    return "CONFIRMED" if abs(a - 1) < 2 * e and e < .25 and a > 4 * e else "UNCLEAR"


def value(a):
    """For the claims: ['K'], ['K', 'high'], ['K', 'all', 'gl'], ['free' | 'zero' | 'slopes' | 'from' | 'to' | 'untouched' | 'ordinary' | 'both' | 'average', 'K'], ['jets']; 'quark' in front for quark jets"""
    jets = "quark" if a[0] == "quark" else "gluon"
    a = a[1:] if jets == "quark" else a
    if a[0] in SWAPS:
        return result(*a, *("all", "tl")[len(a) - 1:], jets)
    if a[0] == "jets":
        return len(table("swap")[jets]), 0.0
    if a[0] in ("free", "zero"):
        return free(a[1], jets)[a[0] == "zero"]
    if a[0] in ("from", "to"):
        return interval(a[1], jets)[a[0] == "to"], 0.0
    return {"slopes": lambda s: (from_slopes(s, jets), 0.0), "untouched": lambda s: untouched(s, jets), "ordinary": ordinary, "both": lambda s: both(s)[:2], "average": lambda s: average(s, jets)[2:]}[a[0]](a[1])


def main():
    for jets in PARTON:
        if jets not in table("swap"):
            continue
        t = table("swap")[jets]
        print(f"{jets} jets: {len(t)} of 100 to 200 GeV in {len(np.unique(t[:, 0]))} events, each simulated three times")
        for swap, (name, _, _) in SWAPS.items():
            a, e = result(swap, jets=jets)
            print(f"\n  {name} as charged pions: measured over predicted change {a:.2f} +- {e:.2f}   {verdict(a, e)}")
            print("     95%% interval %.2f to %.2f" % tuple(interval(swap, jets)) + f"; error from the slopes of the table, not included: {from_slopes(swap, jets):.2f}")
            print("     line with a free intercept: %.2f +- %.2f, intercept %+.2f +- %.2f%%" % (*free(swap, jets)[0], *free(swap, jets)[1]))
            if jets == "gluon":
                print("     weighted back to ordinary gluon jets: %.2f +- %.2f" % ordinary(swap))
            for share, text in (("low", "share below 15%"), ("high", "share above 15%")):
                print("     %s: %.2f +- %.2f" % (text, *result(swap, share, jets=jets)))
            print("     with the slopes of multijet events: %.2f +- %.2f" % result(swap, "all", "gl", jets))
            print("     jets without them (share below 1%%): change %+.2f +- %.2f%%" % untouched(swap, jets))
            print("     mean change: predicted %+.2f%%, measured %+.2f%%, difference %+.2f +- %.2f%%" % average(swap, jets))
            for x, p, d, e, n in steps(swap, jets):
                print(f"     share {x:5.1f}%   predicted {p:+6.2f}%   measured {d:+6.2f} +- {e:.2f}%   {n} jets")
        print()
    if "quark" in table("swap"):
        for swap, (name, _, _) in SWAPS.items():
            m, e, c = both(swap)
            print(f"gluon and quark jets together, {name}: {m:.2f} +- {e:.2f}, 95% interval {m - 1.96 * e:.2f} to {m + 1.96 * e:.2f}, chi-square of the two {c:.1f}")


if __name__ == "__main__":
    main()
