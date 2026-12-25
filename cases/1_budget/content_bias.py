"""Is the linear content estimate biased? python content_bias.py SCOPE [flavour]
Half 1 gives the slopes. In half 2 the share of one species is pushed up or down with smooth weights, so the true shift is known.
Same jets before and after, so most of the noise cancels. Errors: 40 event blocks."""
import sys

import numpy as np

sys.path.insert(0, "prototype")
from jetscope.scan import CELLS
from jetscope.table import load

NAMES = ["K0_L", "K0_S", "n", "p", "hyperons", "K+-", "photon", "e+mu", "number", "hardest"]
t = load(f"{sys.argv[1]}/67992", [int(x) for x in sys.argv[2].split(",")], (50, 300), only=[])
half = t.block % 2 == 0
cell = np.eye(len(CELLS) - 1)[np.digitize(t.pt, CELLS[1:-1])]
cell = cell[:, cell.sum(0) > 0]
C = t.content
print(len(t), "jets")


def design(kind):
    if kind == "linear":
        return np.column_stack([cell, C])
    knots = [np.quantile(C[:, i][C[:, i] > 0], [0.5, 0.85]) if (C[:, i] > 0).any() else [1, 1] for i in range(C.shape[1])]
    bend = np.column_stack([np.maximum(C[:, i] - k, 0) for i in range(C.shape[1]) for k in knots[i]])
    if kind == "bent":
        return np.column_stack([cell, C, bend])
    logpt = np.log(t.pt / 100)[:, None]
    return np.column_stack([cell, C, bend, C * logpt])


models = {}
for kind in ("linear", "bent", "bent+pt"):
    X = design(kind)
    models[kind] = X @ np.linalg.lstsq(X[half], t.response[half], rcond=None)[0]
h = ~half
blocks = np.unique(t.block[h])
for i, name in enumerate(NAMES):
    for sign in (1, -1):
        x = np.minimum(C[h, i], np.quantile(C[h, i], 0.999))
        x = (x - x.mean()) / x.std()
        w = np.exp(sign * 0.35 * np.clip(x, -3, 3))

        def shift(y, keep=slice(None)):
            return 100 * ((w[keep] * y[keep]).sum() / w[keep].sum() - y[keep].mean())

        y, b = t.response[h], t.block[h]
        row = []
        true = shift(y)
        for kind, m in models.items():
            d = np.array([shift((m[h] - y), b != k) for k in blocks])
            row.append(f"{kind} {shift(m[h]):+.2f} (off by {shift(m[h] - y):+.3f} +- {np.sqrt((len(blocks) - 1) / len(blocks) * ((d - d.mean()) ** 2).sum()):.3f})")
        print(f"{name:9s} {sign:+d}: true {true:+.2f}; " + "; ".join(row))
