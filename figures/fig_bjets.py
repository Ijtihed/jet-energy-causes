# python fig_main.py C1B_OFF.json C1B_ON.json OUT      numbers from experiments/R4_same_process, C1_same_events, R5_cms_quantity
import json, sys
import numpy as np, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
INK, MUT, GRID, BL, OR, AQ = "#191919", "#666666", "#e6e6e3", "#257de0", "#f47230", "#00b894"
plt.rcParams.update({"font.family": ["Liberation Sans", "DejaVu Sans"], "font.size": 8.5, "text.color": INK, "axes.labelcolor": MUT, "xtick.color": MUT, "ytick.color": INK, "axes.edgecolor": "#c8c8c4", "axes.linewidth": .8, "pdf.fonttype": 42, "axes.titlesize": 9, "axes.titlelocation": "left"})
F, (a, b, c) = plt.subplots(1, 3, figsize=(8.2, 3.05), gridspec_kw={"width_ratios": [1.05, .95, 1.1]})
for x in (a, b, c):
    x.spines[["top", "right"]].set_visible(False); x.tick_params(length=0)
# a: b minus light, equal processes, 55 terms
parts = [("Particle content", .02, .04, BL), ("Simulation fault", .36, .01, OR), ("Unexplained", .07, .07, "#b9b9b4")]
y, at = np.arange(4)[::-1], 0.0
for k, (n, v, e, col) in zip(y, parts):
    a.barh(k, v, left=at, height=.52, color=col, lw=0); a.errorbar(at + v, k, xerr=e, color=INK, lw=.9, capsize=0)
    a.text(at + v + e + .025, k, f"{v:+.2f}", va="center", fontsize=8.5); a.plot([at + v] * 2, [k - .27, k - .73], color="#a8a8a4", lw=.7); at += v
a.errorbar(.45, 0, xerr=.06, fmt="o", ms=6, color=INK, lw=.9); a.text(.36, 0, "+0.45 ± 0.06", va="center", ha="right", weight="bold", fontsize=8.5)
a.axvline(0, color="#a8a8a4", lw=.8, zorder=0); a.set_yticks(y, [n for n, *_ in parts] + ["Total"]); a.set_xlim(-.08, .72); a.set_xticks([0, .2, .4, .6]); a.set_ylim(-.6, 3.5)
a.set_xlabel("Herwig 7 minus Pythia 8 (%)"); a.set_title("a  b jets relative to light jets,\n    top pairs, 50 to 300 GeV")
# b: same events, one switch
off, on = (json.load(open(f)) for f in sys.argv[1:3]); key = lambda j: (*j["ev"], round(j["pt"], 3), round(j["eta"], 4)); d = {key(j): j for j in on}
P = [(j, d[key(j)]) for j in off if j["fl"] in (4, 5) and key(j) in d]; P = [(j, k) for j, k in P if j["corr"] and k["corr"]]
x = np.array([j["x_out"] for j, _ in P]); D = np.array([(j["corr"] - k["corr"]) / j["pt"] for j, k in P])
s, i = np.polyfit(x, D, 1); b.scatter(x, D, s=5, color=OR, alpha=.35, lw=0); g = np.array([0, x.max()]); b.plot(g, i + s * g, color=INK, lw=1.2)
b.axhline(0, color="#a8a8a4", lw=.8, zorder=0); b.set_xlim(-.02, .85); b.set_ylim(-.35, .95); b.set_xticks([0, .2, .4, .6, .8]); b.set_yticks([0, .4, .8]); b.grid(axis="y", color=GRID, lw=.6)
b.text(.03, .80, f"slope {s:.2f} ± 0.04\n{len(P)} jets", va="center"); b.set_xlabel("Momentum share of far kaons"); b.set_ylabel("Response, setting off minus on"); b.yaxis.label.set_color(MUT); b.set_title("b  Same events, one CMSSW\n    setting: cause confirmed")
# c: the CMS quantity, with and without the fault (R5b)
c.axhspan(-.48, .48, color="#e9e9e6", lw=0, zorder=0); c.axhline(0, color="#a8a8a4", lw=.8, zorder=1)
MJ = ([50, 100, 200, 300, 500, 1000.], [-.37, .10, 2.28, 2.80, 3.08], [.27, .20, .69, .38, .54], [-.54, -.51, .55, -.01, .19], [.28, .19, .65, .32, .43])
TT = ([50, 100, 200, 300.], [.21, .59, 1.55], [.14, .15, .30], [.05, -.09, -.30], [.14, .15, .28])
for (E, v, e, w, d), m, k in ((TT, "o", .93), (MJ, "s", 1.07)):
    E = np.array(E); x = np.sqrt(E[1:] * E[:-1]) * k
    c.errorbar(x, v, yerr=e, fmt=m, ms=5, color=OR, lw=1, mew=1.2); c.errorbar(x * 1.03, w, yerr=d, fmt=m, ms=5, color=INK, lw=1, mfc="white", mew=1.2)
c.set_xscale("log"); c.set_xticks([50, 100, 200, 500, 1000], ["50", "100", "200", "500", "1000"]); c.minorticks_off(); c.set_xlim(50, 1000); c.set_ylim(-1.45, 4.2); c.set_yticks([-1, 0, 1, 2, 3, 4])
c.text(330, 3.75, "with the fault", ha="right", va="center", fontsize=8.5); c.text(960, -1.12, "fault removed", ha="right", va="center", fontsize=8.5); c.text(54, -1.12, "band: size in use", va="center", fontsize=8.5, color=MUT)
c.set_xlabel("Jet momentum (GeV)"); c.set_ylabel("Herwig 7 minus Pythia 8 (%)"); c.yaxis.label.set_color(MUT); c.set_title("c  b jets relative to Z + jet,\n    the quantity CMS uses")
F.tight_layout(w_pad=1.2); F.savefig(sys.argv[3] + ".pdf"); F.savefig(sys.argv[3] + ".png", dpi=200)
