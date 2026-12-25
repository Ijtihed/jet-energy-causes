"""H2, fourth design: hard kaons, gluon-rich over quark-rich jets. python h2_fourth.py     rules in PREREG.md, tables from h2_explore.py collect"""
import json
import sys

import numpy as np

sys.path.insert(0, "demo"), sys.path.insert(0, "experiments/H2_kaon_design")
from h2_result import OUT, jackknife
from jetscope import flavours as f
from jetscope.stored import table

STEPS, FULL, BLOCKS = np.array([20, 28, 60.]), (15, 25), 40
N = (len(STEPS) - 1) * 3
PROGRAMS = ("herwig", "pythia")
NAMES = ("none", "20% lower everywhere", "30% lower at 40 cm", "momentum tilt +0.1", "momentum tilt -0.1", "1% lower per charged particle above 25")
c = np.array(json.load(open(f"{OUT}/strange_share.json"))["counts"])[1:3].sum(0)
SHARE = c[[0, 1, 5, 2]] / c[[0, 1, 5, 2]].sum()      # gluon, u or d, s, c
KINDS = (1, 2, 4, 3)


class Sample:
    def __init__(self, name):
        with np.load(f"{OUT}/wide_{name}.npz") as z, np.load(f"{OUT}/charged_{name}.npz") as y:
            j, s, t, charged = z["jets"], z["seen"], z["true"], y["charged"]
        good = (j[:, 2] > 100) & (j[:, 2] < 200)
        s, t, new = s[good[s[:, 0].astype(int)] & (s[:, 1] > 20) & (s[:, 1] < 60)], t[good[t[:, 0].astype(int)]], np.cumsum(good) - 1
        self.block, self.kind, self.pt, self.full, self.both = j[good, 0].astype(int), j[good, 1].astype(int), j[good, 2].astype(float), j[good, 3], j[good, 4]
        self.charged = charged[good]
        third = np.digitize(self.charged, FULL)
        self.j, self.k, self.w, self.r = new[s[:, 0].astype(int)], s[:, 1], s[:, 2], s[:, 3]
        self.tj, self.tk = new[t[:, 0].astype(int)], t[:, 1]
        self.cell = np.digitize(self.k, STEPS[1:-1]) + 2 * third[self.j]
        self.inside = (self.tk > 20) & (self.tk < 60)
        self.tcell = np.digitize(self.tk, STEPS[1:-1]) + 2 * third[self.tj]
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
        return (1, .8, 1 - .3 * self.r / 40, tilt(.1), tilt(-.1), np.clip(1 - .01 * np.maximum(self.charged[self.j] - 25, 0), .5, 1))[i]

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
    return np.array([a / b, 100 * a, 100 * b])


def found(g, q, c):
    a, b = g[0, 4:] @ (1 / eff(c)) / g[0, 0], mix(q, q[:, 4:] @ (1 / eff(c)))
    return np.array([a / b, 100 * a, 100 * b])


PURE = {"T": (1.895, 2.962), "S": (1.684, 2.336), "N": (1.606, 2.354), "P": (1.441, 3.258)}      # output of h2_settings.py, above 20 GeV: gluon, quark jets
FG, FQ = .67, SHARE[0]


def main():
    d = {f"{s}_{p}": Sample(f"{s}_{p}") for s in ("mj", "tt") for p in PROGRAMS}
    s, count = {k: v.sums() for k, v in d.items()}, {p: d[f"mj_{p}"].counts() for p in PROGRAMS}
    line = lambda name, x: print(f"  {name:44s}" + "  ".join(f"{a:+.3f} +- {b:.3f}" for a, b in zip(*x)))
    expect = {k: (FG * g + (1 - FG) * q) / (FQ * g + (1 - FQ) * q) for k, (g, q) in PURE.items()}
    print("K0_S of 20 to 60 GeV. Expected ratio G over Q from pure jets:", {k: round(float(v), 3) for k, v in expect.items()})
    print("columns K(G) / K(Q), K(G), K(Q) (percent of the jet momentum)")
    for p, o in (PROGRAMS, PROGRAMS[::-1]):
        g, q, e = s[f"mj_{p}"], s[f"tt_{p}"], count[p].sum(0)
        line(f"{p}: true", jackknife(truth, g, q)), line(f"{p}: found, efficiency of {o}", jackknife(found, g, q, count[o]))
        print(f"  {p}: efficiency {eff(e).round(4).tolist()}, found kaons {int(count[p].sum(0)[:N].sum())} in {len(d[f'mj_{p}'].pt)} multijet jets, {int(d[f'tt_{p}'].counts().sum(0)[:N].sum())} in {len(d[f'tt_{p}'].pt)} jets of top pairs")
    off = {p: jackknife(lambda g, q, c: found(g, q, c)[:1] / truth(g, q)[:1] - 1, s[f"mj_{p}"], s[f"tt_{p}"], count[o]) for p, o in (PROGRAMS, PROGRAMS[::-1])}
    shift = {}
    for p in PROGRAMS:
        line(f"{p} as data: found over true ratio, minus 1", off[p])
    for i, name in enumerate(NAMES[1:], 1):
        x = []
        for p in PROGRAMS:
            e = count[p].sum(0)
            x.append(found(d[f"mj_{p}"].sums(i).sum(0), d[f"tt_{p}"].sums(i).sum(0), e)[0] / found(s[f"mj_{p}"].sum(0), s[f"tt_{p}"].sum(0), e)[0] - 1)
        shift[i] = max(map(abs, x))
        print(f"  {name:42s}", np.round(x, 4).tolist())
    track, one = np.sqrt(shift[2] ** 2 + max(shift[3], shift[4]) ** 2 + shift[5] ** 2), []
    for p in PROGRAMS:
        t, e = d[f"tt_{p}"], eff(count[p].sum(0))
        y = t.per_jet(e)
        m = [np.array([(y[t.kind == k] ** n).mean() for k in KINDS]) @ SHARE for n in (1, 2)]
        one.append(np.sqrt(m[1] - m[0] ** 2) / m[0])
    bias, events = max(max(abs(x[0][0]), x[1][0]) for x in off.values()), max(one) / np.sqrt(68900)
    far = min(abs(expect[k] / expect["P"] - 1) for k in "SN")
    whole = np.sqrt(bias ** 2 + track ** 2 + events ** 2)
    print(f"RULE: rehearsal {100 * bias:.1f}%, tracking {100 * track:.1f}%, events {100 * events:.1f}%, together {100 * whole:.1f}%; distance {100 * far:.0f}%, a third {100 * far / 3:.1f}%:", "DECIDES" if whole < far / 3 else "DOES NOT DECIDE")
    left = (far / 3) ** 2 - track ** 2
    print(f"  spread of one jet {max(one):.0f} times the mean; without the error of the rehearsal {max(one) ** 2 / left if left > 0 else np.inf:,.0f} quark-rich jets are needed for 3 errors")


if __name__ == "__main__":
    main()
