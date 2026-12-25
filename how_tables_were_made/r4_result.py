"""python r4_result.py [closure]     b minus light with equal processes. See PREREG.md. Needs answers/r2/{tt,mj,hi}_RECORD.npz from r2_sums.py"""
import glob, os, sys
import numpy as np
from jetscope.scan import BLOCKS

C, TEN, FULL = 10, list(range(10)), list(range(55))
K0, A1, Y0 = 55, 56, 57
BINS = {"50-300": range(0, 8), "50-70": (0, 1), "70-100": (2, 3), "100-150": (4, 5), "150-300": (6, 7), "300-500": (8,), "500-1000": (9,)}


def blocks(tag, record, scale=1.0):
    with np.load(f"answers/r2/{tag}_{record}.npz") as f:
        return {fl: scale * sum(f[f"{fl}_{k}"] for k in (0, 1)) for fl in (0, 4, 5)}


def events(record):
    n = 0
    for p in glob.glob(f"scope/{record}/[0-9]*.npz"):
        if ".tmp" not in p:
            with np.load(p) as f:
                n += int(f["events"])
    return n


def slopes(g, use):
    i = np.r_[np.arange(C), C + np.asarray(use)]
    live = i[np.diag(g)[i] > 0]
    s = np.zeros(len(g))
    s[live] = np.linalg.lstsq(g[np.ix_(live, live)], g[live, C + Y0], rcond=None)[0]
    return s[C + np.asarray(use)]


def parts(a, b, terms, far, w):
    """total, content, faults, rest of sample a minus b, at the momentum weights w. Content with the mean of the slopes of both."""
    use, na, nb = terms + far, np.diag(a)[:C], np.diag(b)[:C]
    cols = np.r_[C + np.asarray(use), C + Y0]
    ma, mb = a[:C][:, cols] / np.maximum(na, 1e-9)[:, None], b[:C][:, cols] / np.maximum(nb, 1e-9)[:, None]
    sa, sb, k = slopes(a, use), slopes(b, use), len(terms)
    d, la = w @ (ma - mb), w @ ma
    s = (sa[:k] + sb[:k]) / 2 if MEAN else sb[:k]
    content = s @ d[:k] + sb[k:] @ d[k:-1]
    fault = ((sa - sb)[k:] * la[k:-1]).sum()
    return np.array([d[-1], content, fault, d[-1] - content - fault])


def flavours(h, p, terms, cells, pair):
    """parts for flavour 1, flavour 2, and their difference, both at the momentum spectrum of flavour 1 in sample h"""
    one, two, far1 = pair
    w = np.zeros(C); w[list(cells)] = np.diag(h[one])[list(cells)]; w /= w.sum()
    x = parts(h[one], p[one], terms, far1, w)
    y = parts(h[two], p[two], terms, [], w)
    return np.concatenate([x, y, x - y])


def result(H, P, terms, cells, pair):
    th, tp = ({f: v.sum(0) for f, v in s.items()} for s in (H, P))
    v = flavours(th, tp, terms, cells, pair)
    lh = np.array([flavours({f: th[f] - H[f][k] for f in H}, tp, terms, cells, pair) for k in range(BLOCKS)])
    lp = np.array([flavours(th, {f: tp[f] - P[f][k] for f in P}, terms, cells, pair) for k in range(BLOCKS)])
    e = np.sqrt(sum((BLOCKS - 1) / BLOCKS * ((l - l.mean(0)) ** 2).sum(0) for l in (lh, lp)))
    return (100 * v).reshape(3, 4), (100 * e).reshape(3, 4)


def show(title, H, P, bins, pair, descriptions=(("ten", TEN), ("55", FULL))):
    print("==", title)
    for name, terms in descriptions:
        for b in bins:
            v, e = result(H, P, terms, BINS[b], pair)
            for row, lab in ((0, "b"), (1, "light"), (2, "b - light")):
                if row < 2 and b != "50-300" and not title.startswith("high"):
                    continue
                print(f"  {name:3s} {b:8s} {lab:10s}" + "".join(f"  {q} {v[row, i]:+.2f} +- {e[row, i]:.2f}" for i, q in enumerate(("total", "content", "faults", "rest"))), flush=True)
            if b == "50-300" and "against Herwig" not in title:
                t, c, f, r = v[2]
                s = np.hypot(e[2, 3], 0.1 * abs(c))
                print(f"      rule: {'FAULT DOMINATES' if f > 3 * e[2, 2] and f > abs(c) and f > abs(r) else 'fault does not dominate'}; rest {'OPEN' if abs(r) > 2 * s else 'CONSISTENT WITH ZERO'} ({r:+.2f} +- {s:.2f} with 10% of content)")


MEAN = False
if __name__ == "__main__":
    n = {r: events(r) for r in ("67840", "67992", "67800")}
    print("events read", n, "Herwig", events("68046"))
    share = {"67840": 0.457, "67992": 0.438, "67800": 0.105}
    each = {r: blocks("tt", r, share[r] / n[r] * 2e5) for r in n}
    mix = {f: sum(each[r][f] for r in each) for f in (0, 4, 5)}
    H = blocks("tt", "68046")
    small = ["50-300", "50-70", "70-100", "100-150", "150-300"]
    b_light = (5, 0, [K0, A1])
    if "closure" in sys.argv:
        for x, y in (("67840", "67992"), ("67800", "67992")):
            show(f"Pythia {x} against Pythia {y}, no generator difference", blocks("tt", x), blocks("tt", y), small[:1], (5, 0, []))
    else:
        show("top pairs, equal processes: Herwig 68046 against Pythia mixture", H, mix, small, b_light)
        show("top pairs, as before: Herwig 68046 against Pythia one-lepton", H, blocks("tt", "67992"), small[:1], b_light)
        show("multijet: Herwig 63116 against Pythia 63118", blocks("mj", "63116"), blocks("mj", "63118"), small[:1], (5, 0, [K0]))
        MEAN = True
        show("top pairs, equal processes, mean of both slopes", H, mix, small[:1], b_light)
        MEAN = False
        if os.path.exists("answers/r2/hi_63076.npz"):
            show("high momentum: Herwig 63076 against Pythia 63078", blocks("hi", "63076"), blocks("hi", "63078"), ["500-1000"], (5, 0, [K0]))
