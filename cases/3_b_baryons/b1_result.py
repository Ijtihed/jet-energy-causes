"""B1: python b1_result.py SCOPE [multijet] [null]    rules in PREREG.md and PREREG_B1B.md"""
import sys

import numpy as np

sys.path.insert(0, "prototype")
from jetscope.table import BLOCKS, load

MULTIJET = "multijet" in sys.argv
PT = np.array([70, 100, 150, 300] if MULTIJET else [50, 70, 100, 150, 300])
HERWIG, PYTHIA = ("63116", "63118") if MULTIJET else ("68046", "67992")
BARYON, MESON = (5122, 5132, 5232, 5332), (511, 521, 531, 541)
MEASURED = 0.084


def sample(folder, copy, null, rng):
    """Per block, pT bin and class (meson, baryon, none): number of jets, sum of the response."""
    j = load(folder, [5], (PT[0], PT[-1]))
    p = j.particle
    best = np.zeros((len(j), 2))
    for c, ids in enumerate((MESON, BARYON)):
        m = ~p["final"] & np.isin(p["id"], ids)
        np.maximum.at(best[:, c], p["jet"][m], p["share"][m])
    kind = np.where(best.max(1) == 0, 2, best.argmax(1))
    if null:
        has = kind < 2
        kind[has] = rng.permutation(kind[has])
    y = j.response - copy * j.share((311,), 2.9)
    b = np.digitize(j.pt, PT[1:-1])
    n, s = np.zeros((BLOCKS, len(PT) - 1, 3)), np.zeros((BLOCKS, len(PT) - 1, 3))
    np.add.at(n, (j.block, b, kind), 1)
    np.add.at(s, (j.block, b, kind), y)
    return n, s


def numbers(n, s, f):
    """Per pT bin: baryon fraction, mean response, reweighted mean, baryon minus meson response."""
    r = s / np.maximum(n, 1e-9)
    known = n[:, :2].sum(1)
    new = np.stack([(1 - f) * known, f * known, n[:, 2]], 1)
    return {"f": n[:, 1] / known, "mean": s.sum(1) / n.sum(1), "new": (new * r).sum(1) / n.sum(1), "gap": r[:, 1] - r[:, 0]}


def compare(h, p, f=MEASURED):
    w = h[0].sum((0, 2)) / h[0].sum()

    def result(hs, ps):
        a, b = numbers(*hs, f), numbers(*ps, f)
        d0, d1 = a["mean"] - b["mean"], a["new"] - b["new"]
        return {"f H": a["f"], "f P": b["f"], "gap H": a["gap"], "gap P": b["gap"], "D0": d0, "D1": d1, "D1-D0": d1 - d0,
                "equal": np.array([d0.mean(), d1.mean(), (d1 - d0).mean(), (a["new"] - a["mean"]).mean(), (b["new"] - b["mean"]).mean()]),
                "jets": np.array([w @ x for x in (d0, d1, d1 - d0, a["gap"], b["gap"], a["f"], b["f"])])}

    full = lambda x: tuple(v.sum(0) for v in x)
    drop = lambda x, i: tuple(v.sum(0) - v[i] for v in x)
    value = result(full(h), full(p))
    left = [[result(drop(h, i), full(p)) for i in range(BLOCKS)], [result(full(h), drop(p, i)) for i in range(BLOCKS)]]
    error = {}
    for k in value:
        v = [np.array([x[k] for x in side]) for side in left]
        error[k] = np.sqrt(sum((BLOCKS - 1) / BLOCKS * ((x - x.mean(0)) ** 2).sum(0) for x in v))
    return value, error


def main():
    null, rng = "null" in sys.argv, np.random.default_rng(7)
    h, p = sample(f"{sys.argv[1]}/{HERWIG}", 0.925, null, rng), sample(f"{sys.argv[1]}/{PYTHIA}", 0.0, null, rng)
    v, e = compare(h, p)
    m = lambda k, i: f"{100 * v[k][i]:+.2f} +- {100 * e[k][i]:.2f}"
    none = [round(float(x[0][:, :, 2].sum() / x[0].sum()), 4) for x in (h, p)]
    print("NULL: classes shuffled" if null else "B1", "| b jets", int(h[0].sum()), int(p[0].sum()), "| without a b hadron in the list", none)
    print("  pT        b baryons in %: H, P                response baryon - meson: H, P       D0, D1, D1 - D0 in %")
    for i in range(len(PT) - 1):
        print(f"  {PT[i]:3d}-{PT[i + 1]:3d}   {m('f H', i)}  {m('f P', i)}    {m('gap H', i)}  {m('gap P', i)}    {m('D0', i)}   {m('D1', i)}   {m('D1-D0', i)}")
    print(f"  equal weights: D0 {m('equal', 0)}  D1 {m('equal', 1)}  D1 - D0 {m('equal', 2)}   (Herwig moves {m('equal', 3)}, Pythia moves {m('equal', 4)})")
    print(f"  jet weights:   D0 {m('jets', 0)}  D1 {m('jets', 1)}  D1 - D0 {m('jets', 2)}   baryon - meson response H {m('jets', 3)}, P {m('jets', 4)}   b baryons H {m('jets', 5)}, P {m('jets', 6)}")
    for f in (0.063, 0.106, 0.12):
        x, y = compare(h, p, f)
        print(f"  with a true fraction of {f}: D1 {100 * x['equal'][1]:+.2f} +- {100 * y['equal'][1]:.2f}, change {100 * x['equal'][2]:+.2f}")
    d, s = v["equal"][2], e["equal"][2]
    if MULTIJET:
        fh, fp = v["jets"][5], v["jets"][6]
        want = (MEASURED - fh) * -0.0330 - (MEASURED - fp) * -0.0201
        away = abs(d - want) / s
        print(f"  prediction from B1: {100 * want:+.2f}, found {100 * d:+.2f} +- {100 * s:.2f}")
    if null:
        print("NULL", "PASSED" if abs(d) < 2 * s else "FAILED")
    elif MULTIJET:
        print("VERDICT:", "REPEATED" if away < 2 and abs(d) > 4 * s else "NOT REPEATED" if away > 3 else "UNCLEAR")
    else:
        print("VERDICT:", "EXPLAINS PART" if abs(d) >= 0.0015 and abs(d) > 4 * s else "NEGLIGIBLE" if abs(d) < 0.0005 and s < 0.0003 else "SMALL")


if __name__ == "__main__":
    main()
