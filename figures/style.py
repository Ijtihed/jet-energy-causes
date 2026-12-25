"""One look for all graphs: message in the title, labels on the data, blue for content, orange for the fault, grey for what is not explained"""
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
INK, GREY, BLUE, ORANGE, NEUTRAL, AXIS, GRID = "#191919", "#5f5f5f", "#257de0", "#f47230", "#9a9a95", "#a8a8a4", "#ececea"


def use(size=10.5):
    plt.rcParams.update({
        "font.family": ["Liberation Sans", "DejaVu Sans"], "font.size": size, "text.color": INK, "pdf.fonttype": 42,
        "axes.titlesize": size + 1, "axes.titleweight": "bold", "axes.titlelocation": "left", "axes.titlepad": 10, "axes.labelcolor": GREY,
        "axes.edgecolor": "#c8c8c4", "axes.linewidth": .8, "axes.axisbelow": True, "grid.color": GRID, "grid.linewidth": .8,
        "xtick.color": GREY, "ytick.color": GREY, "xtick.major.size": 0, "ytick.major.size": 0, "xtick.major.pad": 5, "ytick.major.pad": 5,
        "axes.spines.top": False, "axes.spines.right": False, "legend.frameon": False})


def minus(text):
    return text.replace("-", "\u2212")


def save(figure, name, dpi=200):
    for kind in ("png", "pdf"):
        figure.savefig(os.path.join(HERE, f"{name}.{kind}"), dpi=dpi)
    plt.close(figure)
