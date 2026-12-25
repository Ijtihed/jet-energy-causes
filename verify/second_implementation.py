"""The table of causes a second time, with other code. Reads only tables/, imports nothing from jetscope.

python verify/second_implementation.py        compares every value of the table with this calculation

The helpers fit, mean and spec were written by an auditing AI agent from the definitions, without using the code of the project. The fit solves scaled
normal equations by eigenvectors instead of least squares, medians come from interpolating the summed histogram, the reference is put together by hand.
"""
import csv
import json
import os

import numpy as np

T = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "tables", "")
C, Y, KAON = 10, 67, 65
TEN = list(range(10, 20))
CELL = {"50-100": (0, 1, 2, 3), "100-200": (4, 5, 6), "150-300": (6, 7), "200-300": (7,), "300-500": (8,), "500-1000": (9,)}
NEUTRAL_KAONS, NEUTRAL_BARYONS, REST = [0, 1], [2, 4], [3, 5, 6, 7, 8, 9]


def tab(n):
    with np.load(T + n + ".npz") as f:
        return {k: f[k].astype(float) for k in f.files}


def fit(g, use, y, cut=1e-12):
    i = np.r_[np.arange(C), use].astype(int)
    d = np.sqrt(np.maximum(np.diag(g)[i], 0))
    live = d > 0
    i2, d2 = i[live], d[live]
    w, v = np.linalg.eigh(g[np.ix_(i2, i2)] / d2[:, None] / d2)
    k = w > cut * w.max()
    s = np.zeros(len(i))
    s[live] = (v[:, k] @ ((v[:, k].T @ (g[i2, y] / d2)) / w[k])) / d2
    return s[C:]


def mean(g, cols, w):
    return w @ (g[:C][:, cols] / np.maximum(np.diag(g)[:C], 1e-9)[:, None])


def spec(g, cells):
    w = np.zeros(C)
    w[list(cells)] = np.diag(g)[list(cells)]
    return w / w.sum()


def with_copies(g, o):
    """69th column: share of all particles handed over twice = neutral kaons made beyond 2.94 cm plus the other copies"""
    G = np.zeros((69, 69))
    G[:68, :68] = g
    G[68, :68] = G[:68, 68] = g[KAON, :68] + o[:68]
    G[68, 68] = g[KAON, KAON] + 2 * o[KAON] + o[68]
    return G


def middle(h, w):
    """Median of a mixture of histograms with 170 steps from 0.3 to 2"""
    share = (w[:, None] * h / np.maximum(h.sum(1), 1e-9)[:, None]).sum(0)
    return np.interp(.5, np.r_[0, np.cumsum(share)], np.linspace(.3, 2, 171))


def calculate():
    flav = {s: tab("flavours_" + s) for s in ("gl", "mj", "tt", "tl", "hi")}
    others, hist, curved, zref, zhist = tab("others"), tab("responses"), tab("curved"), tab("reference"), tab("reference_hist")

    def one(s, k, w):
        h, p, n = flav[s][f"herwig_{k}"].sum(0), flav[s][f"pythia_{k}"].sum(0), f"{s}_{k}"
        w = spec(h, w) if isinstance(w, tuple) else w
        H = with_copies(h, others[n].sum(0))
        sp, sh = fit(p, TEN + [KAON], Y), fit(H, TEN + [68], Y)
        d = mean(h, TEN, w) - mean(p, TEN, w)
        line = [float(sum(sp[i] * d[i] for i in g)) for g in (NEUTRAL_KAONS, NEUTRAL_BARYONS, REST)]
        a, b = curved["h_" + n].sum(0), curved["p_" + n].sum(0)
        any_function = sum(w[c] * (a[c, 1] / a[c, 0] + b[c, 3] / b[c, 2] - b[c, 1] / b[c, 0]) for c in range(C) if w[c] > 0)
        total = mean(h, [Y], w)[0] - mean(p, [Y], w)[0]
        twice = (sh[10] - sp[10]) * mean(H, [68], w)[0]
        out = line + [any_function - sum(line), twice, total - any_function - twice, total, total - twice]
        hh, pp = hist[n + "_herwig"].sum(0), hist[n + "_pythia"].sum(0)
        return 100 * np.array(out + [middle(hh, w) - middle(pp, w), middle(hist[n + "_herwig_clean"].sum(0), w) - middle(pp, w)])

    half = np.zeros(C)
    half[6] = half[7] = .5
    n = np.array(json.load(open(T + "mixture.json"))["counts"])[2:].sum(0)[:4]
    ref = sum(x * one(s, k, half) for x, (s, k) in zip(n / n.sum(), (("tl", 21), ("tl", 1), ("tt", 4), ("tt", 5))))
    a, b = zref["z_herwig"].sum(0), zref["z_pythia"].sum(0)
    ref[6] = 100 * (a[:, 1] / a[:, 0] - b[:, 1] / b[:, 0]).mean()
    ref[8] = ref[9] = 100 * (middle(zhist["herwig"].sum(0), np.array([.5, .5])) - middle(zhist["pythia"].sum(0), np.array([.5, .5])))
    ref[5], ref[7] = ref[6] - ref[:5].sum(), ref[6] - ref[4]
    return lambda s, k, m: one(s, k, CELL[m]) - ref


def main():
    value, worst, n = calculate(), 0, 0
    path = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "products", "table_of_causes.csv")
    for r in csv.DictReader(open(path)):
        s, k, m = r["key"].split("_")
        mine = value(s, int(k), m)
        his = np.array([float(r[c]) for c in ("kaons", "baryons", "other", "curved", "twice", "open", "total", "without", "median", "median_without")])
        worst, n = max(worst, np.abs(mine - his).max()), n + len(his)
    print(f"{n} values of the table of causes calculated a second time, largest difference {worst:.5f}%")
    raise SystemExit(int(worst > 0.001 or n != 280))


if __name__ == "__main__":
    main()
