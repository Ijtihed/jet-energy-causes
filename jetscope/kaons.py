"""Can LHC data decide the kaon question? A rehearsal in simulation, with one program as pretend data (cases/21_kaon_rehearsal)

python -m jetscope.kaons        prints it

Jets of 100 to 200 GeV without b hadrons. G: all jets of multijet events, two thirds of them gluons. Q: gluon, u or d, s and c jets of top pairs with true labels, mixed as opposite a Z boson.
Kaons: K0_S that a tracker can find, "soft" 1 to 20 GeV, "hard" 20 to 60 GeV. The efficiency always comes from the other program.

tables/kaon_rehearsal.npz
    opposite_z                       jets opposite a Z boson in the public Pythia sample: gluon, u or d, s, c
    {soft|hard}_{mj|tt}_{program}    [block, all jets or one kind (gluon, u or d, s, c), jets | true share | true share of harder kaons | share of all K0_S | found share per cell]
    ..._count_...                    [block, found kaons per cell | true kaons per cell]; cells are steps of kaon momentum times three steps of the number of charged particles in the jet
    ..._wrong_...                    the first table, summed over blocks, for five wrong efficiencies (WRONG)
    ..._spread_...                   per kind: jets, sum and sum of squares of the corrected share of one jet
    pure_{setting}{G|U}              jets made from scratch: jets, share of neutral kaons (halved) of 1 to 20 GeV, above, all
"""
import functools

import numpy as np

from .gluons import jackknife
from .stored import table

PROGRAMS = ("herwig", "pythia")
WRONG = ("20% lower everywhere", "falls with the flight distance, 30% lower at the largest", "momentum to the power +0.1", "momentum to the power -0.1", "1% lower per charged particle above 25")
OVERALL = 0.10          # assumed error of the efficiency for all kaons together: data against simulation mostly within 10%, arXiv:2201.05578
JETS = 68900            # jets of 100 to 200 GeV opposite a Z boson in both public muon records of 2016, extrapolated from the count of cases/5_collision_data
GLUONS_IN_G = 0.67      # share of gluon jets among all multijet jets, from the labels
SETTINGS = {"T": "Herwig, CMS 2016", "S": "Herwig, one line corrected", "N": "Herwig, CMS 2024", "P": "Pythia 8"}


def mixture():
    n = table("kaon_rehearsal")["opposite_z"]
    return n / n.sum()


def efficiency(count):
    n = len(count) // 2
    return np.where(count[:n] > 0, count[:n], np.inf) / np.maximum(count[n:], 1)


def shares(g, q, x, y):
    """x, y: one number per kind of jet in G and Q. Percent in G, in Q, and the ratio"""
    a, b = x[0] / g[0, 0], mixture() @ (y[1:] / q[1:, 0])
    return np.array([100 * a, 100 * b, a / b])


def true(g, q, column=1):
    return shares(g, q, g[:, column], q[:, column])


def found(g, q, count):
    w = 1 / efficiency(count)
    return shares(g, q, g[:, 4:] @ w, q[:, 4:] @ w)


@functools.lru_cache(None)
def rehearsal(kaons="soft"):
    """name -> (value, error): shares in percent of the jet momentum, everything else as a fraction"""
    t, out = table("kaon_rehearsal"), {}
    get = lambda kind, sample, p: t[f"{kaons}_{kind}{sample}_{p}"]
    names = ("G", "Q", "ratio")
    shift = np.zeros((5, 3))
    for p, other in (PROGRAMS, PROGRAMS[::-1]):
        g, q, count = get("", "mj", p), get("", "tt", p), get("count_", "mj", other)
        a, b = jackknife(true, g, q), jackknife(lambda g, q, c: found(g, q, c) / true(g, q) - 1, g, q, count)
        out.update({f"{p}_{n}": (a[0][i], a[1][i]) for i, n in enumerate(names)})
        out.update({f"back_{p}_{n}": (b[0][i], b[1][i]) for i, n in enumerate(names)})
        own, g, q = get("count_", "mj", p).sum(0), g.sum(0), q.sum(0)
        for i in range(5):
            shift[i] = np.maximum(shift[i], abs(found(np.r_["1", g[:, :4], get("wrong_", "mj", p)[i][:, 4:]], np.r_["1", q[:, :4], get("wrong_", "tt", p)[i][:, 4:]], own) / found(g, q, own) - 1))
        n, s, s2 = t[f"{kaons}_spread_{p}"].T
        mean = mixture() @ (s / n)
        out[f"spread_{p}"] = np.sqrt(mixture() @ (s2 / n) - mean ** 2) / mean, 0.0
        out[f"found_{p}"] = own[:len(own) // 2].sum(), 0.0
        own = get("count_", "tt", p).sum(0)
        out[f"found_quark_{p}"] = own[:len(own) // 2].sum(), 0.0
    track = np.sqrt(shift[1] ** 2 + np.maximum(shift[2], shift[3]) ** 2 + shift[4] ** 2)
    spread = max(out[f"spread_{p}"][0] for p in PROGRAMS)
    events = spread / np.sqrt(JETS)
    for i, n in enumerate(names):
        back = [out[f"back_{p}_{n}"] for p in PROGRAMS]
        if kaons == "soft" and i < 2:
            parts = max(abs(v) for v, _ in back), np.hypot(track[i], OVERALL), events if i else out["back_pythia_G"][1]
            far = out[f"herwig_{n}"][0] / out[f"pythia_{n}"][0] - 1
        elif kaons == "hard" and i == 2:
            parts = max(max(abs(v), e) for v, e in back), track[i], events
            far = min(expected(k) / expected("P") - 1 for k in "SN")
            out["jets_needed"] = spread ** 2 / ((far / 3) ** 2 - track[i] ** 2), 0.0      # only if the method has no error of its own; the rehearsal could not show that
        else:
            continue
        total = np.sqrt(np.square(parts).sum())
        out.update({f"apart_{n}": (far, 0.0), f"rehearsal_{n}": (parts[0], 0.0), f"tracking_{n}": (parts[1], 0.0), f"events_{n}": (parts[2], 0.0), f"total_{n}": (total, 0.0), f"errors_{n}": (far / total, 0.0)})
    return out


def pure(setting, jets, kaons="soft"):
    """Share of K0_S in gluon (G) or quark jets (U) made from scratch, percent; jets = 'ratio': G over U"""
    t, i = table("kaon_rehearsal"), {"soft": 1, "hard": 2, "all": 3}[kaons]
    if jets == "ratio":
        v, e = jackknife(lambda a, b: np.array([a[i] / a[0] / (b[i] / b[0])]), t[f"pure_{setting}G"], t[f"pure_{setting}U"])
    else:
        v, e = jackknife(lambda a: np.array([a[i] / a[0]]), t[f"pure_{setting}{jets}"])
    return float(v[0]), float(e[0])


def from_pure(setting):
    """G over Q for kaons above 20 GeV, from jets made from scratch and the share of gluon jets in both mixtures. Quarks are not told apart. The rule of design 4 used this"""
    g, q, z = pure(setting, "G", "hard")[0], pure(setting, "U", "hard")[0], mixture()[0]
    return (GLUONS_IN_G * g + (1 - GLUONS_IN_G) * q) / (z * g + (1 - z) * q)


@functools.lru_cache(None)
def expected(setting):
    """G over Q for kaons of 20 to 60 GeV. Pythia and the Herwig of 2016: true shares in the public samples, gluon, u or d, s and c jets apart. Other settings: the Herwig of 2016 times what the setting changes in jets made from scratch"""
    t, p = table("kaon_rehearsal"), "pythia" if setting == "P" else "herwig"
    ratio = true(t[f"hard_mj_{p}"].sum(0), t[f"hard_tt_{p}"].sum(0))[2]
    return ratio if setting in "PT" else ratio * from_pure(setting) / from_pure("T")


def modern(setting):
    """A Herwig setting that agrees with LEP over Pythia, minus 1: amount of kaons of 1 to 20 GeV in multijet jets, from jets made from scratch"""
    amount = lambda s: GLUONS_IN_G * pure(s, "G")[0] + (1 - GLUONS_IN_G) * pure(s, "U")[0]
    return amount(setting) / amount("P") - 1


def main():
    for kaons, text in (("soft", "1 to 20 GeV"), ("hard", "20 to 60 GeV")):
        r = rehearsal(kaons)
        print(f"\nK0_S of {text}, percent of the momentum of jets of 100 to 200 GeV")
        for p in PROGRAMS:
            print(f"  {p:7s} " + "   ".join(f"{n} {r[f'{p}_{n}'][0]:.3f} +- {r[f'{p}_{n}'][1]:.3f}" for n in ("G", "Q", "ratio")), "  as data, found over true - 1: " + "   ".join(f"{100 * r[f'back_{p}_{n}'][0]:+.1f} +- {100 * r[f'back_{p}_{n}'][1]:.1f}%" for n in ("G", "Q", "ratio")))
        for n in ("G", "Q", "ratio"):
            if f"total_{n}" in r:
                print(f"  {n}: programs {100 * r[f'apart_{n}'][0]:.0f}% apart; rehearsal {100 * r[f'rehearsal_{n}'][0]:.1f}%, tracking {100 * r[f'tracking_{n}'][0]:.1f}%, events {100 * r[f'events_{n}'][0]:.1f}%, together {100 * r[f'total_{n}'][0]:.1f}%: {r[f'errors_{n}'][0]:.1f} errors")
        if kaons == "soft":
            print("  Herwig settings that agree with LEP, over Pythia: " + ", ".join(f"{SETTINGS[s]} {100 * modern(s):+.0f}%, {modern(s) / r['total_G'][0]:.1f} errors" for s in "SN"))
        else:
            print("  expected ratio: " + ", ".join(f"{SETTINGS[s]} {expected(s):.2f}" for s in SETTINGS))
            print(f"  The method is not tested: the simulated quark-rich jets hold only {r['found_quark_herwig'][0]:.0f} (Herwig) and {r['found_quark_pythia'][0]:.0f} (Pythia) found hard kaons. If it had no error of its own, 3 errors would need {r['jets_needed'][0]:,.0f} quark-rich jets, there are about {JETS:,}")
    print("\njets made from scratch: share in gluon jets, in quark jets, ratio")
    for s, name in SETTINGS.items():
        print(f"  {name:27s}" + " | ".join(f"{k} " + ", ".join("{:.2f} +- {:.2f}".format(*pure(s, j, k)) for j in ("G", "U", "ratio")) for k in ("soft", "hard")))


if __name__ == "__main__":
    main()
