"""Which parts of the split have a meaning of their own?

python -m jetscope.identify            two tables for gluon jets and b jets

The momentum shares of a jet add up to one. So all slopes can be moved by the same number without changing any prediction, and one species has to
serve as the zero point (proofs: formal/JetFormal/Split.lean). The tables of this project use charged pions: "kaons -0.5%" means "kaons in the
place of charged pions". An exchange of one species for another does not depend on the zero point, and neither does the sum of all content parts.
"Large parts cancel" is safe if the sizes of the parts add up to more than the total for every zero point. The smallest sum is reached with one
of the species as the zero point (theorem movement_min_at_baseline), so trying each one is enough.
"""
import numpy as np

from . import causes_v1 as causes
from . import flavours as f
from . import gluons as g
from .stored import table

SPECIES = ("K0_L", "K0_S", "neutrons", "protons", "hyperons", "charged kaons", "photons", "e, mu", "charged pions")
GROUPS = {"kaons": (0, 1, 5), "p, n": (2, 3), "hyperons": (4,), "photons": (6,), "e, mu": (7,), "charged pions": (8,)}
PIONS = 8


def shares(sums, cells, spectrum):
    """Mean momentum share of the nine species; charged pions are what is left. And number of particles and hardest particle."""
    w = np.zeros(f.C)
    w[list(cells)] = np.diag(spectrum)[list(cells)]
    x = w / w.sum() @ g.shares(sums)
    return np.r_[x[:8], 1 - x[:8].sum()], x[8:]


def slopes(p):
    b = f.slopes(p, f.TERMS["ten"] + [f.KAON])[:10]
    return np.r_[b[:8], 0.0], b[8:]


def content(h, p, spectrum, cells, zero=PIONS, add=0.0):
    """Part of each species with 'zero' as the zero point, then number and hardest; in percent. 'add' moves all slopes by one number."""
    (b, c), (x, u), (y, v) = slopes(p), shares(h, cells, spectrum), shares(p, cells, spectrum)
    return 100 * np.r_[(b - b[zero] + add) * (x - y), c * (u - v)]


def relative(sample, kind, momentum, zero=PIONS, add=0.0):
    """The same relative to the Z + jet mixture: value, covariance"""
    share, cells = g.fractions(), f.MOMENTUM[momentum]

    def value(q, m):
        inside = [content(q["herwig", k], q["pythia", k], q["herwig", g.FLAVOURS[0]], f.MOMENTUM["150-300"], zero, add) for k in g.FLAVOURS]
        return content(m["herwig"], m["pythia"], m["herwig"], cells, zero, add) - share @ inside
    return causes.vary(value, sample, kind)[:2]


def grouped(x):
    """Groups of species, then number and hardest"""
    return np.r_[[x[list(i)].sum() for i in GROUPS.values()], x[9:]]


def movement(x):
    """Sizes of the groups added up"""
    return np.abs(grouped(x)).sum()


def smallest(sample, kind, momentum):
    """The smallest movement over all zero points: each species (every flavour of the mixture then has its own shift), and any common shift.
    With a common shift the sum of sizes is a chain of straight lines in it, so its minimum lies where one group vanishes."""
    parts = [relative(sample, kind, momentum, zero)[0] for zero in range(len(SPECIES))]
    x, d = grouped(parts[PIONS]), grouped(relative(sample, kind, momentum, add=1.0)[0] - parts[PIONS])
    return min([movement(v) for v in parts] + [np.abs(x - x[i] / d[i] * d).sum() for i in range(len(GROUPS)) if abs(d[i]) > 1e-9])


def exchange(sample="gl", kind=21):
    """Change of the response when one percent of the jet momentum moves from charged pions to another species, Pythia. {species: (value, error)}"""
    v, e = g.jackknife(lambda p: slopes(p)[0], table("flavours_" + sample)[f"pythia_{kind}"])
    return dict(zip(SPECIES[:PIONS], zip(v, e)))


def main():
    print("Change of the response in % when 1% of the jet momentum goes from charged pions to this species (Pythia). This is what the data can tell.")
    print(f"{'':16s}" + "".join(f"{q:>18s}" for q in ("gluon jets", "u, d, s jets", "b jets")))
    columns = [exchange(*k) for k in (("gl", 21), ("gl", 1), ("mj", 5))]
    for q in SPECIES[:PIONS]:
        print(f"{q:16s}" + "".join(f"{c[q][0]:+10.2f} +- {c[q][1]:.2f}" for c in columns))
    for name, sample, kind, m in (("gluon jets, 100 to 200 GeV", "gl", 21, "100-200"), ("b jets in top pairs, 100 to 200 GeV", "tt", 5, "100-200"), ("b jets in multijet events, 300 to 500 GeV", "hi", 5, "300-500")):
        print(f"\n{name}: content relative to the Z + jet mixture, %, for each zero point\n{'zero point':16s}" + "".join(f"{q:>15s}" for q in list(GROUPS) + ["number", "hardest"]) + f"{'sum':>8s}{'sizes added':>13s}")
        for zero, q in enumerate(SPECIES):
            v, _ = relative(sample, kind, m, zero)
            print(f"{q:16s}" + "".join(f"{x:+15.2f}" for x in grouped(v)) + f"{v.sum():+8.2f}{movement(v):13.2f}")
        print(f"  whatever the zero point: the sizes add up to at least {smallest(sample, kind, m):.2f}, the sum is {v.sum():+.2f}")


if __name__ == "__main__":
    main()
