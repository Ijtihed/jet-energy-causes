"""The table of causes, second version: Herwig 7 minus Pythia 8 for every kind of jet, relative to the jet that balances a Z boson, split into causes that add up.

python -m jetscope.causes            prints the table
python -m jetscope.causes export     writes products/table_of_causes.csv and products/covariance.csv (one source of uncertainty per cause)
python -m jetscope.causes page       writes the numbers into page/index.html

total      mean response of the jets minus the one measured opposite the Z boson at 150 to 300 GeV (formula of CMS, arXiv:1607.03663)
kaons      neutral kaons in the place of well measured particles (charged pions)
baryons    neutrons and hyperons in the place of well measured particles
other      all other content: protons, charged kaons, photons, electrons and muons, number of particles, hardest particle
curved     what the straight lines of the first three miss: the response as any function of the content (tables/curved.npz, boosted trees)
twice      particles that Herwig hands to the detector simulation twice: neutral kaons and a few other hadrons, one fit for all
open       what nobody has explained
Parts are relative to the same parts of the Z + jet mixture, taken from top pairs, which have the same strong coupling. Median: as in the thesis of A. Potrebko.
Errors: 40 blocks of events of every sample, left out in turn, and the systematic ones listed in SYSTEMATIC. The first version is causes_v1.py.
"""
import csv
import functools
import json
import os
import re
import sys

import numpy as np

from . import flavours as f
from .gluons import fractions
from .scan import CELLS
from .stored import BLOCKS, HERE, TABLES, table

STEPS = ("50-100", "100-200", "200-300")
ROWS = [(name, sample, kind, m) for name, sample, kind, steps in (
    ("u, d, s jets, top pairs", "tl", 1, STEPS), ("u, d, s jets, multijet events", "gl", 1, STEPS),
    ("c jets, top pairs", "tt", 4, STEPS), ("c jets, multijet events", "mj", 4, STEPS), ("c jets, multijet events", "hi", 4, ("300-500", "500-1000")),
    ("b jets, top pairs", "tt", 5, STEPS), ("b jets, multijet events", "mj", 5, STEPS), ("b jets, multijet events", "hi", 5, ("300-500", "500-1000")),
    ("gluon jets, top pairs", "tl", 21, STEPS), ("gluon jets, multijet events", "gl", 21, STEPS)) for m in steps]
IN_USE = {5: {"50-100": -.48, "100-200": -.48, "200-300": -.48, "300-500": -.49, "500-1000": -.50}, 4: {"50-100": -.19, "100-200": -.19, "200-300": -.19, "300-500": -.20, "500-1000": -.21}, 1: {"50-100": -.23, "100-200": -.23, "200-300": -.23}, 21: {"50-100": 1.44, "100-200": 1.11, "200-300": .92}}
THESIS = {1: "u, d, s", 4: "c", 5: "b", 21: "gluon"}
PARTS = ("kaons", "baryons", "other", "curved", "twice", "open")
COLUMNS = PARTS + ("total", "without", "median", "median_without")
GROUPS = {"kaons": (0, 1), "baryons": (2, 4), "other": (3, 5, 6, 7, 8, 9)}      # columns of the ten content terms: K0L, K0S, n, p, hyperons, K+-, photon, e and mu, number, hardest
SAME_EVENTS = {"gl": "mj", "mj": "mj", "tt": "tt", "tl": "tt", "hi": "hi"}      # sets that come from one sample are left out together
MIXTURE = (("tl", 21), ("tl", 1), ("tt", 4), ("tt", 5))      # gluon, u/d/s, c, b, in the order of fractions()
SHARE_ERROR, LABEL_ERROR = 0.02, 0.10      # share of each flavour in the mixture; repaired label of the gluon jets in multijet events, percent
EDGES = np.linspace(.3, 2, 171)
SYSTEMATIC = ("half the change if the slopes of Herwig are used instead of those of Pythia", "the full size of the curved part, on itself and on the open part", "0.02 on each flavour share of the mixture", "0.1% on gluon jets with the repaired label")


@functools.lru_cache(None)
def load():
    """(program, sample, kind) -> tuple of block sums: matrix of 68 columns, histogram; for Herwig also other copies and histogram without copies; sums of the trees"""
    others, hist, curved, out = table("others"), table("responses"), table("curved"), {}
    for s, k in {(s, k) for _, s, k, _ in ROWS}:
        t, n = table("flavours_" + s), f"{s}_{k}"
        out["herwig", s, k] = t[f"herwig_{k}"], hist[n + "_herwig"].astype(float), curved["h_" + n], others[n], hist[n + "_herwig_clean"].astype(float)
        out["pythia", s, k] = t[f"pythia_{k}"], hist[n + "_pythia"].astype(float), curved["p_" + n]
    return out


def spectrum(g, cells):
    w = np.zeros(f.C)
    w[list(cells)] = np.diag(g)[list(cells)]
    return w / w.sum()


def mean(g, w, columns):
    return w @ (g[:f.C][:, columns] / np.maximum(np.diag(g)[:f.C], 1e-9)[:, None])


def fit(g, other=None):
    """Slopes of the response on the ten content terms and on the share of particles made beyond 2.94 cm: neutral kaons, in Herwig together with the other copies"""
    use = np.r_[np.arange(f.C), f.TERMS["ten"], f.KAON]
    a, y = g[np.ix_(use, use)].copy(), g[use, f.Y].copy()
    if other is not None:
        a[-1, :-1] += other[use[:-1]]
        a[:-1, -1] += other[use[:-1]]
        a[-1, -1] += 2 * other[f.KAON] + other[-1]
        y[-1] += other[f.Y]
    live, s = np.diag(a) > 0, np.zeros(len(use))
    s[live] = np.linalg.lstsq(a[np.ix_(live, live)], y[live], rcond=None)[0]
    return s[f.C:]


def median(h, w):
    p = w @ (h / np.maximum(h.sum(1), 1e-9)[:, None])
    s = np.cumsum(p)
    i = np.searchsorted(s, .5)
    return EDGES[i] + (EDGES[1] - EDGES[0]) * (.5 - s[i] + p[i]) / p[i]


def own(h, p, w, medians=True):
    """One kind of jet in percent: COLUMNS without any reference, and the change of the three straight-line parts with the slopes of Herwig"""
    sh, sp, share = fit(h[0], h[3]), fit(p[0]), mean(h[0], w, [f.KAON])[0] + w @ (h[3][:f.C] / np.maximum(np.diag(h[0])[:f.C], 1e-9))
    move = mean(h[0], w, f.TERMS["ten"]) - mean(p[0], w, f.TERMS["ten"])
    line, other_line = (np.array([(s[:10] * move)[list(i)].sum() for i in GROUPS.values()]) for s in (sp, sh))
    ratio = lambda a, b: a / np.where(b > 0, b, 1)
    curved = w @ (ratio(h[2][:, 1], h[2][:, 0]) + ratio(p[2][:, 3], p[2][:, 2]) - ratio(p[2][:, 1], p[2][:, 0])) - line.sum()
    total, twice = mean(h[0], w, [f.Y])[0] - mean(p[0], w, [f.Y])[0], (sh[10] - sp[10]) * share
    m = [median(h[1], w) - median(p[1], w), median(h[4], w) - median(p[1], w)] if medians else [0, 0]
    return 100 * np.r_[line, curved, twice, total - line.sum() - curved - twice, total, total - twice, m], 100 * (other_line - line)


@functools.lru_cache(None)
def result():
    """value [rows, COLUMNS], covariance [rows * COLUMNS, rows * COLUMNS], the reference row (value, error), statistical errors [rows, COLUMNS]"""
    data, z, share = load(), table("reference_hist"), fractions()
    half = np.zeros(f.C)
    half[[6, 7]] = .5      # both momentum steps of the reference count the same, as in its measurement
    ref = table("reference")
    Z = {n: (ref["z_" + n], z[n].astype(float)) for n in ("herwig", "pythia")}
    full = {k: tuple(x.sum(0) for x in v) for k, v in data.items()}
    full_z = {n: tuple(x.sum(0) for x in v) for n, v in Z.items()}
    measured = lambda h, p: 100 * np.array([np.mean(h[0][:, 1] / h[0][:, 0] - p[0][:, 1] / p[0][:, 0]), median(h[1], np.array([.5, .5])) - median(p[1], np.array([.5, .5]))])
    n = len(COLUMNS)

    def jets(view):
        a, b = [], []
        for _, s, k, m in ROWS:
            h, p = view["herwig", s, k], view["pythia", s, k]
            x, y = own(h, p, spectrum(h[0], f.MOMENTUM[m]))
            a.append(x), b.append(y)
        return np.array(a), np.array(b)

    def reference(view, zero):
        each = [own(view["herwig", s, k], view["pythia", s, k], half, medians=False) for s, k in MIXTURE]
        parts, change = np.array([e[0] for e in each]), np.array([e[1] for e in each])
        r = share @ parts
        r[6], r[8:] = zero[0], zero[1]
        r[5] = zero[0] - r[:5].sum()
        r[7] = zero[0] - r[4]
        return r, share @ change, parts

    v, change = jets(full)
    zero = measured(full_z["herwig"], full_z["pythia"])
    r, r_change, parts = reference(full, zero)
    cov, cov_r = np.zeros((v.size, v.size)), np.zeros((n, n))
    for program in ("herwig", "pythia"):
        for sample in ("mj", "tt", "hi", "z"):
            rows, rows_r = [], []
            for i in range(BLOCKS):
                if sample == "z":
                    q = dict(full_z)
                    q[program] = tuple(x - y[i] for x, y in zip(full_z[program], Z[program]))
                    x, y = v, reference(full, measured(q["herwig"], q["pythia"]))[0]
                else:
                    q = {k: tuple(a - b[i] for a, b in zip(c, data[k])) if k[0] == program and SAME_EVENTS[k[1]] == sample else c for k, c in full.items()}
                    x, y = jets(q)[0], reference(q, zero)[0] if sample == "tt" else r
                rows.append((x - y).ravel()), rows_r.append(y)
            for c, d in ((cov, np.array(rows)), (cov_r, np.array(rows_r))):
                d = d - d.mean(0)
                c += (BLOCKS - 1) / BLOCKS * d.T @ d
    value, stat = v - r, np.sqrt(np.diag(cov)).reshape(v.shape)

    def add(moves):
        """moves [rows, 3 or 5]: shift of the first parts; the open part takes the opposite"""
        s = np.zeros(v.shape)
        s[:, :moves.shape[1]] = moves
        s[:, 5] = -moves.sum(1)
        return np.outer(s.ravel(), s.ravel())

    cov += add((change - r_change) / 2)
    for i in range(len(MIXTURE)):
        move = SHARE_ERROR * (parts[i] - share @ parts)[:5]
        cov += add(-np.tile(move, (len(ROWS), 1)))
        cov_r += np.outer(np.r_[move, -move.sum(), np.zeros(n - 6)], np.r_[move, -move.sum(), np.zeros(n - 6)])
        s = np.zeros(v.shape)
        s[:, 7] = move[4]
        cov += np.outer(s.ravel(), s.ravel())
    for i, (_, s, k, _) in enumerate(ROWS):
        one = np.zeros(v.shape)
        one[i, 3], one[i, 5] = value[i, 3], -value[i, 3]
        cov += np.outer(one.ravel(), one.ravel())
        if (s, k) == ("gl", 21):
            one = np.zeros(v.shape)
            one[i, 5:] = LABEL_ERROR
            cov += np.outer(one.ravel(), one.ravel())
    return value, cov, (r, np.sqrt(np.diag(cov_r))), stat


def errors():
    value, cov, _, _ = result()
    return np.sqrt(np.diag(cov)).reshape(value.shape)


def index(sample, kind, momentum):
    return [r[1:] for r in ROWS].index((sample, kind, momentum))


def row(sample, kind, momentum):
    """Values and errors of COLUMNS for one row"""
    i = index(sample, kind, momentum)
    return result()[0][i], errors()[i]


def thesis_curve(kind, sample, momentum):
    """The curve of the thesis at the momenta of these jets"""
    c = np.array(json.load(open(os.path.join(TABLES, "thesis_curves.json"), encoding="utf8"))["Run 2, |eta| < 0.261, [GeV, %]"][THESIS[kind]])
    middle = np.sqrt(np.array(CELLS[:-1]) * np.array(CELLS[1:]))
    return spectrum(table("flavours_" + sample)[f"herwig_{kind}"].sum(0), f.MOMENTUM[momentum]) @ np.interp(np.log(middle), np.log(c[:, 0]), c[:, 1])


def consistent(column, target=None, keep=None):
    """Chi-square of one column against a target (0) with the full covariance, number of rows, probability"""
    from math import erfc, exp, gamma, sqrt
    value, cov, _, _ = result()
    n, j = len(COLUMNS), COLUMNS.index(column)
    use = np.arange(len(ROWS)) if keep is None else np.asarray(keep)
    d, c = value[use, j] - (0 if target is None else np.asarray(target)[use]), cov[np.ix_(use * n + j, use * n + j)]
    x, k = float(d @ np.linalg.solve(c, d)), len(use)
    p = erfc(sqrt(x / 2)) if k % 2 else 0.0      # exact tail of the chi-square distribution
    for i in range(k // 2):
        a = i + (.5 if k % 2 else 0)
        p += exp(-x / 2) * (x / 2) ** a / gamma(a + 1)
    return x, k, p


def main():
    value, cov, (r, er), stat = result()
    e = errors()
    print("Herwig 7 minus Pythia 8 in percent of the response, relative to the jet that balances a Z boson. In brackets the error in the last two digits")
    show = lambda a, b: f"{a:+6.2f}({100 * b:2.0f})"
    print(f"{'':31s}{'GeV':>9s} |{'total':>10s} |" + "".join(f"{q:>10s}" for q in PARTS) + f" |{'without':>10s} |{'median':>10s}{'thesis':>8s}{'without':>10s} | in use")
    curve = [thesis_curve(k, s, m) for _, s, k, m in ROWS]
    for i, (name, s, k, m) in enumerate(ROWS):
        use = IN_USE.get(k, {}).get(m)
        print(f"{name:31s}{m:>9s} |{show(value[i, 6], e[i, 6])} |" + "".join(show(value[i, j], e[i, j]) for j in range(6)) + f" |{show(value[i, 7], e[i, 7])} |{show(value[i, 8], e[i, 8])}{curve[i]:+8.2f}{show(value[i, 9], e[i, 9])} | {'' if use is None else format(use, '+.2f')}")
    print(f"{'jet opposite the Z boson, itself':31s}{'150-300':>8s} |{show(r[6], er[6])} |" + "".join(show(r[j], er[j]) for j in range(6)) + f" |{show(r[7], er[7])} |{show(r[8], er[8])}")
    for text, c, t in (("open part against zero", "open", None), ("median against the curves of the thesis", "median", curve)):
        x, k, p = consistent(c, t)
        print(f"{text}: chi-square {x:.1f} for {k} rows, probability {p:.3f}")
    if sys.argv[1:] == ["export"]:
        export(value, cov, e, curve)
    if sys.argv[1:] == ["page"]:
        page(value, e, curve)


def export(value, cov, e, curve):
    folder = os.path.join(HERE, "products")
    os.makedirs(folder, exist_ok=True)
    keys = [f"{s}_{k}_{m}" for _, s, k, m in ROWS]
    with open(os.path.join(folder, "table_of_causes.csv"), "w", newline="") as out:
        w = csv.writer(out, lineterminator="\n")
        w.writerow(["key", "jets", "GeV"] + [x for c in COLUMNS for x in (c, c + "_error")] + ["thesis", "in_use"])
        for i, (name, s, k, m) in enumerate(ROWS):
            w.writerow([keys[i], name, m] + [f"{x:.4f}" for j in range(len(COLUMNS)) for x in (value[i, j], e[i, j])] + [f"{curve[i]:.4f}", IN_USE.get(k, {}).get(m, "")])
    n = len(COLUMNS)
    names = [f"{key}:{c}" for key in keys for c in PARTS]
    use = [i * n + j for i in range(len(ROWS)) for j in range(6)]
    with open(os.path.join(folder, "covariance.csv"), "w", newline="") as out:
        w = csv.writer(out, lineterminator="\n")
        w.writerow([""] + names)
        for a, i in zip(names, use):
            w.writerow([a] + [f"{x:.6f}" for x in cov[i, use]])
    print("written: products/table_of_causes.csv, products/covariance.csv")


def page(value, e, curve):
    rows = [dict(name=name, momentum=m, value=[round(float(x), 4) for x in value[i]], error=[round(float(x), 4) for x in e[i]], thesis=round(float(curve[i]), 4), in_use=IN_USE.get(k, {}).get(m)) for i, (name, s, k, m) in enumerate(ROWS)]
    path = os.path.join(HERE, "page", "index.html")
    text = open(path, encoding="utf8").read()
    new, n = re.subn(r"(/\* numbers \*/).*?(/\* end \*/)", lambda m: m[1] + " const ROWS = " + json.dumps(rows) + "; " + m[2], text, flags=re.S)
    assert n == 1
    open(path, "w", encoding="utf8", newline="\n").write(new)
    print("written to page/index.html")


if __name__ == "__main__":
    main()
