"""python figures/fig_front.py      the graphs of the front page (fig_fault, fig_gluon), of the proposal (fig_three) and of the plan (fig_plan)

Every point is calculated from tables/, nothing is typed in (needs matplotlib). The plan is a drawing."""
import json
import os
import sys

sys.path[:0] = [os.path.dirname(os.path.abspath(__file__)), os.path.dirname(os.path.dirname(os.path.abspath(__file__)))]
from style import AXIS, BLUE, GREY, INK, NEUTRAL, ORANGE, minus, plt, save, use  # noqa: E402
import numpy as np  # noqa: E402

from jetscope import causes, stored, swap  # noqa: E402

column = causes.COLUMNS.index


def rise(a, title):
    """b jets in multijet events, as simulated and without the particles that are simulated twice"""
    x, v, e = [], [], []
    for _, s, k, m in causes.ROWS:
        if k == 5 and s in ("mj", "hi"):
            value, error = causes.row(s, k, m)
            x.append(np.sqrt(np.prod([float(q) for q in m.split("-")]))), v.append(value), e.append(error)
    x, v, e = np.array(x), np.array(v), np.array(e)
    order = np.argsort(x)
    x, v, e = x[order], v[order], e[order]
    top, low = v[:, column("total")], v[:, column("without")]
    a.fill_between(x, low, top, color=ORANGE, alpha=.14, lw=0)
    a.axhline(0, color=AXIS, lw=.9, zorder=1)
    a.errorbar(x, low, yerr=e[:, column("without")], fmt="o-", ms=5.5, color=INK, mfc="white", mew=1.3, lw=1.3)
    a.errorbar(x, top, yerr=e[:, column("total")], fmt="o-", ms=6, color=ORANGE, lw=1.8)
    a.set_xscale("log"), a.set_xticks([50, 100, 200, 300, 500, 1000], ["50", "100", "200", "300", "500", "1000"]), a.minorticks_off()
    a.set_xlim(50, 1000), a.set_ylim(-1.5, 4.1), a.set_yticks([-1, 0, 1, 2, 3, 4], [minus(f"{t:+d}") if t else "0" for t in range(-1, 5)])
    a.text(215, 2.95, "as simulated", color="#b8470f", ha="right", va="center", weight="bold")
    a.text(960, -1.05, "fault taken out", ha="right", va="center", weight="bold")
    a.set_xlabel("Jet momentum (GeV)"), a.set_ylabel(minus("Herwig minus Pythia (%)")), a.set_title(title)


def repaired(a, title):
    """The same b and c jets, simulated with one CMSSW setting off and on"""
    off, on = (json.load(open(os.path.join(stored.TABLES, f"same_events_{s}.json"))) for s in ("off", "on"))
    steps = np.array([0, .02, .1, .2, .3, .45, .9])
    line = []
    for jets in (off, on):
        jets = [j for j in jets if j["fl"] in (4, 5) and j["corr"]]
        x, y = np.array([j["x_out"] for j in jets]), np.array([j["corr"] / j["pt"] for j in jets])
        groups = [(x >= lo) & (x < hi) for lo, hi in zip(steps, steps[1:])]
        line.append(np.array([(100 * x[g].mean(), y[g].mean(), y[g].std(ddof=1) / np.sqrt(g.sum())) for g in groups]).T)
    (x, y, e), (u, w, f) = line
    a.fill_between(x, np.interp(x, u, w), y, color=ORANGE, alpha=.14, lw=0)
    a.axhline(1, color=AXIS, lw=.9, zorder=1)
    a.errorbar(u, w, yerr=f, fmt="o-", ms=5.5, color=INK, mfc="white", mew=1.3, lw=1.3)
    a.errorbar(x, y, yerr=e, fmt="o-", ms=6, color=ORANGE, lw=1.8)
    a.set_xlim(-3, 65), a.set_ylim(.78, 1.65), a.set_xticks([0, 20, 40, 60]), a.set_yticks([.8, 1, 1.2, 1.4, 1.6])
    a.text(31, 1.42, "setting off", color="#b8470f", ha="right", va="center", weight="bold")
    a.text(63, .88, "setting on", ha="right", va="center", weight="bold")
    a.set_xlabel("Far kaons in the jet (% of momentum)"), a.set_ylabel("Measured / true momentum"), a.set_title(title)


def parts(a, title, in_use=True):
    """Gluon jets of 100 to 200 GeV in top pairs by cause"""
    v, e = causes.row("tl", 21, "100-200")
    total, wide = v[column("total")], e[column("total")]
    bars = [("Neutral kaons", v[0], BLUE), ("Neutrons, hyperons", v[1], BLUE), ("Other content", v[2], BLUE), ("Small parts", total - sum(v[:3]), NEUTRAL)]
    at = 0.0
    for y, (name, part, colour) in zip((4, 3, 2, 1), bars):
        a.barh(y, part, left=at, height=.62, color=colour, lw=0)
        end = at + part
        inside = colour == BLUE
        a.text(at + part / 2 if inside else at + .05, y, minus(f"{part:+.2f}"), va="center", ha="center" if inside else "left", color="white" if inside else INK, weight="bold")
        a.plot([end] * 2, [y - .31, y - .69], color=AXIS, lw=.9)
        at = end
    a.axvline(0, color=AXIS, lw=.9, zorder=0)
    a.errorbar(total, 0, xerr=wide, fmt="o", ms=7.5, color=INK, lw=1.6)
    a.text(total + wide + .05, 0, minus(f"{total:+.2f}"), va="center", weight="bold")
    if in_use:
        a.plot(causes.IN_USE[21]["100-200"], 0, "D", ms=7, color=NEUTRAL)
        a.text(causes.IN_USE[21]["100-200"], .38, "in use", ha="center", va="center", color=GREY)
    a.set_yticks([4, 3, 2, 1, 0], [n for n, *_ in bars] + ["Total"]), a.tick_params(axis="y", labelcolor=INK), a.spines["left"].set_visible(False)
    a.set_xlim(-.62, 1.3), a.set_ylim(-.55, 4.5), a.set_xticks([-.5, 0, .5, 1], [minus("-0.5"), "0", "+0.5", "+1.0"])
    a.set_xlabel(minus("Herwig minus Pythia (%)")), a.set_title(title)


def tested(a, title):
    """Measured over predicted change when one kind of particle is exchanged"""
    a.plot([1, 1], [0, 4.45], color=INK, lw=1.1, ls=(0, (4, 3)), zorder=1)
    a.text(1, 4.55, "perfect prediction", ha="center", va="bottom", color=GREY)
    rows = [(4, "K", "gluon"), (3, "K", "quark"), (1.6, "N", "gluon"), (.6, "N", "quark")]
    for y, s, jets in rows:
        v, e = swap.result(s, jets=jets)
        a.errorbar(v, y, xerr=e, fmt="o", ms=8, color=BLUE, lw=2.2)
        a.text(1.36, y, f"{v:.2f} ± {e:.2f}", va="center")
    a.set_yticks([y for y, *_ in rows], [f"{'Kaons' if s == 'K' else 'Neutrons'}, {j} jets" for _, s, j in rows]), a.tick_params(axis="y", labelcolor=INK)
    a.spines["left"].set_visible(False), a.set_xlim(.4, 1.62), a.set_ylim(0, 4.95), a.set_xticks([.5, .75, 1, 1.25], ["0.5", "0.75", "1", "1.25"])
    a.set_xlabel("Measured / predicted change"), a.set_title(title)


def plan():
    use(10.5)
    figure, a = plt.subplots(figsize=(8.4, 3.1))
    rows = (("Your blind test, first table", 0, 3, BLUE), ("Check of Run 3 samples", 1, 3, BLUE), ("Full table of causes", 3, 8, BLUE), ("Kaons in LHC data", 8, 12, ORANGE), ("Against your data, handover", 11.5, 13, BLUE))
    for week in range(14):
        a.axvline(week, color="#ececea", lw=.8, zorder=0)
    for y, (name, lo, hi, colour) in zip(range(len(rows))[::-1], rows):
        a.barh(y, hi - lo - .08, left=lo + .04, height=.56, color=colour, lw=0)
        a.text((lo + hi) / 2, y, f"{hi - lo:g} weeks" if hi - lo > 1.6 else "", ha="center", va="center", color="white" if colour == BLUE else INK, weight="bold")
    a.axvline(8, color=INK, lw=1.3, zorder=1), a.plot(8, 4.75, "v", ms=8, color=INK, clip_on=False)
    a.text(8.2, 4.75, "Week 8: we decide together", va="center", weight="bold"), a.text(12.15, 1, "new data", va="center", color="#b8470f", weight="bold")
    a.set_yticks(range(len(rows))[::-1], [n for n, *_ in rows]), a.tick_params(axis="y", labelcolor=INK), a.spines["left"].set_visible(False)
    a.set_xlim(0, 13.2), a.set_ylim(-.5, 5), a.set_xticks([0, 3, 8, 12, 13]), a.set_xlabel("Weeks, June to August 2027")
    figure.tight_layout()
    save(figure, "fig_plan")


if __name__ == "__main__":
    use(10.5)
    figure, (a, b) = plt.subplots(1, 2, figsize=(8.8, 3.7))
    rise(a, "One fault makes b jets drift apart"), repaired(b, "One setting changed, and it is gone")
    figure.tight_layout(w_pad=2.5), save(figure, "fig_fault")
    figure, (a, b) = plt.subplots(1, 2, figsize=(8.8, 3.5))
    parts(a, "A small difference hides larger parts"), tested(b, "The two largest parts, tested directly")
    figure.tight_layout(w_pad=2), save(figure, "fig_gluon")
    use(7.8)
    plt.rcParams.update({"axes.titlepad": 6, "xtick.major.pad": 3, "ytick.major.pad": 3})
    figure, (a, b, c) = plt.subplots(1, 3, figsize=(7.2, 2.25), gridspec_kw={"width_ratios": [1, 1, 1.12]})
    rise(a, "a  One fault in b jets"), repaired(b, "b  One setting changed"), parts(c, "c  Gluon jets: hidden parts")
    figure.tight_layout(w_pad=1, pad=.3), save(figure, "fig_three", 300)
    plan()
