# python fig_agent.py OUT      marks from experiments/A1_agent_tests/RESULT_T1B.md and RESULT_T1B2.md (blind judges)
import sys
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
from matplotlib.patches import Wedge, Circle
INK, MUT, BL, LINE = "#191919", "#666666", "#257de0", "#e6e6e3"
plt.rcParams.update({"font.family": ["Liberation Sans", "DejaVu Sans"], "font.size": 9, "text.color": INK, "pdf.fonttype": 42})
rows = [("Soft particles missing in the generated jets", 0, 0, 2, 2), ("18% of the events without energy correction", 0, 0, 2, 2), ("Half a GeV too much in every jet", 0, 0, 1, 2), ("Too many baryons", 0, 0, 2, 2),
        ("13% of the \"b jets\" are not b jets", 0, 1, 2, 2), ("Jets of low measured momentum missing", 0, 0, 2, 2), ("Photon energy lost in one detector slice", 1, 0, 2, 2), ("Tracks lost for late charm decays", 1, 2, 2, 2)]
F, a = plt.subplots(figsize=(7.8, 3.4)); a.set_aspect("equal"); a.axis("off")
X, h = (10.7, 13.4, 16.8, 20.0), 0.92
for k, (name, *m) in enumerate(rows):
    y = -k * h
    a.text(0, y, name, va="center"); a.plot([0, 21.4], [y - h / 2] * 2, color=LINE, lw=.7)
    for x, v in zip(X, m):
        if v == 2: a.add_patch(Circle((x, y), .27, color=BL, lw=0))
        else: a.add_patch(Circle((x, y), .27, fc="white", ec="#a8a8a4", lw=1))
        if v == 1: a.add_patch(Wedge((x, y), .27, 90, 270, color=BL, lw=0))
for x, t, s in zip(X, ("Fixed\nscript", "AI reads its\noutput once", "AI reads general\ncomparison once", "Agent with\nown tools"), ("0 of 8", "1 of 8", "7 of 8", "8 of 8")):
    a.text(x, .75, t, ha="center", va="baseline", color=MUT, linespacing=1.15); a.text(x, -8 * h - .02, s, ha="center", va="center", weight="bold")
a.text(0, -8 * h - .02, "Found", va="center", weight="bold"); a.text(0, .75, "Planted cause\n(none was on the script's list)", va="baseline", color=MUT, linespacing=1.15)
a.set_xlim(-.2, 21.7); a.set_ylim(-8 * h - .6, 2.1); F.savefig(sys.argv[1] + ".pdf", bbox_inches="tight", pad_inches=.05); F.savefig(sys.argv[1] + ".png", dpi=200, bbox_inches="tight", pad_inches=.05)
