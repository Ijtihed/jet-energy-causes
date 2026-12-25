"""H2, third design: the amount of kaons itself. python h2_third.py     rules in PREREG.md, tables from h2_explore.py collect"""
import json
import sys

import numpy as np

sys.path.insert(0, "demo"), sys.path.insert(0, "experiments/H2_kaon_design")
from h2_result import OUT, jackknife
from jetscope import flavours as f
from jetscope.stored import table

STEPS, FULL, BLOCKS = np.array([1, 1.5, 2, 3, 4, 6, 9, 13, 20.]), (15, 25), 40
N = (len(STEPS) - 1) * 3
PROGRAMS = ("herwig", "pythia")
NAMES = ("none", "20% lower everywhere", "30% lower at 20 cm", "momentum tilt +0.1", "momentum tilt -0.1", "1% lower per charged particle above 25")
c = np.array(json.load(open(f"{OUT}/strange_share.json"))["counts"])[1:3].sum(0)
SHARE = c[[0, 1, 5, 2]] / c[[0, 1, 5, 2]].sum()      # gluon, u or d, s, c
KINDS = (1, 2, 4, 3)


class Sample:
    def __init__(self, name):
        with np.load(f"{OUT}/wide_{name}.npz") as z, np.load(f"{OUT}/charged_{name}.npz") as y:
            j, s, t, charged = z["jets"], z["seen"], z["true"], y["charged"]
        good = (j[:, 2] > 100) & (j[:, 2] < 200)
        s, t, new = s[good[s[:, 0].astype(int)] & (s[:, 3] < 20) & (s[:, 1] < 20)], t[good[t[:, 0].astype(int)]], np.cumsum(good) - 1
        self.block, self.kind, self.pt, self.full, self.both = j[good, 0].astype(int), j[good, 1].astype(int), j[good, 2].astype(float), j[good, 3], j[good, 4]
        self.charged = charged[good]
        third = np.digitize(self.charged, FULL)
        self.j, self.k, self.w, self.r = new[s[:, 0].astype(int)], s[:, 1], s[:, 2], s[:, 3]
        self.tj, self.tk = new[t[:, 0].astype(int)], t[:, 1]
        self.cell = np.digitize(self.k, STEPS[1:-1]) + 8 * third[self.j]
        self.inside = (self.tk > 1) & (self.tk < 20)
        self.tcell = np.digitize(self.tk, STEPS[1:-1]) + 8 * third[self.tj]
        self.truth = np.bincount(self.tj[self.inside], self.tk[self.inside], len(self.pt)) / self.pt
        self.hard = np.bincount(self.tj[self.tk > 20], self.tk[self.tk > 20], len(self.pt)) / self.pt

    def counts(self):
        """found and true number per block and cell"""
        a, b = np.zeros((BLOCKS, N)), np.zeros((BLOCKS, N))
        np.add.at(a, (self.block[self.j], self.cell), self.w)
        np.add.at(b, (self.block[self.tj[self.inside]], self.tcell[self.inside]), 1)
        return np.concatenate([a, b], 1)

    def stress(self, i):
        tilt = lambda s: (self.k / 4) ** s
        return (1, .8, 1 - .3 * self.r / 20, tilt(.1), tilt(-.1), np.clip(1 - .01 * np.maximum(self.charged[self.j] - 25, 0), .5, 1))[i]

    def sums(self, change=0):
        """[block, all or one of KINDS, quantity]: jets, true 1 to 20 GeV, true above 20 GeV, all K0_S, found momentum share per cell"""
        found = np.zeros((len(self.pt), N))
        np.add.at(found, (self.j, self.cell), self.w * self.stress(change) * self.k / self.pt[self.j])
        x, out = np.column_stack([np.ones(len(self.pt)), self.truth, self.hard, self.full, found]), []
        for m in [np.ones(len(self.pt), bool)] + [self.kind == k for k in KINDS]:
            s = np.zeros((BLOCKS, x.shape[1]))
            np.add.at(s, self.block[m], x[m])
            out.append(s)
        return np.stack(out, 1)

    def per_jet(self, e):
        return np.bincount(self.j, self.w * self.k / e[self.cell], len(self.pt)) / self.pt


eff = lambda c: np.where(c[:N] > 0, c[:N], 1e9) / np.maximum(c[N:], 1)
mix = lambda q, x: SHARE @ (x[1:] / q[1:, 0])


def truth(g, q, i=1):
    a, b = g[0, i] / g[0, 0], mix(q, q[:, i])
    return 100 * np.array([a, b, a - b])


def found(g, q, c):
    a, b = g[0, 4:] @ (1 / eff(c)) / g[0, 0], mix(q, q[:, 4:] @ (1 / eff(c)))
    return 100 * np.array([a, b, a - b])


def main():
    d = {f"{s}_{p}": Sample(f"{s}_{p}") for s in ("mj", "tt") for p in PROGRAMS}
    s, count = {k: v.sums() for k, v in d.items()}, {p: d[f"mj_{p}"].counts() for p in PROGRAMS}
    line = lambda name, x: print(f"  {name:52s}" + "  ".join(f"{a:+.3f} +- {b:.3f}" for a, b in zip(*x)))
    print("jet opposite a Z boson, 100 to 200 GeV, no b: gluon, u or d, s, c:", SHARE.round(3).tolist())
    print("columns K(G), K(Q), K(G) - K(Q) in percent of the jet momentum, K0_S")
    T, H = {}, {}
    for p in PROGRAMS:
        g, q = s[f"mj_{p}"], s[f"tt_{p}"]
        T[p], H[p] = jackknife(truth, g, q), jackknife(lambda a, b: truth(a, b, 2), g, q)
        line(f"{p}: true, 1 to 20 GeV", T[p]), line(f"{p}: true, above 20 GeV", H[p]), line(f"{p}: true, all", jackknife(lambda a, b: truth(a, b, 3), g, q))
        r = jackknife(lambda a, b: (lambda t: t[:1] / t[1:2])(truth(a, b, 3)), g, q)
        print(f"  {p}: ratio G over Q, all K0_S {r[0][0]:.3f} +- {r[1][0]:.3f}")
    gap = T["herwig"][0] - T["pythia"][0]
    print("  distance between the programs, 1 to 20 GeV:", gap.round(3).tolist(), "relative to Pythia:", (gap / T["pythia"][0]).round(3).tolist())
    print("rehearsal: found with the efficiency of the other program, over truth, minus 1")
    off = {}
    for p, o in (PROGRAMS, PROGRAMS[::-1]):
        off[p] = jackknife(lambda g, q, c: (found(g, q, c) / truth(g, q) - 1)[:2], s[f"mj_{p}"], s[f"tt_{p}"], count[o])
        line(f"{p} as data", off[p])
        both = jackknife(lambda g, q, c: found(g, q, c) - truth(g, q), s[f"mj_{p}"], s[f"tt_{p}"], count[o])
        off[p + "3"] = both
        line(f"{p} as data, in percent of the jet momentum", both)
    print("wrong efficiency that the correction does not know: relative shift of K(G), K(Q); shift of the difference")
    shift = {}
    for i, name in enumerate(NAMES[1:], 1):
        x = []
        for p in PROGRAMS:
            e = count[p].sum(0)
            a, b = found(d[f"mj_{p}"].sums(i).sum(0), d[f"tt_{p}"].sums(i).sum(0), e), found(s[f"mj_{p}"].sum(0), s[f"tt_{p}"].sum(0), e)
            x.append(np.r_[(a / b - 1)[:2], (a - b)[2]])
        shift[i] = np.abs(x).max(0)
        print(f"  {name:42s}", np.round(x, 4).tolist())
    track = np.sqrt((shift[1] / 2) ** 2 + shift[2] ** 2 + np.maximum(shift[3], shift[4]) ** 2 + shift[5] ** 2)
    stat = []
    for p in PROGRAMS:
        t, e, one = d[f"tt_{p}"], eff(count[p].sum(0)), []
        y = t.per_jet(e)
        m = [np.array([(y[t.kind == k] ** n).mean() for k in KINDS]) @ SHARE for n in (1, 2)]
        stat.append(np.sqrt(m[1] - m[0] ** 2) / m[0] / np.sqrt(68900))
    stat = max(stat)
    for i, name in enumerate(("K(G)", "K(Q)")):
        bias = max(abs(off[p][0][i]) for p in PROGRAMS)
        ev = stat if i else off["pythia"][1][0]
        whole, far = np.sqrt(bias ** 2 + track[i] ** 2 + ev ** 2), gap[i] / T["pythia"][0][i]
        print(f"RULE {name}: rehearsal {100 * bias:.1f}%, tracking {100 * track[i]:.1f}%, events {100 * ev:.1f}%, together {100 * whole:.1f}%; distance {100 * far:.0f}%, a third {100 * far / 3:.1f}%:", "DECIDES" if whole < far / 3 else "DOES NOT DECIDE")
    print("the gluon row (relative to a Z boson), neutral kaons, K0_L taken equal to K0_S")
    slope = 100 * f.slopes(table("flavours_gl")["pythia_21"].sum(0), np.r_[f.TERMS["ten"], f.KAON])[:10][[0, 1]].sum() / 100
    far = H["herwig"][0][2] - H["pythia"][0][2]
    bias = max(abs(off[p + "3"][0][2]) for p in PROGRAMS)
    events = stat * T["herwig"][0][1]
    print(f"  slope {slope:.2f}; 1 to 20 GeV: programs {slope * gap[2]:+.2f}% apart; above 20 GeV: {slope * far:+.2f}% apart")
    print(f"  error of the first part when measured: rehearsal {abs(slope) * bias:.2f}%, tracking {abs(slope) * track[2]:.2f}%, events {abs(slope) * events:.2f}%, together {abs(slope) * np.sqrt(bias ** 2 + track[2] ** 2 + events ** 2):.2f}%")


if __name__ == "__main__":
    main()
