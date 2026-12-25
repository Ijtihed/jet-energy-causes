"""Recomputes the results from the compact tables in tables/. Every table holds sums per block of events (40 blocks), so errors are recomputed too."""
import glob
import json
import os

import numpy as np

from .scan import BLOCKS, CELLS, Sums, number, split

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TABLES = os.path.join(HERE, "tables")


class Stored(Sums):
    """Sums read from a file instead of made from jets."""

    def __init__(self, block):
        self.n_cells, self.block = len(CELLS) - 1, block
        total = block.sum(0)
        self.views = np.concatenate([total[None], total - block])


def table(name):
    with np.load(os.path.join(TABLES, name + ".npz")) as f:
        return {k: f[k] for k in f.files}


def jackknife(f, *samples):
    """f(sample 1, sample 2, ...) with errors from leaving out one block of one sample at a time. A sample is a tuple of arrays [blocks, ...]."""
    full = [tuple(a.sum(0) for a in s) for s in samples]
    value, var = np.asarray(f(*full), float), 0.0
    for i, s in enumerate(samples):
        left = np.array([f(*full[:i], tuple(a.sum(0) - a[k] for a in s), *full[i + 1:]) for k in range(BLOCKS)], float)
        var = var + (BLOCKS - 1) / BLOCKS * ((left - left.mean(0)) ** 2).sum(0)
    return value, np.sqrt(var)


DESCRIPTIONS = {"all ten": range(10), "baryons and kaons": (10, 11), "old three (withdrawn)": (12, 13, 14)}


def budget(part, description="all ten"):
    """Herwig minus Pythia in percent: total, content, one entry per species that breaks the premise, rest."""
    t = table("budget_" + part)
    names = list(t["columns"])
    broken = list(range(15, len(names)))
    parts = split(Stored(t["herwig"]), Stored(t["pythia"]), DESCRIPTIONS[description], broken)
    labels = ["total", "content"] + [names[i] for i in broken] + ["rest"]
    return {k: (100 * p.value, 100 * p.error) for k, p in zip(labels, parts)}


def far_kaon_slope(part):
    t = table("budget_" + part)
    use = list(range(10)) + [15]
    a, b = (Stored(t[s]).slopes(use)[:, -1] for s in ("herwig", "pythia"))
    d = number(a - b[0], a[0] - b)
    return d.value, d.error


def b_baryons(process, truth=0.084):
    """Difference with the kaon copy removed; the same with both programs at the measured b-baryon fraction; the change. Equal weight per momentum bin."""
    t = table("b_baryons")

    def one(n, s):
        r, known = s / np.maximum(n, 1e-9), n[:, :2].sum(1)
        new = np.stack([(1 - truth) * known, truth * known, n[:, 2]], 1)
        return (s.sum(1) / n.sum(1)).mean(), ((new * r).sum(1) / n.sum(1)).mean()

    def f(h, p):
        (a, a1), (b, b1) = one(*h), one(*p)
        return 100 * (a - b), 100 * (a1 - b1), 100 * (a1 - b1 - a + b)

    return jackknife(f, *((t[f"{process}_{s}_n"], t[f"{process}_{s}_s"]) for s in ("herwig", "pythia")))


Z_RATIO = {"herwig": {0: 1.35, 1: 1.35, 5: 1.28}, "pythia": {0: 1.02, 1: 1.02, 5: 0.96}}      # kaons at the Z, simulated over measured


def light_jets_with_measured_kaons():
    """Multijet light jets, 70 to 300 GeV: difference now, and with the kaon shares of both programs scaled to the rates measured at the Z."""
    t = table("budget_mj0")
    slope = Stored(t["pythia_s1"]).slopes(range(8))

    def moved(share, ratio):
        idx = list(ratio)
        new = share.copy()
        new[:, idx] = share[:, idx] / np.array(list(ratio.values()))
        rest = [k for k in range(8) if k not in ratio]
        new[:, rest] *= ((1 - new[:, idx].sum(1)) / (1 - share[:, idx].sum(1)))[:, None]
        return new - share

    def value(i, j):
        out = []
        for s, k in (("herwig", i), ("pythia", j)):
            n, y, x = (t[f"{s}_{q}"].sum(0) - (t[f"{s}_{q}"][k - 1] if k else 0) for q in "nyx")
            out.append(((y / n).mean(), (moved(x / n[:, None], Z_RATIO[s]) @ slope[j]).mean()))
        (yh, mh), (yp, mp) = out
        return np.array([yh - yp, yh - yp + mh - mp]) * 100

    left = [np.array([value(i, 0) for i in range(1, BLOCKS + 1)]), np.array([value(0, j) for j in range(1, BLOCKS + 1)])]
    return value(0, 0), np.sqrt(sum((BLOCKS - 1) / BLOCKS * ((v - v.mean(0)) ** 2).sum(0) for v in left))


def collision_data(sample, cut="main"):
    """Visible K0_S per jet, sample over Pythia, at the jet momentum spectrum of the data."""
    t = table("collision_data")
    w = t["data_jets"].sum(0)
    w = w / w.sum()
    v, e = jackknife(lambda a, b: ((a[0] / a[1]) @ w) / ((b[0] / b[1]) @ w), *((t[f"{s}_{cut}"], t[f"{s}_jets"]) for s in (sample, "pythia")))
    return float(v), float(e)


def same_events():
    """Slope of response(switch off) - response(switch on) against the momentum share of far kaons; mean for affected and unaffected jets."""
    off, on = (json.load(open(os.path.join(TABLES, f"same_events_{s}.json"))) for s in ("off", "on"))
    key = lambda j: (*j["ev"], round(j["pt"], 3), round(j["eta"], 4))
    other = {key(j): j for j in on}
    pairs = [(j, other[key(j)]) for j in off if j["fl"] in (4, 5) and key(j) in other]
    pairs = [(j, k) for j, k in pairs if j["corr"] and k["corr"]]
    x = np.array([j["x_out"] for j, _ in pairs])
    d = np.array([(j["corr"] - k["corr"]) / j["pt"] for j, k in pairs])
    hard = lambda e: ("L", (e[1] - 5000) // 100, e[2]) if 5100 <= e[1] < 7000 else ("g", e[1], e[2])      # showers of one hard event stay together
    group = np.unique([str(hard(j["ev"])) for j, _ in pairs], return_inverse=True)[1]
    f = lambda i: np.array([np.polyfit(x[i], d[i], 1)[0], d[i][x[i] >= 0.05].mean(), d[i][x[i] == 0].mean()])
    rows, rng = [np.flatnonzero(group == g) for g in range(group.max() + 1)], np.random.default_rng(3)
    boot = [f(np.concatenate([rows[g] for g in rng.integers(0, len(rows), len(rows))])) for _ in range(500)]
    return f(np.arange(len(x))), np.std(boot, axis=0), len(x)


def same_events_others():
    """The same jets, kaons and other hadrons fitted together: slope of response(switch off) - response(switch on) for each, and the number of jets with other hadrons."""
    off, on, more = (json.load(open(os.path.join(TABLES, f"same_events_{s}.json"))) for s in ("off", "on", "others"))
    key = lambda j: (*j["ev"], round(j["pt"], 3), round(j["eta"], 4))
    b, o = {key(j): j for j in on}, {key(j): j for j in more}
    rows = [(j, b[key(j)], o[key(j)]) for j in off if j["fl"] in (4, 5) and key(j) in b and key(j) in o]
    rows = [r for r in rows if r[0]["corr"] and r[1]["corr"]]
    X = np.array([(1, r[2]["k"], r[2]["m"]) for r in rows])
    d = np.array([(r[0]["corr"] - r[1]["corr"]) / r[0]["pt"] for r in rows])
    hard = lambda e: ("L", (e[1] - 5000) // 100, e[2]) if 5100 <= e[1] < 7000 else ("g", e[1], e[2])
    group = np.unique([str(hard(r[0]["ev"])) for r in rows], return_inverse=True)[1]
    fit = lambda i: np.linalg.lstsq(X[i], d[i], rcond=None)[0][1:]
    member, rng = [np.flatnonzero(group == g) for g in range(group.max() + 1)], np.random.default_rng(5)
    boot = [fit(np.concatenate([member[g] for g in rng.integers(0, len(member), len(member))])) for _ in range(500)]
    return fit(np.arange(len(d))), np.std(boot, axis=0), int((X[:, 2] > 0).sum())


def benchmark(test, solver):
    """Pairs fully right, pairs with a false accusation, number of pairs."""
    from .bench import judge
    truth = json.load(open(os.path.join(HERE, "benchmark", test, "truth.json")))
    rows = [judge(truth[os.path.basename(p)[:3]], json.load(open(p))) for p in sorted(glob.glob(os.path.join(HERE, "benchmark", test, solver, "w*.json")))]
    return sum(r["fully right"] for r in rows), sum(r["false accusations"] > 0 for r in rows), len(rows)


def small_test(solver):
    """Marks of one solver in the small blind test, from its stored answers and the truth: pairs, clean, found, sized, partly, false"""
    from contextlib import redirect_stdout
    from io import StringIO
    from .exam import mark
    folder = os.path.join(HERE, "benchmark", "small_test")
    with redirect_stdout(StringIO()):
        return mark(os.path.join(folder, "truth.json"), os.path.join(folder, solver + ".json"))


def unlisted(solver, judge=""):
    """Causes nobody listed: found, partly, false claims, clean pairs right. From a judge's table and the key that says who was X, Y, Z. judge "_2": the second round."""
    folder = os.path.join(HERE, "benchmark", "unlisted")
    key = json.load(open(os.path.join(folder, f"key{judge}.json")))
    out = dict.fromkeys(("found", "partly", "false claim", "correct"), 0)
    for line in open(os.path.join(folder, f"verdict{judge}.md"), encoding="utf-8"):
        cell = [c.strip() for c in line.split("|")]
        if len(cell) > 6 and cell[1] in key and key[cell[1]].get(cell[2]) == solver:
            if cell[4] in out:
                out[cell[4]] += 1
            out["false claim"] += cell[5] == "yes"
    return out
