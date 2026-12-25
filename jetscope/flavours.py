"""One flavour relative to another: Herwig 7 minus Pythia 8, split into particle content, simulation faults and the rest.

python -m jetscope.flavours        prints the table

tables/flavours_*.npz hold, per flavour (0 = light, 4 = charm, 5 = b) and block of events, all sums of products of these columns:
  0-9    momentum cell of the jet
  10-19  ten content terms
  20-59  momentum shares of five particle groups in eight momentum steps
  60-64  five jet-shape terms
  65     momentum share of neutral kaons made beyond 2.94 cm
  66     momentum share of a1 mesons beyond 3.59 cm
  67     response (reconstructed over generated momentum)
"""
import numpy as np

from .stored import BLOCKS, table

C, Y = 10, 67
TERMS = {"ten": list(range(10, 20)), "55": list(range(10, 65))}
KAON, A1 = 65, 66
MOMENTUM = {"50-300": range(0, 8), "50-70": (0, 1), "70-100": (2, 3), "100-150": (4, 5), "150-300": (6, 7), "50-100": (0, 1, 2, 3), "100-200": (4, 5, 6), "200-300": (7,), "300-500": (8,), "500-1000": (9,)}      # GeV
FAULTS = {("tt", 5): [KAON, A1]}      # found by the scan; everywhere else only the kaon
COPY, COPY_ERROR = 0.925, 0.10      # response per unit of momentum that is simulated twice, from the kaons; relative error when used for other hadrons
NAMES = ("total", "content", "faults", "rest")


def other_copies(sample, flavour):
    """[blocks, C, 2]: Herwig jets, and their summed momentum share of hadrons other than K0 that are simulated twice (status 11, made beyond 2.94 cm). Zero where no table exists: jets without b and c hadrons."""
    t = table("copies")
    return t.get(f"{sample}_{flavour}", np.zeros((BLOCKS, C, 2)))


def copy_part(n, weight):
    """Response added by them, as a fraction"""
    return COPY * (weight @ (n[:, 1] / np.maximum(n[:, 0], 1e-9)))


def slopes(g, use):
    """Least squares: response against the columns 'use', with a free level per momentum cell."""
    i = np.r_[np.arange(C), use]
    live = i[np.diag(g)[i] > 0]
    s = np.zeros(len(g))
    s[live] = np.linalg.lstsq(g[np.ix_(live, live)], g[live, Y], rcond=None)[0]
    return s[use]


def parts(h, p, terms, faults, weight):
    use, k = np.r_[terms, faults].astype(int), len(terms)
    mean = lambda g, cols: weight @ (g[:C][:, cols] / np.maximum(np.diag(g)[:C], 1e-9)[:, None])
    d, level, sh, sp = mean(h, use) - mean(p, use), mean(h, use), slopes(h, use), slopes(p, use)
    total = (mean(h, [Y]) - mean(p, [Y]))[0]
    content, fault = sp @ d, ((sh - sp)[k:] * level[k:]).sum()
    return np.array([total, content, fault, total - content - fault])


def compare(sample, flavour, reference=0, terms="55", momentum="50-300"):
    """3 x 4 numbers and errors in percent: rows flavour, reference, difference; columns NAMES. Both at the momentum spectrum of the flavour in Herwig."""
    t, pair = table("flavours_" + sample), (flavour, reference)
    H, P = ({f: t[f"{s}_{f}"] for f in pair} for s in ("herwig", "pythia"))

    def value(h, p):
        w = np.zeros(C)
        cells = list(MOMENTUM[momentum])
        w[cells] = np.diag(h[flavour])[cells]
        w /= w.sum()
        a = parts(h[flavour], p[flavour], TERMS[terms], FAULTS.get((sample, flavour), [KAON]), w)
        b = parts(h[reference], p[reference], TERMS[terms], [], w)
        return np.array([a, b, a - b])

    h, p = ({f: x[f].sum(0) for f in pair} for x in (H, P))
    left = [np.array([value({f: h[f] - H[f][k] for f in pair}, p) for k in range(BLOCKS)]), np.array([value(h, {f: p[f] - P[f][k] for f in pair}) for k in range(BLOCKS)])]
    return 100 * value(h, p), 100 * np.sqrt(sum((BLOCKS - 1) / BLOCKS * ((v - v.mean(0)) ** 2).sum(0) for v in left))


def reference(boson="z"):
    """Herwig minus Pythia response of the jet that balances a Z boson (or a photon), 150 to 300 GeV: the zero point of the CMS flavour uncertainty."""
    t = table("reference")
    H, P = (t[f"{boson}_{s}"] for s in ("herwig", "pythia"))
    f = lambda a, b: 100 * np.mean(a[:, 1] / a[:, 0] - b[:, 1] / b[:, 0])
    h, p = H.sum(0), P.sum(0)
    left = [np.array([f(h - x, p) for x in H]), np.array([f(h, p - x) for x in P])]
    return f(h, p), np.sqrt(sum((BLOCKS - 1) / BLOCKS * ((v - v.mean()) ** 2).sum() for v in left))


def cms_quantity(sample, momentum, boson="z"):
    """b jets relative to the Z + jet mixture: ((with the fault, error), (kaon copies removed, error), (all copies removed from the jets and from the mixture, error)) in percent.
    The first two take the reference as simulated (the rule of case 9). The third also takes the copies out of the b and c jets inside the reference; their size there comes from the mixture of the CMS formula."""
    t, (zero, e_zero) = table("flavours_" + sample), reference(boson)
    H, P, N = t["herwig_5"], t["pythia_5"], other_copies(sample, 5)
    cells = list(MOMENTUM[momentum])

    def value(h, p, n):
        w = np.zeros(C)
        w[cells] = np.diag(h)[cells]
        w /= w.sum()
        total, _, fault, _ = parts(h, p, TERMS["55"], FAULTS.get((sample, 5), [KAON]), w)
        kaons = parts(h, p, TERMS["55"], [KAON], w)[2]
        return np.array([total, total - fault, total - kaons - copy_part(n, w)])

    h, p, n = H.sum(0), P.sum(0), N.sum(0)
    left = [np.array([value(h - x, p, n - y) for x, y in zip(H, N)]), np.array([value(h, p - x, n) for x in P])]
    v, e = 100 * value(h, p, n) - zero, 100 * np.sqrt(sum((BLOCKS - 1) / BLOCKS * ((k - k.mean(0)) ** 2).sum(0) for k in left))
    w = np.diag(h)[cells] / np.diag(h)[cells].sum()
    e[2] = np.hypot(e[2], 100 * COPY_ERROR * copy_part(n[cells], w))
    from . import causes_v1 as causes      # here, because causes_v1.py imports this module
    inside, e_inside = (x[causes.PARTS.index("fault")] for x in causes.row("gl", 1, "150-300"))      # light jets hold no copies, so this is minus the copies in the mixture
    v[2] -= inside
    e[2] = np.hypot(e[2], e_inside)
    return tuple(zip(v, np.hypot(e, e_zero)))


if __name__ == "__main__":
    print("Herwig 7 minus Pythia 8 in % of the response, relative to light jets")
    for sample, flavour, name, steps in (("tt", 5, "b, top pairs", ("50-300", "50-70", "70-100", "100-150", "150-300")), ("tt", 4, "c, top pairs", ("50-300",)), ("mj", 5, "b, multijet", ("50-300",)), ("hi", 5, "b, multijet", ("300-500", "500-1000")), ("mj", 4, "c, multijet", ("50-300",)), ("hi", 4, "c, multijet", ("300-500", "500-1000"))):
        for m in steps:
            v, e = compare(sample, flavour, momentum=m)
            print(f"{name:13s} {m:>8s} GeV" + "".join(f"   {q} {a:+.2f} ± {b:.2f}" for q, a, b in zip(NAMES, v[2], e[2])))
    print("\nb jets relative to the Z + jet mixture at 200 GeV (the CMS quantity; number in use 0.48 in size)")
    for sample, name, steps in (("tt", "top pairs", ("50-100", "100-200", "200-300")), ("mj", "multijet", ("50-100", "100-200", "200-300")), ("hi", "multijet", ("300-500", "500-1000"))):
        for m in steps:
            (a, b), (c, d), (g, h) = cms_quantity(sample, m)
            print(f"{name:13s} {m:>8s} GeV   as simulated {a:+.2f} ± {b:.2f}   kaon copies removed {c:+.2f} ± {d:.2f}   all copies removed {g:+.2f} ± {h:.2f}")
