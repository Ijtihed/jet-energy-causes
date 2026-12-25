"""S1: python s1_result.py SCOPE    rules in PREREG.md"""
import sys

import numpy as np

sys.path.insert(0, "prototype")
from jetscope.scan import Sums
from jetscope.table import BLOCKS, load

PT = np.array([70, 100, 150, 300])
USE = [0, 1, 2, 3, 4, 5, 6, 7]              # K0_L, K0_S, n, p, hyperons, K+-, photon, e+mu; the rest (pions) is the reference
KAONS = {"H": {0: 1 / 1.35, 1: 1 / 1.35, 5: 1 / 1.28}, "P": {0: 1 / 1.02, 1: 1 / 1.02, 5: 1 / 0.96}}
BARYONS = {"H": {2: None, 3: None, 4: 1 / 1.09}, "P": {2: None, 3: None, 4: 1 / 0.86}}


def sums(j):
    b = np.digitize(j.pt, PT[1:-1])
    n, y, x = np.zeros((BLOCKS, 3)), np.zeros((BLOCKS, 3)), np.zeros((BLOCKS, 3, len(USE)))
    np.add.at(n, (j.block, b), 1), np.add.at(y, (j.block, b), j.response), np.add.at(x, (j.block, b), j.content[:, USE])
    return n, y, x


def view(s, i):
    f = (lambda a: a.sum(0)) if i == 0 else (lambda a: a.sum(0) - a[i - 1])
    n = f(s[0])
    return f(s[1]) / n, f(s[2]) / n[:, None]


def change(share, factor):
    """Change of all shares when some are scaled and the others share the freed momentum in proportion."""
    idx = list(factor)
    new = share.copy()
    new[:, idx] = share[:, idx] * np.array([factor[k] for k in idx])
    rest = [k for k in range(share.shape[1]) if k not in factor]
    scale = (1 - new[:, idx].sum(1)) / (1 - share[:, idx].sum(1))
    new[:, rest] = share[:, rest] * scale[:, None]
    return new - share


def main():
    proton = {"H": float(sys.argv[2]), "P": float(sys.argv[3])}        # measured / simulated proton rate at the Z
    H, P = (load(f"{sys.argv[1]}/{r}", [0], (PT[0], PT[-1]), only=[]) for r in ("63116", "63118"))
    h, p = sums(H), sums(P)
    sh, sp = Sums(H, H.content).slopes(USE), Sums(P, P.content).slopes(USE)
    print("light multijet jets", len(H), len(P))

    def vector(i, j, slope):
        (yh, xh), (yp, xp) = view(h, i), view(p, j)
        out = [(yh - yp).mean()]
        for more in (False, True):
            f = {k: dict(KAONS[k]) for k in "HP"}
            if more:
                for k in "HP":
                    f[k].update({a: (proton[k] if v is None else v) for a, v in BARYONS[k].items()})
            mh, mp = (change(xh, f["H"]) @ slope).mean(), (change(xp, f["P"]) @ slope).mean()
            out += [mh, mp, out[0] + mh - mp, mh - mp]
        return np.array(out + list((xh / xp).mean(0)))

    def with_error(pick):
        v0 = vector(0, 0, pick(0, 0))
        left = [np.array([vector(i, 0, pick(i, 0)) for i in range(1, BLOCKS + 1)]), np.array([vector(0, i, pick(0, i)) for i in range(1, BLOCKS + 1)])]
        return v0, np.sqrt(sum((BLOCKS - 1) / BLOCKS * ((v - v.mean(0)) ** 2).sum(0) for v in left))

    for name, pick in (("slopes of Pythia", lambda i, j: sp[j]), ("slopes of Herwig", lambda i, j: sh[i])):
        v, e = with_error(pick)
        t = lambda k: f"{100 * v[k]:+.2f} +- {100 * e[k]:.2f}"
        print(f"{name}: D0 {t(0)} | kaons scaled: Herwig moves {t(1)}, Pythia {t(2)}, D1 {t(3)}, change {t(4)} | with baryons: Herwig {t(5)}, Pythia {t(6)}, D {t(7)}, change {t(8)}")
        if name.endswith("Pythia"):
            print("   shares Herwig / Pythia:", {n: f"{v[9 + k]:.3f} +- {e[9 + k]:.3f}" for k, n in enumerate(list(H.content_names)[:8])})
            print("   slopes:", {n: round(float(sp[0][k]), 3) for k, n in enumerate(list(H.content_names)[:8])})
            ok = abs(v[4]) > 4 * e[4]
            print("VERDICT:", "EXPLAINS MOST" if ok and abs(v[3]) < abs(v[0]) / 2 else "EXPLAINS PART" if ok else "NO")


if __name__ == "__main__":
    main()
