"""Which setting makes the extra kaons, and what do other settings of the same program change? (cases/14_strange_setting)

python -m jetscope.settings        prints the tables

tables/settings.npz, sums per block. Names: T Herwig with the CMS settings of 2016, S the same with one line changed (strange weight 0.292 instead of 0.737),
V hadronisation of Herwig 7.1, N the CMS settings of 2024, P Pythia 8 CP5
    lep_*      three-jet events at the Z. Rows: jets 2 and 3 of all events, gluon jets, jets 2 and 3 of events without b and c hadrons. Columns: jets, charged particles, pions, kaons, protons
    pure_*G/U  pure gluon and quark scattering per momentum step: number of jets and ten content terms
    b_*, light_*   plain jet production per momentum step: number of jets, 55 content terms, share of far kaons
"""
import functools
import json
import os

import numpy as np

from . import flavours as f
from . import gluons as g
from .stored import TABLES, table

DELPHI_UDS = {"all": (6.654, .034, .067), "K": (.637, .013, .012), "p": (.343, .011, .004)}      # hep-ex/0106063, Table 3, events without b and c quarks
MEAN = lambda s, w: w @ (s[:, 1:] / np.maximum(s[:, :1], 1e-9))


@functools.lru_cache(None)
def lep(setting):
    """Simulation over measurement per charged particle, {(jets, particle): (ratio, error)}, jets g = gluon, uds"""
    def value(s):
        glu, uds = s[1, 1:] / s[1, 0], 2 * s[2, 1:] / s[2, 0] - s[1, 1:] / s[1, 0]
        return np.array([glu[2] / glu[0], glu[3] / glu[0], uds[2] / uds[0], uds[3] / uds[0]])
    v, e = g.jackknife(value, table("settings")["lep_" + setting])
    out = {}
    for k, (jet, x) in enumerate((("g", "K"), ("g", "p"), ("uds", "K"), ("uds", "p"))):
        d = g.DELPHI["g"] if jet == "g" else DELPHI_UDS
        (a, *ea), (b, *eb) = d[x], d["all"]
        m, em = a / b, a / b * np.hypot(np.hypot(*ea) / a, np.hypot(*eb) / b)
        out[jet, x] = v[k] / m, np.sqrt((e[k] / m) ** 2 + (v[k] / m * em / m) ** 2 + g.SELECTION ** 2)
    return out


@functools.lru_cache(None)
def pure(a, b, process):
    """Setting a minus setting b in pure gluon (G) or quark (U) jets or G minus U: kaons, nucleons, everything else, sum. Percent of the response, through the content only."""
    t, w = table("settings"), g.weights()
    slope = {p: 100 * f.slopes(table("flavours_gl")["pythia_" + k].sum(0), f.TERMS["ten"]) for p, k in (("G", "21"), ("U", "1"))}

    def one(x, y, p):
        d = slope[p] * (MEAN(x, w) - MEAN(y, w))
        return np.r_[[d[i].sum() for i in g.GROUPS.values()], d.sum()]
    if process == "G-U":
        return g.jackknife(lambda x, y, u, v: one(x, y, "G") - one(u, v, "U"), *(t[f"pure_{s}{p}"] for p in "GU" for s in (a, b)))
    return g.jackknife(lambda x, y: one(x, y, process), t[f"pure_{a}{process}"], t[f"pure_{b}{process}"])


NEUTRAL_KAONS = [0, 1]      # of the ten content terms: K0L, K0S


@functools.lru_cache(None)
def kaons_gluon_over_quark(source, momentum="100-200", only=None):
    """Momentum share of neutral kaons in gluon jets over the same in quark jets, value and error. source: a setting (T, S, N, P: jets made from scratch, pure gluon or quark scattering)
    or a public CMS sample such as 'herwig tl' (tl: top pairs with true labels, gl: multijet events with repaired labels). only=1: K0S alone, the ones a tracker can see."""
    use, cells = NEUTRAL_KAONS if only is None else [only], list(f.MOMENTUM[momentum])
    if len(source) == 1:
        t, w = table("settings"), g.weights(cells)
        return tuple(map(float, g.jackknife(lambda a, b: MEAN(a, w)[use].sum() / MEAN(b, w)[use].sum(), t[f"pure_{source}G"], t[f"pure_{source}U"])))
    program, sample = source.split()
    t, columns = table("flavours_" + sample), [f.C + i for i in use]

    def value(a, b):
        w = np.diag(a)[cells] / np.diag(a)[cells].sum()
        share = lambda x: (w @ (x[cells][:, columns] / np.diag(x)[cells][:, None])).sum()
        return share(a) / share(b)
    return tuple(map(float, g.jackknife(value, t[program + "_21"], t[program + "_1"])))


@functools.lru_cache(None)
def b_and_light(a, b="T"):
    """Setting a minus setting b: b jets, light jets, b minus light in percent, and the ratio of the far-kaon shares in b jets"""
    t = table("settings")
    n = np.diag(table("flavours_mj")["herwig_5"].sum(0))[:8]
    w = np.r_[n / n.sum(), np.zeros(f.C - 8)]
    slope = [100 * f.slopes(table("flavours_mj")[f"pythia_{k}"].sum(0), f.TERMS["55"]) for k in (5, 0)]

    def value(x, y, u, v):
        d = [(MEAN(p, w) - MEAN(q, w))[:55] @ s for (p, q), s in zip(((x, y), (u, v)), slope)]
        return np.array([d[0], d[1], d[0] - d[1], MEAN(x, w)[55] / MEAN(y, w)[55]])
    return g.jackknife(value, t["b_" + a], t["b_" + b], t["light_" + a], t["light_" + b])


def main():
    names = {"T": "CMS 2016", "S": "one line changed", "V": "Herwig 7.1", "N": "CMS 2024", "P": "Pythia 8 CP5"}
    print("LEP three-jet events, simulation over DELPHI, per charged particle")
    for s, n in names.items():
        print(f"   {n:18s}" + ", ".join(f"{'gluon' if j == 'g' else 'u, d, s'} jets {x} {v:.2f} +- {e:.2f}" for (j, x), (v, e) in lep(s).items()))
    print("Response through the content, percent: kaons, protons and neutrons, everything else, sum")
    for a, b in (("T", "P"), ("S", "P"), ("N", "P"), ("S", "T"), ("N", "T")):
        for p, q in (("G", "gluon jets"), ("U", "quark jets"), ("G-U", "gluon minus quark")):
            v, e = pure(a, b, p)
            print(f"   {names[a]} minus {names[b]}, {q}: " + ", ".join(f"{x:+.2f} +- {y:.2f}" for x, y in zip(v, e)))
    print("Neutral kaons: momentum share in gluon jets over the share in quark jets, 100 to 200 GeV. In brackets K0S alone")
    for s, n in (*((s, n) for s, n in names.items() if s != "V"), ("herwig tl", "public CMS samples, top pairs, Herwig"), ("pythia tl", "the same, Pythia"), ("herwig gl", "public CMS samples, multijet, Herwig"), ("pythia gl", "the same, Pythia")):
        (v, e), (x, y) = kaons_gluon_over_quark(s), kaons_gluon_over_quark(s, only=1)
        print(f"   {n:40s}{v:.2f} +- {e:.2f}   ({x:.2f} +- {y:.2f})")
    for a in "SN":
        v, e = b_and_light(a)
        print(f"   {names[a]} minus CMS 2016: b jets {v[0]:+.2f} +- {e[0]:.2f}, light jets {v[1]:+.2f} +- {e[1]:.2f}, b minus light {v[2]:+.2f} +- {e[2]:.2f}, kaons simulated twice x {v[3]:.2f} +- {e[3]:.2f}")


if __name__ == "__main__":
    main()
