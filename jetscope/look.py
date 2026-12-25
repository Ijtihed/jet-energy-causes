"""Where does "same particles, same response" fail? A program that looks at every column, without AI.

python -m jetscope.look A B                 prints the strongest lines
python -m jetscope.look limits OUT A1 B1 A2 B2 ...     stores how strong each line gets in pairs that are known to be in order

Both samples go through the same detector. So jets that hold the same particles must have the same mean response. The response (and the charged, neutral
and photon energy alone) is fitted against the content of the jets in B, the fit is subtracted in both samples, and what is left is compared: in slices of
every column, against every kind of particle, in its width and its tails. The fault that is already known (neutral kaons made beyond 2.94 cm are simulated
twice in Herwig) is taken out first. A line is a hint where to look, not a cause.
"""
import json
import os
import sys

import numpy as np

from .scan import CELLS
from .table import NAMES, load

ENERGIES = ("charged", "neutral", "photon")
FINAL = {"protons": (2212,), "charged kaons": (321,), "neutrons": (2112,), "K0_L": (130,), "K0_S": (310,), "hyperons": (3122, 3112, 3222, 3312, 3322, 3334), "photons": (22,)}
DECAYED = {"charm hadrons": (411, 421, 431, 4122), "K*": (313, 323), "rho": (113, 213), "omega": (223,), "eta": (221,), "D*": (413, 423)}
RADII = (0.0, 0.25, 0.5, 1.0, 2.0)
EDGES = {"gen_pt": 24, "gen_eta": 26, "gen_phi": 48, "row": 40, "gen_isolation": 12, "number of particles": 12, "hardest particle": 12, "jet width": 12}
LIMITS = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "tables", "look_limits.json")


class Side:
    """One sample: what is needed for the comparison, one value per jet"""

    def __init__(self, t):
        x, n = t.extra, len(t)
        raw = {k: x["reco_e_" + k] / np.cosh(x["reco_eta"]) for k in ENERGIES}
        self.y = {"jet momentum": t.response, **{k + " energy": raw[k] / t.pt for k in ENERGIES}}
        self.raw, self.pt, self.n = raw, t.pt, n
        p, f = t.particle, t.particle["final"]
        self.column = {"gen_pt": t.pt, "gen_eta": x["gen_eta"], "gen_phi": x["gen_phi"], "row": np.arange(n) / n, "gen_isolation": np.minimum(x["gen_isolation"], 3.0), "hadron_flavour": x["hadron_flavour"].astype(float),
                       "number of particles": np.bincount(p["jet"][f], minlength=n).astype(float), "hardest particle": t.content[:, 9], "jet width": np.bincount(p["jet"][f], (p["share"] * p["distance"])[f], n)}
        self.share = {("final", k, 0.0): t.share(i, final=True) for k, i in FINAL.items()}
        self.share.update({("decayed", k, r): t.share(i, r) for k, i in DECAYED.items() for r in RADII})
        self.known = t.share((311,), 2.94)
        cell = np.digitize(t.pt, CELLS[1:-1])
        self.x = np.column_stack([np.eye(len(CELLS) - 1)[cell], t.content, self.column["hadron_flavour"] == 4, self.column["hadron_flavour"] == 5])
        self.same = np.array([x["gen_pt"], x["gen_eta"], x["gen_phi"]]).T
        self.keep = np.ones(n, bool)


def fitted(a, b):
    """What is left of every energy after the content is taken out with the fit of B, and the known fault in A"""
    left = ({}, {})
    for k in a.y:
        beta = np.linalg.lstsq(b.x[b.keep], b.y[k][b.keep], rcond=None)[0]
        ua, ub = a.y[k] - a.x @ beta, b.y[k] - b.x @ beta
        q = np.column_stack([np.ones(a.keep.sum()), a.known[a.keep]])
        left[0][k], left[1][k] = ua - np.linalg.lstsq(q, ua[a.keep], rcond=None)[0][1] * a.known, ub
    return left


def binned(u, i, n):
    c = np.maximum(np.bincount(i, minlength=n), 1e-9)
    m = np.bincount(i, u, n) / c
    return m, np.maximum(np.bincount(i, u * u, n) / c - m * m, 1e-9) / np.maximum(c, 1)


def box(ua, ub, ca, cb, steps, round_=False):
    """The interval of one column whose difference stands out most from the rest: strength, from, to, difference inside minus outside, its error"""
    both = np.concatenate([ca, cb])
    edges = np.unique(both) if steps is None else np.unique(np.quantile(both, np.linspace(0, 1, steps + 1)))
    if steps is None:
        edges = np.r_[edges, edges[-1] + 1]
    n = len(edges) - 1
    ia, ib = (np.clip(np.searchsorted(edges, c, "right") - 1, 0, n - 1) for c in (ca, cb))
    (ma, va), (mb, vb) = binned(ua, ia, n), binned(ub, ib, n)
    enough = (np.bincount(ia, minlength=n) >= 10) & (np.bincount(ib, minlength=n) >= 10)
    w = enough / (va + vb)
    d = (ma - mb) * w
    D, W = np.r_[0, np.cumsum(d)], np.r_[0, np.cumsum(w)]
    i, j = np.triu_indices(n + 1, 1)
    inside, weight = D[j] - D[i], W[j] - W[i]
    ok = (weight < W[-1] * 0.999) & (weight > 0)
    i, j, inside, weight = i[ok], j[ok], inside[ok], weight[ok]
    gap, error = inside / weight - (D[-1] - inside) / (W[-1] - weight), np.sqrt(1 / weight + 1 / (W[-1] - weight))
    z = np.abs(gap / error)
    k = int(z.argmax())
    lo, hi = edges[i[k]], edges[j[k]]
    if j[k] - i[k] > n / 2 and not round_:      # name the smaller side, if it lies at an end
        if i[k] == 0:
            lo, hi, gap[k] = edges[j[k]], edges[-1], -gap[k]
        elif j[k] == n:
            lo, hi, gap[k] = edges[0], edges[i[k]], -gap[k]
    return float(z[k]), float(lo), float(hi), float(gap[k]), float(error[k])


def slope(ua, ub, xa, xb):
    """Difference of the slopes of what is left on one share"""
    out = []
    for u, x in ((ua, xa), (ub, xb)):
        c = x - x.mean()
        s = (c * u).sum() / max((c * c).sum(), 1e-9)
        out.append((s, ((c * (u - u.mean() - s * c)) ** 2).sum() / max((c * c).sum(), 1e-9) ** 2))
    d, e = out[0][0] - out[1][0], np.sqrt(out[0][1] + out[1][1])
    return abs(d) / max(e, 1e-9), d, e


def lines(a, b):
    """All lines: name -> dict(strength, what, where, from, to, size, error)"""
    ka, kb = a.keep, b.keep
    left, right = fitted(a, b)
    out = {}
    for k in left:
        ua, ub = left[k][ka], right[k][kb]
        for c, steps in {**EDGES, "hadron_flavour": None}.items():
            for side in ((None, 1, -1) if c == "gen_phi" else (None,)):
                ma = np.ones(len(ua), bool) if side is None else a.column["gen_eta"][ka] * side > 0
                mb = np.ones(len(ub), bool) if side is None else b.column["gen_eta"][kb] * side > 0
                z, lo, hi, d, e = box(ua[ma], ub[mb], a.column[c][ka][ma], b.column[c][kb][mb], steps)
                out[f"{k}|{c}{'' if side is None else ' at eta ' + ('above' if side > 0 else 'below') + ' 0'}"] = dict(strength=z, what=k, where=c, side=side, lo=lo, hi=hi, size=d, error=e)
        for name in a.share:
            xa, xb = a.share[name][ka], b.share[name][kb]
            if min((xa > 0).sum(), (xb > 0).sum()) >= 150:
                z, d, e = slope(ua, ub, xa, xb)
                out[f"{k}|{name[0]} {name[1]} beyond {name[2]:g} cm"] = dict(strength=z, what=k, where="species", species=name[1], beyond=name[2], size=d, error=e)
        z, d, e = slope(ua, ub, 1 / a.pt[ka], 1 / b.pt[kb])
        out[f"{k}|GeV"] = dict(strength=z, what=k, where="all", size=d, error=e)
        d, e = ua.mean() - ub.mean(), np.sqrt(ua.var() / len(ua) + ub.var() / len(ub))
        out[f"{k}|mean"] = dict(strength=abs(d) / e, what=k, where="mean", size=d, error=e)
    ua, ub = left["jet momentum"][ka], right["jet momentum"][kb]
    width = lambda u: np.subtract(*np.quantile(u, [.84, .16])) / 2
    r = width(ua) / width(ub)
    e = r * 1.1 * np.sqrt(.5 / len(ua) + .5 / len(ub))
    out["width|all"] = dict(strength=abs(r - 1) / e, what="resolution", where="all", size=np.sign(r - 1) * np.sqrt(abs(width(ua) ** 2 - width(ub) ** 2)), error=e)
    square = [np.minimum(np.abs(u - u.mean()), .4) ** 2 for u in (ua, ub)]
    for c in ("gen_pt", "gen_eta", "gen_phi", "row"):
        z, lo, hi, d, q = box(*square, a.column[c][ka], b.column[c][kb], EDGES[c] // 2)
        out[f"width|{c}"] = dict(strength=z, what="resolution", where=c, lo=lo, hi=hi, size=np.sign(d) * np.sqrt(abs(d)), error=q / (2 * np.sqrt(abs(d)) + 1e-9))
    for x in (.7, .8, .9):
        na, nb = (a.y["jet momentum"][ka] < x).sum(), (b.y["jet momentum"][kb] < x).sum()
        ratio = na / max(nb, 1) * len(ub) / len(ua)
        out[f"tail|response below {x}"] = dict(strength=abs(ratio - 1) / np.sqrt(1 / max(na, 1) + 1 / max(nb, 1)), what="missing jets", where="response", lo=0.3, hi=x, size=1 - ratio, error=np.sqrt(1 / max(na, 1) + 1 / max(nb, 1)))
    twice = [s.keep.sum() - len(np.unique(s.same[s.keep], axis=0)) for s in (a, b)]
    out["repeated jets"] = dict(strength=abs(twice[0] - twice[1]) / np.sqrt(max(sum(twice), 1)), what="repeated jets", where="all", size=(twice[0] - twice[1]) / ka.sum(), error=0.0)
    for k in ENERGIES:
        qa, qb = (np.sort(s.raw[k][s.keep & (s.raw[k] > 0)]) for s in (a, b))
        grid = np.r_[.5, 1, 1.5, 2, 2.5, 3, 3.5, 4, 4.5, 5, 6]
        ca, cb = np.searchsorted(qa, grid), np.searchsorted(qb, grid) * len(ua) / len(ub)
        z = (ca - cb) / np.sqrt(np.maximum(ca + cb, 1))
        empty = [i for i in range(len(grid)) if ca[i] == 0 and cb[i] > 10] or [int(np.abs(z).argmax())]
        i = empty[-1]
        out[f"small values|{k} energy"] = dict(strength=float(abs(z[i])), what=k + " energy", where="small values", lo=0.0, hi=float(qa[0]) if ca[i] == 0 and len(qa) else float(grid[i]), size=1 - ca[i] / max(cb[i], 1), error=0.1)
    return out


def words(name, r):
    pc = lambda s=100: f"{s * r['size']:+.2f} +- {s * r['error']:.2f}"
    w = r["where"]
    if w == "species":
        return f"{r['what']}: changes with the momentum share of {r['species']}" + (f" made beyond {r['beyond']:g} cm" if r["beyond"] else "") + f", by {pc(1)} of their momentum"
    if w == "mean":
        return f"{r['what']}: all jets together {pc()} %"
    if name.endswith("|GeV"):
        return f"{r['what']}: like a shift of {pc(1)} GeV for every jet"
    if r["what"] == "resolution":
        return f"width of the response: A is wider than B as if smeared by {r['size']:+.3f}" if w == "all" else f"width of the response: {w} {r['lo']:.3g} to {r['hi']:.3g}: wider than elsewhere as if smeared by {r['size']:+.3f}"
    if w == "response":
        return f"jets with a response below {r['hi']}: {100 * r['size']:+.0f}% are missing in A"
    if r["what"] == "repeated jets":
        return f"jets that are in A twice: {100 * r['size']:.1f}%"
    if w == "small values":
        return f"{r['what']}: values below {r['hi']:.2f} GeV are missing in A by {100 * r['size']:.0f}%"
    return f"{r['what']}: {w} {r['lo']:.3g} to {r['hi']:.3g}" + ("" if r.get("side") is None else f", eta {'above' if r['side'] > 0 else 'below'} 0") + f": {pc()} % of the generated momentum against the other jets"


def ranked(a, b, limits):
    out = lines(a, b)
    top = {n: limits["lines"].get(n, limits["other"]) for n in out}
    return sorted(((r["strength"] / max(top[n], 3.0), n, r, top[n]) for n, r in out.items()), key=lambda q: -q[0])


def main():
    if sys.argv[1:2] == ["limits"]:
        rows = []
        for fa, fb in zip(sys.argv[3::2], sys.argv[4::2]):
            rows.append({n: r["strength"] for n, r in lines(*(Side(load(f, None, (0, 1e9), leptons=2)) for f in (fa, fb))).items()})
        store(rows, sys.argv[2])
        return
    a, b = (Side(load(f, None, (0, 1e9), leptons=2)) for f in sys.argv[1:3])
    show(a, b, json.load(open(LIMITS)))


def store(rows, path):
    """For every line the largest strength among the pairs that are in order; and how far the strongest line of such a pair goes beyond the largest of the others"""
    names = sorted({n for r in rows for n in r})
    top = {n: max(r.get(n, 0) for r in rows) for n in names}
    out = []
    for i, r in enumerate(rows):
        rest = {n: max(q.get(n, 0) for j, q in enumerate(rows) if j != i) for n in names}
        out.append(max(r[n] / max(rest[n], 3.0) for n in r))
    json.dump({"pairs": len(rows), "alarm": round(float(np.sort(out)[-2]) if len(out) > 2 else 1.5, 2), "strongest line of each pair against the others": [round(float(x), 2) for x in out], "other": round(max(top.values()), 2), "lines": {n: round(float(v), 2) for n, v in top.items()}}, open(path, "w"), indent=1)


def show(a, b, limits, most=14):
    left, right = fitted(a, b)
    print(f"jets {a.n} and {b.n}. Content taken out with the fit of B, known kaon fault taken out of A.")
    print("means of what is left, A minus B, % of the generated momentum: " + ", ".join(f"{k} {100 * (left[k].mean() - right[k].mean()):+.2f} +- {100 * np.sqrt(left[k].var() / a.n + right[k].var() / b.n):.2f}" for k in left))
    print(f"strongest lines. First number: strength in standard errors. In brackets: the largest strength of this line in {limits['pairs']} pairs that are in order. Sorted by the ratio; above {limits['alarm']} is unusual.")
    for ratio, n, r, top in ranked(a, b, limits)[:most]:
        print(f"  {r['strength']:6.1f} [{top:4.1f}]  {words(n, r)}")


if __name__ == "__main__":
    main()
