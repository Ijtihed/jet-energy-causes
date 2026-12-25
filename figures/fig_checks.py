"""python figures/fig_checks.py [method] [causes] [files] [plan] [question] [swap]      the graphs of VERIFICATION.md and PLAN.md

Every point is calculated from tables/ and from the stored answers of the blind test, nothing is typed in (needs matplotlib). The plan is a drawing."""
import json
import os
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path[:0] = [ROOT, os.path.join(ROOT, "verify"), os.path.join(ROOT, "benchmark", "small_test")]
from jetscope import causes, comparisons, handover, kaons, older, stored, swap  # noqa: E402

INK, GREY, BLUE, ORANGE, NEUTRAL, AXIS = "#191919", "#666666", "#257de0", "#f47230", "#9a9a95", "#a8a8a4"
plt.rcParams.update({"font.family": ["Liberation Sans", "DejaVu Sans"], "font.size": 8.5, "text.color": INK, "axes.labelcolor": GREY, "xtick.color": GREY, "ytick.color": GREY, "axes.edgecolor": "#c8c8c4", "axes.linewidth": .8, "pdf.fonttype": 42, "axes.titlesize": 9, "axes.titlelocation": "left"})
minus = lambda t: t.replace("-", "\u2212")
column = causes.COLUMNS.index


def panels(size=(7.0, 5.6), **more):
    figure, axes = plt.subplots(2, 2, figsize=size, **more)
    for x in axes.flat:
        x.spines[["top", "right"]].set_visible(False)
        x.tick_params(length=0, pad=3.5)
    return figure, axes.flat


def save(figure, name):
    figure.savefig(os.path.join(HERE, name + ".png"), dpi=200)
    figure.savefig(os.path.join(HERE, name + ".pdf"))
    plt.close(figure)


def method():
    import calibration
    import second_implementation
    figure, (a, b, c, d) = panels()

    # a: the programs behind the number in use
    rows = [("pythia6", "50-100", "Herwig++ minus Pythia 6,\n50 to 100 GeV"), ("pythia6", "100-200", "the same,\n100 to 200 GeV")]
    for y, (pythia, momentum, name) in zip((1, 0), rows):
        v, e = older.result(pythia, momentum)
        a.errorbar(v[2, 0], y, xerr=e[2, 0], fmt="o", ms=6, color=INK, lw=1.2)
        a.plot(older.IN_USE[momentum], y, "D", ms=7, color=ORANGE, zorder=3)
        a.text(v[2, 0], y + .16, f"{v[2, 0]:+.2f} ± {e[2, 0]:.2f}", ha="left", va="bottom")
        a.text(older.IN_USE[momentum], y - .16, f"in use {older.IN_USE[momentum]:+.2f}", ha="right", va="top", color=GREY)
    a.set_yticks([1, 0], [n for *_, n in rows]), a.tick_params(axis="y", labelcolor=INK)
    a.set_ylim(-.6, 1.6), a.set_xlim(0, 3.2), a.axvline(0, color=AXIS, lw=.8, zorder=0)
    a.set_xlabel("Gluon minus light-quark jets (%)")
    a.set_title("a  With the older programs the method\n    gives the number in use")

    # b: medians against the curves of the thesis
    x = np.array([causes.thesis_curve(k, s, m) for _, s, k, m in causes.ROWS])
    y, e = np.array([[q[column("median")] for q in causes.row(s, k, m)] for _, s, k, m in causes.ROWS]).T
    lim = (-1.7, 2.7)
    b.plot(lim, lim, color=AXIS, lw=.8, zorder=0)
    far = np.abs(y - x) > 3 * e
    b.errorbar(x[~far], y[~far], yerr=e[~far], fmt="o", ms=4, color=BLUE, lw=.9)
    b.errorbar(x[far], y[far], yerr=e[far], fmt="o", ms=4, color=ORANGE, lw=.9)
    for i in np.flatnonzero(far):
        name, _, _, m = causes.ROWS[i]
        b.text(x[i] + .14, y[i], f"{name.split(' jets')[0]} jets, {m.replace('-', ' to ')} GeV,\nmultijet events", va="center")
    b.set_xlim(lim), b.set_ylim(lim), b.set_xticks([-1, 0, 1, 2]), b.set_yticks([-1, 0, 1, 2]), b.set_aspect("equal")
    b.set_xlabel("CMS thesis, median (%)"), b.set_ylabel("This project, median (%)")
    b.set_title(f"b  Against a CMS thesis: {np.sum(np.abs(y - x) < 2 * e)} of {len(x)}\n    within 2 errors, one far off")

    # c: one program against itself
    p = np.concatenate([v for *_, v in calibration.pulls(40)]).ravel()
    edges = np.arange(-4, 4.01, .4)
    c.hist(p, edges, color=BLUE, rwidth=.92)
    t = np.linspace(-4, 4, 200)
    c.plot(t, len(p) * .4 * np.exp(-t ** 2 / 2) / np.sqrt(2 * np.pi), color=INK, lw=1.2)
    c.text(1.75, c.get_ylim()[1] * .82, f"width {np.sqrt((p ** 2).mean()):.2f}\n(line: 1.00)", va="center")
    c.set_xlabel("Value over error, true value zero"), c.set_ylabel(f"Numbers, {len(p)} in all")
    c.set_title("c  One program against itself:\n    the errors have the right size")

    # d: second program
    value, first, second = second_implementation.calculate(), [], []
    for _, s, k, m in causes.ROWS:
        v, _ = causes.row(s, k, m)
        first += list(v)
        second += list(value(s, k, m))
    first, second = np.array(first), np.array(second)
    d.plot((-1.6, 3.4), (-1.6, 3.4), color=AXIS, lw=.8, zorder=0)
    d.scatter(first, second, s=9, color=BLUE, lw=0)
    d.text(-1.45, 2.95, f"{len(first)} values, largest\ndifference below {10 ** np.ceil(np.log10(np.abs(first - second).max())):.0e}%", va="center")
    d.set_xlim(-1.6, 3.4), d.set_ylim(-1.6, 3.4), d.set_xticks([-1, 0, 1, 2, 3]), d.set_yticks([-1, 0, 1, 2, 3]), d.set_aspect("equal")
    d.set_xlabel("First program (%)"), d.set_ylabel("Second program (%)")
    d.set_title("d  A second program, without shared\n    code, gives the same table")
    figure.tight_layout(w_pad=2, h_pad=1.6)
    save(figure, "fig_method")


def why():
    import marks
    figure, (a, b, c, d) = panels((7.0, 6.0), gridspec_kw={"height_ratios": [1, 1.15]})

    # a: the same events, response against the momentum share of far kaons
    off, on = (json.load(open(os.path.join(stored.TABLES, f"same_events_{s}.json"))) for s in ("off", "on"))
    steps = np.array([0, .02, .1, .2, .3, .45, .9])
    for jets, colour, fill, name, at in ((off, ORANGE, ORANGE, "setting off", (.31, 1.4)), (on, INK, "white", "setting on: repaired", (.33, .86))):
        jets = [j for j in jets if j["fl"] in (4, 5) and j["corr"]]
        x, y = (np.array([j[k] for j in jets]) for k in ("x_out", "corr"))
        y = y / np.array([j["pt"] for j in jets])
        inside = [(x >= lo) & (x < hi) for lo, hi in zip(steps, steps[1:])]
        a.errorbar([x[i].mean() for i in inside], [y[i].mean() for i in inside], [y[i].std(ddof=1) / np.sqrt(i.sum()) for i in inside], fmt="o", ms=5, color=colour, mfc=fill, mew=1.2, lw=1.1)
        a.text(*at, name, ha="right" if fill == ORANGE else "left", va="center")
    a.axhline(1, color=AXIS, lw=.8, zorder=0)
    a.set_xlim(-.03, .65), a.set_ylim(.75, 1.7), a.set_xticks([0, .2, .4, .6]), a.set_yticks([.8, 1, 1.2, 1.4, 1.6])
    a.set_xlabel("Momentum share of far kaons"), a.set_ylabel("Measured over true momentum")
    a.set_title("a  The same events, one CMSSW\n    setting changed")

    # b: real CMSSW against the proved model
    data = json.load(open(os.path.join(stored.TABLES, "handover_cmssw.json")))
    versions = sorted(data["versions"], key=lambda v: data["versions"][v] == "as released")
    order = sorted(data["cases"], key=lambda k: (round(k["measured"]["10_6_17_patch1"]), k["status"] == 11, k["r"]))
    seen = np.array([[k["measured"][v] for k in order] for v in versions])

    def model(k, v):
        t = handover.handmade(k)
        return 1 + (handover.given(t, (2, 11) if data["versions"][v] == "repaired" else (2,)) - handover.made(t)) / 20
    said = np.array([[model(k, v) for k in order] for v in versions])
    wrong = np.abs(seen - said) > .02
    b.imshow(np.round(seen), cmap=matplotlib.colors.ListedColormap(["#dcdcd8", ORANGE]), vmin=1, vmax=2, aspect="auto", interpolation="none")
    b.set_xticks(np.arange(-.5, 40), minor=True), b.set_yticks(np.arange(-.5, 9), minor=True)
    b.grid(which="minor", color="white", lw=1), b.tick_params(which="minor", length=0)
    for i, k in zip(*np.nonzero(wrong)):
        b.text(k, i, "x", ha="center", va="center")
    short = lambda v: v.replace(", one line changed", ", one line").replace("_patch", "_p")
    b.set_yticks(range(len(versions)), [short(v) for v in versions], fontsize=7.2), b.tick_params(axis="y", labelcolor=INK)
    b.set_xticks([]), b.spines[:].set_visible(False)
    b.set_xlabel(f"40 hand-made decays. Orange: the kaon arrives twice.\nThe proved model is wrong in {wrong.sum()} of {wrong.size}")
    b.set_title("b  Real CMSSW and the proved model\n    agree in every case")

    # c: what stays unexplained
    names, v, e = [], [], []
    for name, s, k, m in causes.ROWS:
        x, y = causes.row(s, k, m)
        names.append(name), v.append(x[column("open")]), e.append(y[column("open")])
    chi, n, p = causes.consistent("open")
    at = np.arange(len(v))[::-1]
    c.axvline(0, color=AXIS, lw=.8, zorder=0)
    c.errorbar(v, at, xerr=e, fmt="o", ms=3.6, color=BLUE, lw=.9)
    kinds = [x.split(" jets")[0] for x in names]
    for kind in dict.fromkeys(kinds):
        rows = [y for y, k in zip(at, kinds) if k == kind]
        c.text(-1.62, np.mean(rows), {"u, d, s": "u, d, s"}.get(kind, kind), ha="right", va="center")
        if min(rows) > 0:
            c.axhline(min(rows) - .5, color="#e4e4e0", lw=.8, zorder=0)
    c.set_yticks([]), c.spines["left"].set_visible(False), c.set_xlim(-1.5, 1.5), c.set_xticks([-1, 0, 1]), c.set_ylim(-.7, len(v) - .3)
    c.set_xlabel(f"Part that nobody has explained (%)\nall rows together: probability {p:.2f}")
    c.set_title("c  What stays unexplained is\n    compatible with zero in 28 rows")

    # d: blind test
    solvers = (("agent", "AI agent"), ("program", "Program with\nthe list"), ("one_reading", "AI, one\nreading"))
    colour = {"found": BLUE, "partly": "white", "missed": "white"}
    for y, (key, name) in zip((2, 1, 0), solvers):
        rows, false = marks.each_change(key)
        for x, (_, _, state) in enumerate(rows):
            d.plot(x, y, "s", ms=8.5, color=colour[state], mec=BLUE if state == "found" else NEUTRAL, mew=1)
        d.text(13, y, f"{sum(s == 'found' for *_, s in rows)} of {len(rows)}", va="center")
        d.text(13, y - .32, f"{len(false)} false" + (" claim" if len(false) == 1 else " claims"), va="center", color=GREY, fontsize=7.2)
    d.set_yticks([2, 1, 0], [n for _, n in solvers]), d.tick_params(axis="y", labelcolor=INK)
    d.set_xticks([]), d.set_xlim(-.7, 16), d.set_ylim(-.8, 2.7), d.spines[:].set_visible(False)
    d.set_xlabel("13 hidden changes, one square each. Filled: found.\n12 pairs are too few to rank agent and program")
    d.set_title("d  Changes hidden in real pairs of\n    Herwig and Pythia samples")
    figure.tight_layout(w_pad=1.6, h_pad=1.6)
    save(figure, "fig_causes")


def plan():
    figure, a = plt.subplots(figsize=(7.0, 2.15))
    a.spines[["top", "right", "left"]].set_visible(False), a.tick_params(length=0, pad=3.5)
    rows = (("Your blind test, first table on your samples", 0, 3, BLUE), ("Run 3: which samples have the fault?", 1, 3, BLUE), ("Full table with correlations, package", 3, 8, BLUE),
            ("Kaons in LHC jets, b baryons", 8, 12, ORANGE), ("Against flavour response from data, handover", 11.5, 13, BLUE))
    for y, (name, lo, hi, colour) in zip(range(len(rows))[::-1], rows):
        a.barh(y, hi - lo, left=lo, height=.5, color=colour, lw=0)
        a.text(*((hi + .15, y) if hi < 9 else (lo - .15, y)), name, va="center", ha="left" if hi < 9 else "right", bbox=dict(fc="white", ec="none", pad=1), zorder=1)
    a.axvline(8, color=INK, lw=1, ls=(0, (4, 3)), zorder=0)
    a.text(8.12, len(rows) - .42, "week 8: decision with you", va="center")
    a.set_xlim(0, 13), a.set_ylim(-.6, len(rows) - .1), a.set_yticks([]), a.set_xticks(np.arange(0, 14)), a.set_xlabel("Week, June to August 2027. Orange: the part that can fail; published rates are the way out")
    figure.tight_layout()
    save(figure, "fig_plan")


def files():
    m = comparisons.nanoaod()
    rows, chi, p, worst = m.result(show=False)
    figure, a = plt.subplots(figsize=(7.0, 3.1))
    a.spines[["top", "right", "left"]].set_visible(False), a.tick_params(length=0, pad=3.5)
    for i, ((sample, kind, lo, hi), (v, e, w, d, _)) in enumerate(zip(m.COMPARED, rows)):
        y = len(rows) - 1 - i
        a.errorbar(v, y + .16, xerr=e, fmt="o", ms=5, color=NEUTRAL, mfc="white", mew=1.1, lw=1.1, label="MiniAOD, first program" if not i else None)
        a.errorbar(w, y - .16, xerr=d, fmt="o", ms=5, color=BLUE, mew=1.1, lw=1.4, label="NanoAOD, new program" if not i else None)
    a.set_yticks(range(len(rows))[::-1], [f"{'u, d, s' if k == 'uds' else k}, {s}, {lo} to {hi} GeV" for s, k, lo, hi in m.COMPARED]), a.tick_params(axis="y", labelcolor=INK)
    a.axvline(0, color=AXIS, lw=.8, zorder=0), a.set_xticks(range(-1, 4)), a.set_xticklabels([minus(f"{t:+d}") if t else "0" for t in range(-1, 4)])
    a.set_xlabel(f"Herwig 7 minus Pythia 8, jet response (%). Chi-square {chi:.1f} for {len(rows)} numbers, probability {p:.2f}")
    a.legend(loc="upper right", frameon=False)
    figure.tight_layout()
    save(figure, "fig_files")


def question():
    figure, (a, b) = plt.subplots(1, 2, figsize=(7.0, 2.5), sharey=True)
    rows = (("Pythia 8", "P", BLUE), ("Herwig, CMS 2016", "T", ORANGE), ("Herwig, CMS 2024", "N", ORANGE), ("Herwig, kaons right at LEP", "S", ORANGE))
    soft, hard = kaons.rehearsal("soft"), kaons.rehearsal("hard")
    for y, (name, s, colour) in zip(range(len(rows))[::-1], rows):
        for x, (v, e) in ((a, kaons.pure(s, "G", "soft")), (b, (kaons.expected(s), None))):
            x.errorbar(v, y, xerr=e, fmt="o", ms=6, color=colour, mew=1.2, lw=1.2)
            x.text(v + (e + .08 if x is a else .025), y, f"{v:.1f}%" if x is a else f"{v:.2f}", va="center")
    for x, at, width, text in ((a, 3.4, soft["total_G"][0], "expected error\nof a measurement"), (b, .85, hard["events_ratio"][0], f"error of {kaons.JETS:,} jets\nalone, method not tested")):
        x.spines[["top", "right", "left"]].set_visible(False), x.tick_params(length=0, pad=3.5)
        x.plot([at * (1 - width), at * (1 + width)], [-1, -1], color=INK, lw=2.2, solid_capstyle="butt")
        x.text(at * (1 + width) + (.08 if x is a else .015), -1, text, va="center", color=GREY, fontsize=7.6)
        x.set_ylim(-1.6, len(rows) - .5)
    a.set_yticks(range(len(rows))[::-1], [n for n, *_ in rows]), a.tick_params(axis="y", labelcolor=INK)
    a.set_xlim(2.2, 5.6), a.set_xticks([2.5, 3, 3.5, 4, 4.5]), b.set_xlim(.65, 1.38), b.set_xticks([.7, .8, .9, 1, 1.1])
    a.set_xlabel("Share of the jet momentum (%)"), b.set_xlabel("Multijet jets over jets opposite a Z boson")
    a.set_title("a  Kaons of 1 to 20 GeV, gluon jets"), b.set_title("b  Kaons above 20 GeV")
    figure.tight_layout(w_pad=1.5)
    save(figure, "fig_question")


def exchanged():
    kinds = [k for k in swap.PARTON if k in stored.table("swap")]
    figure, axes = plt.subplots(len(kinds), 2, figsize=(7.0, .3 + 2.4 * len(kinds)), sharey=True, sharex=True, squeeze=False)
    for x, (jets, (s, (name, _, _))), letter in zip(axes.flat, [(k, w) for k in kinds for w in swap.SWAPS.items()], "abcd"):
        x.spines[["top", "right"]].set_visible(False), x.tick_params(length=0, pad=3.5)
        share, p, d, e, _ = np.array(swap.steps(s, jets)).T
        x.plot(share, p, color=ORANGE, lw=1.6, label="predicted by the table"), x.axhline(0, color=AXIS, lw=.8, zorder=0)
        x.errorbar(share, d, yerr=e, fmt="o", ms=5, color=BLUE, lw=1.2, label="measured, same events")
        x.set_title(f"{letter}  {jets.capitalize()} jets: {name}")
        x.text(.03, .95, "measured / predicted\n%.2f ± %.2f" % swap.result(s, jets=jets), transform=x.transAxes, va="top")
    for x in axes[-1]:
        x.set_xlabel("Their share of the jet momentum (%)")
    for x in axes[:, 0]:
        x.set_ylabel("Change of the response (%)")
    figure.legend(*axes[0, 1].get_legend_handles_labels(), loc="lower center", ncol=2, frameon=False)
    figure.tight_layout(w_pad=1.5, rect=(0, .05, 1, 1))
    save(figure, "fig_swap")


if __name__ == "__main__":
    for name in sys.argv[1:] or ("method", "causes", "files", "plan", "question", "swap"):
        {"method": method, "causes": why, "files": files, "plan": plan, "question": question, "swap": exchanged}[name]()
