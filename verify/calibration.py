"""Are the error bars right? One program against itself.

python verify/calibration.py [splits]

Each program has 40 blocks of events. Twenty random ones play "program A", the other twenty "program B". Every part of the table of causes must then
be zero, and value / error must scatter with width 1. Nothing here knows the answer from the outside: the same functions make the real table (causes.own).
Not in this test: the column "curved", because its trees were trained for Herwig against Pythia, and the systematic errors, which are zero here.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from jetscope import causes as c, flavours as f, gluons as g
from jetscope.stored import table

NAMES = ("kaons", "baryons", "other", "twice", "open", "total", "median")
ROWS = (("gluon jets, 100 to 200 GeV", ("tl", 21), "100-200"), ("b jets in top pairs, 100 to 200 GeV", ("tt", 5), "100-200"), ("b jets in multijet events, 300 to 500 GeV", ("hi", 5), "300-500"))
SHARE = g.fractions()
HALF = np.zeros(f.C)
HALF[[6, 7]] = .5
NO_CURVE = np.tile([1., 0, 1, 0], (f.C, 1))


def one(a, b, w):
    """Columns of causes.own for a in the place of Herwig and b in the place of Pythia. No copies: they do not belong to a program compared with itself."""
    none = np.zeros_like(c.load()["herwig", "hi", 5][3][0])
    v = c.own((a[0], a[1], NO_CURVE[:, :2], none, a[1]), (b[0], b[1], NO_CURVE), w)[0]
    return np.r_[v[:3], v[4], v[6] - v[:3].sum() - v[4], v[6], v[8]]


def numbers(a, b, own, momentum):
    reference = SHARE @ [one(a[k], b[k], HALF) for k in c.MIXTURE]
    (na, ha), (nb, hb) = a["z"], b["z"]
    total = 100 * np.mean(na[:, 1] / na[:, 0] - nb[:, 1] / nb[:, 0])
    reference[4:] = total - reference[:4].sum(), total, 100 * (c.median(ha, np.array([.5, .5])) - c.median(hb, np.array([.5, .5])))
    return one(a[own], b[own], c.spectrum(a[own][0], f.MOMENTUM[momentum])) - reference


def pull(blocks, own, momentum, rng):
    order = rng.permutation(40)
    side = [{k: tuple(x[order[i:i + 20]] for x in v) for k, v in blocks.items()} for i in (0, 20)]
    whole = [{k: tuple(x.sum(0) for x in v) for k, v in s.items()} for s in side]
    without = lambda s, i: {k: tuple(x - y[i] for x, y in zip(whole[s][k], side[s][k])) for k in blocks}
    left = [np.array([numbers(without(0, i), whole[1], own, momentum) for i in range(20)]), np.array([numbers(whole[0], without(1, i), own, momentum) for i in range(20)])]
    return numbers(*whole, own, momentum) / np.sqrt(sum(19 / 20 * ((x - x.mean(0)) ** 2).sum(0) for x in left))


def pulls(splits):
    """Program, row and value / error [splits, NAMES], for every row and both programs"""
    rng, ref, z = np.random.default_rng(5), table("reference"), table("reference_hist")
    for name, own, momentum in ROWS:
        for program in ("herwig", "pythia"):
            blocks = {k: c.load()[(program, *k)][:2] for k in {*c.MIXTURE, own}}
            blocks["z"] = ref["z_" + program], z[program].astype(float)
            yield program, name, np.array([pull(blocks, own, momentum, rng) for _ in range(splits)])


def main():
    splits, everything = int(sys.argv[1]) if len(sys.argv) > 1 else 40, []
    print(f"width of value / error, one program against itself, {splits} random splits (right: 1.00)\n{'':50s}" + "".join(f"{q:>9s}" for q in NAMES))
    for program, name, p in pulls(splits):
        everything.append(p)
        print(f"{program:7s} {name:42s}" + "".join(f"{x:9.2f}" for x in np.sqrt((p ** 2).mean(0))))
    p = np.concatenate(everything)
    print(f"{'all':50s}" + "".join(f"{x:9.2f}" for x in np.sqrt((p ** 2).mean(0))))
    print(f"beyond 2 errors: {100 * np.mean(np.abs(p) > 2):.1f}% (5% expected for a normal distribution)")


if __name__ == "__main__":
    main()
