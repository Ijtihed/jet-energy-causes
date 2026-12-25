"""The open question of a CMS thesis (A. Potrebko, Riga 2025, sec. 6.4.5): why does the response of b jets in Herwig 7 rise with the distance the b hadron flies?

python -m jetscope.thesis            repeats the test from tables/thesis.npz, one row per jet
python -m jetscope.thesis figure     also draws figures/fig_thesis.png

rise     median response at 10 to 20 cm over the one at 0 to 0.5 cm, minus 1
removed  the same after the momentum that Herwig hands over twice is taken out, factor 0.925 from other samples
"""
import functools
import os
import sys

import numpy as np

from .stored import HERE, table

EDGES = np.array([0, .5, 1, 2, 2.9, 4, 7, 10, 20])
FACTOR = 0.925
SETS = {"A": (750, 1000), "B": (1000, 1500)}
SAMPLES = ("herwig", "pythia")


def jets(name, which):
    t = table("thesis")
    lo, hi = SETS[which]
    m = (t[name + "_pt"] > lo) & (t[name + "_pt"] < hi)
    return {k: t[f"{name}_{k}"][m] for k in ("event", "response", "distance", "kaons", "others")}


def medians(d, response, keep=None):
    keep = np.ones(len(response), bool) if keep is None else keep
    return np.array([np.median(response[keep & (d["distance"] >= a) & (d["distance"] < b)]) for a, b in zip(EDGES, EDGES[1:])])


def rise(p):
    return p[-1] / p[0] - 1


def twice(d, what):
    """Share of the jet momentum that goes through the detector simulation twice"""
    return d["kaons"] + (d["others"] if what == "all" else 0)


def numbers(h, p, what):
    k = twice(h, what)
    a, b, c = rise(medians(h, h["response"])), rise(medians(h, h["response"] - FACTOR * k)), rise(medians(p, p["response"]))
    clean = rise(medians(h, h["response"], k == 0)) - rise(medians(p, p["response"], p["kaons"] == 0))
    return np.array([a, b, c, (a - b) / (a - c), clean])


NAMES = ("stored", "removed", "pythia", "share", "clean")


@functools.lru_cache(None)
def result(which, what, rounds=200):
    """Values and errors of NAMES. Errors: bootstrap over events."""
    rng, d = np.random.default_rng(1), {n: jets(n, which) for n in SAMPLES}
    index = {}
    for n in SAMPLES:
        _, inverse = np.unique(d[n]["event"], return_inverse=True)
        index[n] = inverse, inverse.max() + 1
    out = []
    for _ in range(rounds):
        s = {}
        for n in SAMPLES:
            inverse, events = index[n]
            i = np.repeat(np.arange(len(inverse)), np.bincount(rng.integers(0, events, events), minlength=events)[inverse])
            s[n] = {k: v[i] for k, v in d[n].items()}
        out.append(numbers(s["herwig"], s["pythia"], what))
    return numbers(d["herwig"], d["pythia"], what), np.std(out, 0)


def verdict(v, e):
    """The rule of cases/15_thesis_question/PREREG.md"""
    stored, removed, pythia, share, clean = v
    near = abs(removed - pythia)
    if stored - pythia < 0.03:
        return "NOT REPRODUCED"
    if share < 0.25 or clean > 0.75 * (stored - pythia):
        return "DOES NOT EXPLAIN IT"
    if 0.75 <= share <= 1.25 and (near < 0.015 or near < 2 * np.hypot(e[1], e[2])) and (abs(clean) < 0.015 or abs(clean) < 2 * e[4]):
        return "EXPLAINS IT"
    return "PART OF IT"


def main():
    for which, (lo, hi) in SETS.items():
        print(f"\nSet {which}: b jets of {lo} to {hi} GeV, {len(jets('herwig', which)['event'])} Herwig 7 and {len(jets('pythia', which)['event'])} Pythia 8")
        for what, text in (("kaons", "kaons simulated twice"), ("all", "kaons and other hadrons simulated twice")):
            v, e = result(which, what)
            print(f"  {text}")
            print(f"    rise with distance, %: Herwig {100 * v[0]:+.2f} +- {100 * e[0]:.2f}, taken out {100 * v[1]:+.2f} +- {100 * e[1]:.2f}, Pythia {100 * v[2]:+.2f} +- {100 * e[2]:.2f}")
            print(f"    share of the extra rise {v[3]:.2f} +- {e[3]:.2f}; jets without such hadrons still rise {100 * v[4]:+.2f} +- {100 * e[4]:.2f} points more. {verdict(v, e)}")
    if sys.argv[1:] == ["figure"]:
        draw()


def draw():
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    ink, muted, orange, blue = "#191919", "#666666", "#f47230", "#257de0"
    plt.rcParams.update({"font.family": ["Liberation Sans", "DejaVu Sans"], "font.size": 9, "axes.labelcolor": muted, "xtick.color": muted, "ytick.color": muted, "axes.edgecolor": "#c8c8c4", "pdf.fonttype": 42})
    fig, axes = plt.subplots(1, 2, figsize=(7.4, 3.1), sharey=True)
    at, rng = np.arange(8), np.random.default_rng(2)
    for ax, (which, (lo, hi)) in zip(axes, SETS.items()):
        h, p = (jets(n, which) for n in SAMPLES)
        for d, r, fmt, color, face, shift, label in ((h, h["response"], "s", orange, orange, -.12, "Herwig 7, as simulated"), (h, h["response"] - FACTOR * twice(h, "all"), "s", ink, "white", 0, "copies taken out"), (p, p["response"], "o", blue, blue, .12, "Pythia 8")):
            _, inverse = np.unique(d["event"], return_inverse=True)
            n, some = inverse.max() + 1, []
            for _ in range(100):
                i = np.repeat(np.arange(len(inverse)), np.bincount(rng.integers(0, n, n), minlength=n)[inverse])
                some.append(medians({"distance": d["distance"][i]}, r[i]))
            ax.errorbar(at + shift, 100 * medians(d, r), yerr=100 * np.std(some, 0), fmt=fmt, ms=5, color=color, mfc=face, mew=1.2, lw=1, label=label)
        ax.spines[["top", "right"]].set_visible(False)
        ax.tick_params(length=0)
        ax.set_xticks(at, [f"{a:g} to\n{b:g}" for a, b in zip(EDGES, EDGES[1:])], fontsize=7.5)
        ax.axvline(3.5, color="#a8a8a4", lw=.8, ls=(0, (4, 3)), zorder=0)
        ax.set_xlabel("Flight distance of the b hadron (cm)")
        ax.set_title(f"b jets of {lo} to {hi} GeV", fontsize=9, loc="left", color=ink)
    axes[0].set_ylabel("Median response (%)")
    axes[0].legend(frameon=False, fontsize=8, loc="upper left")
    axes[1].text(3.4, axes[1].get_ylim()[1], "beam pipe", ha="right", va="top", color=muted, fontsize=8)
    fig.tight_layout()
    for kind in ("png", "pdf"):
        fig.savefig(os.path.join(HERE, "figures", "fig_thesis." + kind), dpi=200)


if __name__ == "__main__":
    main()
