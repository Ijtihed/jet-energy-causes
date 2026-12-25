"""H2, second design: python h2_second.py collect SAMPLE   |   python h2_second.py result       rules in PREREG.md

collect writes one table per sample: jets (block, class, labelled, momentum, true shares), candidates near a jet, true K0_S near a jet."""
import os
import sys

import numpy as np

sys.path.insert(0, "demo"), sys.path.insert(0, "experiments/H2_kaon_design")
from h2_result import CHARGED, FLAVOURS, MASS, OUT, PT, SAMPLES, WIDTH, dphi, jackknife, pieces, pure
from jetscope import flavours as f
from jetscope.stored import table
from jetscope.table import BLOCKS

STEPS = np.array([1, 1.5, 2, 3, 4, 6, 9, 13, 20.])
NAMES = ("none", "20% lower everywhere", "30% lower at 20 cm", "momentum tilt +0.1", "momentum tilt -0.1", "1% lower per charged particle above 25")


def pairs(j, v, use):
    """(jet, object) pairs of the same event within 0.4"""
    order = np.argsort(j["event"], kind="stable")
    a, b = (np.searchsorted(j["event"][order], v["event"], s) for s in ("left", "right"))
    c = np.repeat(np.arange(len(v["event"])), b - a)
    q = order[np.concatenate([np.arange(x, y) for x, y in zip(a, b) if y > x])] if len(c) else np.zeros(0, int)
    near = (np.hypot(j["gen_eta"][q] - v["eta"][c], dphi(j["gen_phi"][q], v["phi"][c])) < .4) & use[q]
    return q[near], c[near]


def one(path, top, record):
    name = os.path.basename(path)
    with np.load(path) as z:
        j = {k[4:]: z[k] for k in z.files if k.startswith("jet.")}
        p = {k[9:]: z[k] for k in ("particle.jet", "particle.id", "particle.final", "particle.share")}
    with np.load(f"scope/{record}/v0_{name}") as z:
        v = {k[2:]: z[k] for k in z.files if k.startswith("K.")}
        i = v["event"] - int(z["first"])
        v["r"] = np.hypot(v["x"] - z["vertex.x"][i], v["y"] - z["vertex.y"][i])
        true = {k[6:]: z[k] for k in z.files if k.startswith("truth.")}
    n, y = len(j["event"]), j["reco_pt"] / j["gen_pt"]
    lepton = p["final"] & np.isin(p["id"], (11, 13))
    good = (j["match_distance"] < .2) & (y > .3) & (y < 2) & (j["gen_pt"] > PT[0]) & (j["gen_pt"] < PT[1]) & (np.bincount(p["jet"][lepton], p["share"][lepton], n) < .5) & (j["hadron_flavour"] != 5)
    kind, light = np.zeros(n, int), j["hadron_flavour"] == 0      # 0 no label, 1 gluon, 2 u/d/s, 3 c, -1 event without label
    if top:
        with np.load(f"scope_e2/{record}/{name}") as e:
            kind[light & (e["w_dr"] < .25) & np.isin(e["w_id"], (1, 2, 3))] = 2
            kind[light & (e["w_dr"] > .4) & (e["x_dr"] < .25) & (e["x_id"] == 21)] = 1
    else:
        label = np.load(f"scope_labels/{record}/{name[:-4]}.npy")
        kind[light & (label == 21)], kind[light & np.isin(label, (1, 2, 3))], kind[label == -1] = 1, 2, -1
    kind[(j["hadron_flavour"] == 4) & (kind >= 0)] = 3
    share = lambda ids: np.bincount(p["jet"][m := p["final"] & np.isin(p["id"], ids)], p["share"][m], n)
    charged = np.bincount(p["jet"][p["final"] & np.isin(p["id"], CHARGED)], minlength=n)
    v = {k: x[(v["r"] > .5) & (v["r"] < 20) & (v["pt"] > 1) & (v["pt"] < 20)] for k, x in v.items()}
    true = {k: x[(np.abs(true["id"]) == 310) & (true["pt"] > 1) & (true["pt"] < 20)] for k, x in true.items()}
    q, c = pairs(j, v, good)
    off = np.abs(v["mass"][c] - MASS)
    w = np.where(off < WIDTH, 1., np.where((off > 1.5 * WIDTH) & (off < 2.5 * WIDTH), -1., 0.))
    h, d = pairs(j, true, good)
    row = np.cumsum(good) - 1
    return (np.column_stack([(j["event"] + 7919 * int(name[:4])) % BLOCKS, kind, j["gen_pt"], share((310,)), share((130, 310)), charged])[good],
            np.column_stack([row[q], v["pt"][c], w, v["r"][c]])[w != 0], np.column_stack([row[h], true["pt"][d]]))


def collect(sample):
    record, jets, seen, true, first = SAMPLES[sample], [], [], [], 0
    for path in pieces(f"scope/{record}"):
        if os.path.exists(f"scope/{record}/v0_{os.path.basename(path)}"):
            a, b, c = one(path, sample.startswith("tt"), record)
            b[:, 0] += first
            c[:, 0] += first
            first += len(a)
            jets.append(a), seen.append(b), true.append(c)
    np.savez(f"{OUT}/second_{sample}.npz", jets=np.concatenate(jets), seen=np.concatenate(seen), true=np.concatenate(true))
    print(sample, first, "jets", flush=True)


class Sample:
    def __init__(self, name):
        with np.load(f"{OUT}/second_{name}.npz") as z:
            jets, seen, true = z["jets"], z["seen"], z["true"]
        self.block, self.kind, self.pt, self.full, self.neutral, self.charged = jets[:, 0].astype(int), jets[:, 1].astype(int), *jets[:, 2:].T
        self.j, (self.k, self.w, self.r) = seen[:, 0].astype(int), seen[:, 1:].T
        self.tj, self.tk = true[:, 0].astype(int), true[:, 1]
        self.step, self.tstep = np.digitize(self.k, STEPS[1:-1]), np.digitize(self.tk, STEPS[1:-1])
        self.truth = np.bincount(self.tj, self.tk, len(self.pt)) / self.pt

    def counts(self, kinds=None):
        """found and true K0_S per block and kaon momentum step"""
        a, b, n = np.zeros((BLOCKS, len(STEPS) - 1)), np.zeros((BLOCKS, len(STEPS) - 1)), len(self.pt)
        m, t = (np.ones(len(x), bool) if kinds is None else np.isin(self.kind[x], kinds) for x in (self.j, self.tj))
        np.add.at(a, (self.block[self.j[m]], self.step[m]), self.w[m])
        np.add.at(b, (self.block[self.tj[t]], self.tstep[t]), 1)
        return np.concatenate([a, b], 1)

    def stress(self, i):
        tilt = lambda s: (self.k / 4) ** s
        return (1, .8, 1 - .3 * self.r / 20, tilt(.1), tilt(-.1), np.clip(1 - .01 * np.maximum(self.charged[self.j] - 25, 0), .5, 1))[i]

    def sums(self, change=0):
        """[block, class (all, gluon, uds, c), quantity]: jets, true share 1 to 20 GeV, true share, share of all neutral kaons, found momentum share per kaon step (8)"""
        found = np.zeros((len(self.pt), len(STEPS) - 1))
        np.add.at(found, (self.j, self.step), self.w * self.stress(change) * self.k / self.pt[self.j])
        x = np.column_stack([np.ones(len(self.pt)), self.truth, self.full, self.neutral, found])
        out = np.zeros((BLOCKS, 4, x.shape[1]))
        np.add.at(out[:, 0], self.block, x)
        for c in (1, 2, 3):
            m = self.kind == c
            np.add.at(out[:, c], self.block[m], x[m])
        return out

    def per_jet(self, eff):
        return np.bincount(self.j, self.w * self.k / eff[self.step], len(self.pt)) / self.pt


N = len(STEPS) - 1
eff = lambda c: c[:N] / c[N:]
mix = lambda a: FLAVOURS @ a[1:]


def true_ratio(g, q, column=1):
    return (g[0, column] / g[0, 0]) / mix(q[:, column] / q[:, 0])


def found_ratio(g, q, c):
    x, y = ((s[:, 4:] / s[:, :1]) @ (1 / eff(c)) for s in (g, q))
    return x[0] / mix(y)


def result():
    d = {k: Sample(k) for k in SAMPLES}
    programs = ("herwig", "pythia")
    s = {k: v.sums() for k, v in d.items()}
    count = {p: d[f"mj_{p}"].counts() for p in programs}
    top = {p: d[f"tt_{p}"].counts() for p in programs}
    show = lambda name, x: print(f"  {name:66s} {x[0]:.3f} +- {x[1]:.3f}")
    print("a. efficiency at the same kaon momentum, steps", STEPS.tolist())
    for p in programs:
        print(f"  {p}: all jets", eff(count[p].sum(0)).round(3).tolist())
        g, q = d[f"mj_{p}"].counts((1,)), d[f"mj_{p}"].counts((2,))
        whole = g.sum(0)[N:] + q.sum(0)[N:]
        flat = lambda a, b: np.array([(whole @ eff(a)) / (whole @ eff(b))])
        x = jackknife(flat, g, q)
        show(f"{p}: gluon over u/d/s jets, average at the same spectrum", (x[0][0], x[1][0]))
        x = jackknife(lambda a, b: np.array([(whole @ eff(a)) / (whole @ eff(b))]), top[p], count[p])
        show(f"{p}: top pairs over multijet, average at the same spectrum", (x[0][0], x[1][0]))
    x = jackknife(lambda a, b: np.array([(a[N:] @ eff(a)) / (a[N:] @ eff(b))]), count["herwig"], count["pythia"])
    show("Herwig over Pythia, average at the same spectrum", (x[0][0], x[1][0]))
    print("b. true ratio G over Q")
    R = {}
    for p in programs:
        g, q = s[f"mj_{p}"], s[f"tt_{p}"]
        R[p] = jackknife(true_ratio, g, q)
        show(f"{p}: kaons of 1 to 20 GeV", R[p])
        show(f"{p}: all K0_S", jackknife(lambda a, b: true_ratio(a, b, 2), g, q))
        show(f"{p}: step from 1 to 20 GeV to all K0_S", jackknife(lambda a, b: true_ratio(a, b, 2) / true_ratio(a, b), g, q))
        print(f"  {p}: part of the K0_S momentum between 1 and 20 GeV: G {s[f'mj_{p}'].sum(0)[0, 1] / s[f'mj_{p}'].sum(0)[0, 2]:.2f}, u/d/s {s[f'tt_{p}'].sum(0)[2, 1] / s[f'tt_{p}'].sum(0)[2, 2]:.2f}")
    gap = R["herwig"][0] - R["pythia"][0]
    print(f"  distance between the programs {gap:.3f}, a third {gap / 3:.3f}")
    print("c. rehearsal: found ratio with the efficiency of the other program, minus truth")
    close = {}
    for way, name in (("tt", "quark-rich jets from top pairs"), ("mj", "quark-rich jets from multijet events")):
        for p, o in (programs, programs[::-1]):
            if way == "tt":
                x = jackknife(lambda g, q, c: found_ratio(g, q, c) - true_ratio(g, q), s[f"mj_{p}"], s[f"tt_{p}"], count[o])
            else:
                x = jackknife(lambda g, c: found_ratio(g, g, c) - true_ratio(g, g), s[f"mj_{p}"], count[o])
            close[way, p] = x
            show(f"{name}, {p} as data", x)
    best = min(("tt", "mj"), key=lambda w: max(close[w, p][1] for p in programs))
    closes = all(abs(x[0]) < 2 * x[1] for x in close.values())
    precision = np.sqrt(1 / sum(1 / close[best, p][1] ** 2 for p in programs))
    print(f"  closes within 2 errors everywhere: {closes}; the better one: {best}, both directions together +- {precision:.3f}")
    print("d. wrong efficiency that the correction does not know: relative shift of the found ratio")
    shift = {}
    for i, name in enumerate(NAMES[1:], 1):
        x = []
        for p in programs:
            g, q, c = d[f"mj_{p}"].sums(i).sum(0), d[f"tt_{p}"].sums(i).sum(0), count[p].sum(0)
            x.append(found_ratio(g, q, c) / found_ratio(s[f"mj_{p}"].sum(0), s[f"tt_{p}"].sum(0), c) - 1)
        shift[i] = max(map(abs, x))
        print(f"  {name:42s} herwig {100 * x[0]:+.2f}%  pythia {100 * x[1]:+.2f}%")
    track = np.sqrt(shift[2] ** 2 + max(shift[3], shift[4]) ** 2 + shift[5] ** 2) * R["herwig"][0]
    stat = []
    for p in programs:
        t, e = d[f"tt_{p}"], eff(count[p].sum(0))
        y = t.per_jet(e)
        m = [np.array([(y[t.kind == c] ** k).mean() for c in (1, 2, 3)]) @ FLAVOURS for k in (1, 2)]
        stat.append(np.sqrt(m[1] - m[0] ** 2) / m[0] / np.sqrt(68900) * R[p][0])
    stat, bias = max(stat), precision
    total = np.sqrt(track ** 2 + stat ** 2 + bias ** 2)
    print(f"  tracking {track:.3f}, events {stat:.3f}, rehearsal {bias:.3f}, together {total:.3f} ({100 * total / R['pythia'][0]:.1f}%); distance over error {gap / total:.1f}")
    print("e. pure jets and the gluon row")
    pythia = {k: table("flavours_gl")[f"pythia_{k}"].sum(0) for k in (21, 1)}
    cells = list(f.MOMENTUM["100-200"])
    n = np.diag(pythia[21])[cells]
    slope = f.slopes(pythia[21], np.r_[f.TERMS["ten"], f.KAON])[:10][[0, 1]]
    quark = (n / n.sum()) @ (pythia[1][np.ix_(cells, [f.C, f.C + 1])] / np.diag(pythia[1])[cells][:, None])
    unit, fq, last = 100 * (1 - FLAVOURS[0]) * float(slope @ quark), FLAVOURS[0], []
    rho = {}
    for p in programs:
        k = d[f"mj_{p}"].kind
        fg = (k == 1).sum() / (k >= 0).sum()
        rho[p] = pure(R[p][0], fg, fq)
        e = {"events": abs(pure(R[p][0] + stat, fg, fq) - rho[p]), "tracking": abs(pure(R[p][0] + track, fg, fq) - rho[p]), "rehearsal": abs(pure(R[p][0] + bias, fg, fq) - rho[p]),
             "gluon fraction of G": abs(pure(R[p][0], fg - .05, fq) - rho[p]), "gluon fraction of Q": abs(pure(R[p][0], fg, fq + .05) - rho[p])}
        whole = np.sqrt(sum(v * v for v in e.values()))
        last.append(abs(unit) * whole)
        print(f"  {p}: gluon fraction of G {fg:.3f}, of Q {fq:.3f}; pure ratio {rho[p]:.3f} +- {whole:.3f} (" + ", ".join(f"{a} {v:.3f}" for a, v in e.items()) + f"); on the gluon row {last[-1]:.2f}%")
    print(f"  one unit of the pure ratio moves the gluon row by {unit:+.2f}%; the two programs are {abs(unit) * (rho['herwig'] - rho['pythia']):.2f}% apart by this observable")
    print("RULE 1:", "DECIDES" if total < gap / 3 and closes else "DOES NOT DECIDE", "| RULE 2:", "SHRINKS" if max(last) < .25 and closes else "DOES NOT SHRINK", f"({max(last):.2f}% against 0.25%)")


if __name__ == "__main__":
    collect(sys.argv[2]) if sys.argv[1] == "collect" else result()
