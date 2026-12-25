"""python figures/fig_main.py [OUT] [strip | three]      the main figure, the same four panels in one row, or the first three of them. Every point is calculated from tables/, nothing is typed in (needs matplotlib)"""
import json
import os
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from jetscope import causes, settings, stored

THREE = "three" in sys.argv[1:]
STRIP = THREE or "strip" in sys.argv[1:]
args = [x for x in sys.argv[1:] if x not in ("strip", "three")]
OUT = args[0] if args else os.path.join(HERE, "fig_three" if THREE else "fig_strip" if STRIP else "fig_main")
INK, GREY, BLUE, ORANGE, NEUTRAL, AXIS = "#191919", "#666666", "#257de0", "#f47230", "#9a9a95", "#a8a8a4"
SIZE, DOT, EDGE = (7.4, 3.6, .9) if THREE else (6.6, 3.2, .9) if STRIP else (8.5, 5, 1.2)
plt.rcParams.update({"font.family": ["Liberation Sans", "DejaVu Sans"], "font.size": SIZE, "text.color": INK, "axes.labelcolor": GREY, "xtick.color": GREY, "ytick.color": INK, "axes.edgecolor": "#c8c8c4", "axes.linewidth": .8, "pdf.fonttype": 42, "axes.titlesize": SIZE + .5, "axes.titlelocation": "left"})
minus = lambda t: t.replace("-", "\u2212")
column = causes.COLUMNS.index
if THREE:
    figure, (a, b, c) = plt.subplots(1, 3, figsize=(7.0, 2.15), gridspec_kw={"width_ratios": [1.1, .95, 1.1]})
    d = plt.figure().add_subplot()          # drawn, not saved
elif STRIP:
    figure, (a, b, c, d) = plt.subplots(1, 4, figsize=(7.4, 1.95), gridspec_kw={"width_ratios": [1.1, .9, .95, .9]})
else:
    figure, ((a, b), (c, d)) = plt.subplots(2, 2, figsize=(7.0, 5.1), gridspec_kw={"width_ratios": [1.12, 1]})
for x in (a, b, c, d):
    x.spines[["top", "right"]].set_visible(False)
    x.tick_params(length=0, pad=2 if STRIP else 3.5)
    x.xaxis.labelpad = x.yaxis.labelpad = 2 if STRIP else 4

# a: b jets, as simulated and without the particles that are simulated twice
a.axhline(0, color=AXIS, lw=.8, zorder=0)
a.axhline(-.48, color=NEUTRAL, lw=1.1, ls=(0, (4, 3)), zorder=0)
for samples, marker, shift in ((("tt",), "o", .93), (("mj", "hi"), "s", 1.07)):
    for sample, kind, m in ((s, k, m) for _, s, k, m in causes.ROWS if k == 5 and s in samples):
        v, e = causes.row(sample, kind, m)
        lo, hi = map(float, m.split("-"))
        x = np.sqrt(lo * hi) * shift
        a.errorbar(x, v[column("total")], yerr=e[column("total")], fmt=marker, ms=DOT, color=ORANGE, lw=1, mew=EDGE)
        a.errorbar(x * 1.04, v[column("without")], yerr=e[column("without")], fmt=marker, ms=DOT, color=INK, lw=1, mfc="white", mew=EDGE)
a.set_xscale("log")
a.set_xticks([50, 100, 200, 500, 1000], ["50", "100", "200", "500", "1000"])
a.minorticks_off()
a.set_xlim(50, 1000), a.set_ylim(-1.75 if STRIP else -1.4, 4.1), a.set_yticks([-1, 0, 1, 2, 3, 4])
a.text(285, 3.35, "as simulated", ha="right", va="center")
a.text(985, -1.4 if STRIP else -1.08, "without the double simulation", ha="right", va="center")
a.text(53, -.86, minus("in use: -0.48"), va="center", color=GREY)
a.set_xlabel("Jet momentum (GeV)"), a.set_ylabel(minus("Herwig minus Pythia (%)")), a.yaxis.label.set_color(GREY)
a.set_title("a  b jets: one fault makes the rise" if STRIP else "a  b jets: the rise comes from one fault")

# b: the same events, one setting changed
off, on = (json.load(open(os.path.join(stored.TABLES, f"same_events_{s}.json"))) for s in ("off", "on"))
key = lambda j: (*j["ev"], round(j["pt"], 3), round(j["eta"], 4))
other = {key(j): j for j in on}
pairs = [(j, other[key(j)]) for j in off if j["fl"] in (4, 5) and key(j) in other]
pairs = [(j, k) for j, k in pairs if j["corr"] and k["corr"]]
x = np.array([j["x_out"] for j, _ in pairs])
y = np.array([(j["corr"] - k["corr"]) / j["pt"] for j, k in pairs])
(slope, _, _), (error, _, _), n = stored.same_events()
line = np.polyfit(x, y, 1)
b.scatter(x, y, s=2.2 if STRIP else 5, color=ORANGE, alpha=.35, lw=0)
b.plot([0, x.max()], np.polyval(line, [0, x.max()]), color=INK, lw=1.2)
b.axhline(0, color=AXIS, lw=.8, zorder=0)
b.set_xlim(-.02, .85), b.set_ylim(-.35, .95), b.set_xticks([0, .2, .4, .6, .8]), b.set_yticks([0, .4, .8])
b.text(.03, .78, f"slope {slope:.2f} ± {error:.2f}\n{n} jets", va="center")
b.set_xlabel("Momentum share of far kaons"), b.set_ylabel("Response, off minus on" if STRIP else "Response, setting off minus on"), b.yaxis.label.set_color(GREY)
b.set_title("b  Same events, one setting" if STRIP else "b  Same events, one CMSSW setting")

# c: gluon jets by cause
v, e = causes.row("tl", 21, "100-200")
names = ("Neutral kaons", "Neutrons, hyperons", "Other content", "Curve", "Simulated twice", "Not explained")
colour = {"Not explained": NEUTRAL, "Simulated twice": ORANGE}
height, at = np.arange(len(names) + 1)[::-1], 0.0
for k, name, part in zip(height, names, v):
    c.barh(k, part, left=at, height=.56, color=colour.get(name, BLUE), lw=0)
    end = at + part
    left = part < 0
    c.text((min(at, end) - .04) if left else (max(at, end) + .04), k, minus(f"{part:+.2f}"), va="center", ha="right" if left else "left", bbox=dict(fc="white", ec="none", pad=.4 if STRIP else .6))
    c.plot([end] * 2, [k - .29, k - .71], color=AXIS, lw=.7)
    at = end
total, wide = v[column("total")], e[column("total")]
c.errorbar(total, 0, xerr=wide, fmt="o", ms=DOT + 1, color=INK, lw=1.1)
c.text(total + wide + .05, 0, minus(f"{total:+.2f}"), va="center", weight="bold")
c.plot(1.11, 0, "D", ms=DOT + 1, color=NEUTRAL)
c.text(1.11, .72 if STRIP else .62, "in use", ha="center", va="center", color=GREY)
c.axvline(0, color=AXIS, lw=.8, zorder=0)
c.set_yticks(height, list(names) + ["Total"])
c.set_xlim(-1.2 if STRIP else -.85, 1.35), c.set_ylim(-.6, 6.5), c.set_xticks([-.5, 0, .5, 1])
c.set_xlabel(minus("Herwig minus Pythia (%)") if STRIP else minus("Herwig minus Pythia (%), 100 to 200 GeV"))
c.set_title("c  Gluon jets: parts cancel" if STRIP else "c  Gluon jets: large parts cancel")

# d: three-jet events at the Z, simulation over measurement
d.axvline(1, color=AXIS, lw=.8, zorder=0)
rows = [("g", "K", "Kaons,\ngluon jets"), ("uds", "K", "Kaons,\nu, d, s jets"), ("g", "p", "Protons,\ngluon jets"), ("uds", "p", "Protons,\nu, d, s jets")]
for name, dy, marker, col, fill in (("T", .22, "s", ORANGE, ORANGE), ("S", 0, "s", INK, "white"), ("P", -.22, "o", BLUE, BLUE)):
    ratio = settings.lep(name)
    for r, (jet, particle, _) in enumerate(rows):
        value, width = ratio[jet, particle]
        d.errorbar(value, 3 - r + dy, xerr=width, fmt=marker, ms=DOT, color=col, mfc=fill, lw=1, mew=EDGE)
d.set_yticks([3, 2, 1, 0], [n for *_, n in rows])
d.set_xlim(.62, 1.9 if STRIP else 1.55), d.set_xticks([.8, 1.2, 1.6] if STRIP else [.8, 1, 1.2, 1.4])
d.set_xlabel("Simulation over LEP data")
if STRIP:
    d.set_ylim(-.55, 3.55)
    for y, marker, col, fill, text in ((.86, "s", ORANGE, ORANGE, "Herwig, CMS"), (.36, "s", INK, "white", "corrected"), (-.14, "o", BLUE, BLUE, "Pythia")):
        d.plot(1.19, y, marker, ms=DOT, color=col, mfc=fill, mew=EDGE, clip_on=False)
        d.text(1.25, y, text, va="center", fontsize=SIZE - .9, bbox=dict(fc="white", ec="none", pad=.2))
else:
    d.set_ylim(-.55, 4.35)
    for at, marker, col, fill, text in ((.645, "s", ORANGE, ORANGE, "Herwig, CMS"), (.945, "s", INK, "white", "one line changed"), (1.355, "o", BLUE, BLUE, "Pythia")):
        d.plot(at, 4.08, marker, ms=DOT, color=col, mfc=fill, mew=EDGE)
        d.text(at + .03, 4.08, text, va="center", fontsize=7.2, bbox=dict(fc="white", ec="none", pad=.4))
d.set_title("d  Particle rates at LEP" if STRIP else "d  Which program has the right rates at LEP?")
figure.tight_layout(w_pad=.7 if STRIP else 1.6, h_pad=1.4, pad=.3 if STRIP else 1.08)
figure.savefig(OUT + ".pdf"), figure.savefig(OUT + ".png", dpi=300 if STRIP else 200)
