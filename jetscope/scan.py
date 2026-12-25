"""The split of a response difference between sample A and reference B, and the scan for features that break its premise.

Premise: both samples pass through the same detector simulation and reconstruction, so jets with the same particles have the same
expected response. Then slopes (response per unit of a feature) must agree between A and B, and the difference of the means is due to
content alone. A slope that differs means: a fault in the chain, or content that is not in the table. The scan finds and measures it.
Only an intervention (same events, one thing changed) can tell the two apart.

Everything is computed from one matrix of sums per event block, so the errors of all numbers come from leaving out blocks.
"""
from dataclasses import dataclass

import numpy as np

from .table import BLOCKS

CELLS = (50, 60, 70, 85, 100, 125, 150, 200, 300, 500, 1000)


@dataclass
class Number:
    value: float
    error: float

    @property
    def pull(self):
        return self.value / self.error if self.error > 0 else 0.0

    def __str__(self):
        return f"{self.value:+.3f} +- {self.error:.3f}"


class Sums:
    """Sums of products of all columns (momentum cells, features, response) in blocks of events."""

    def __init__(self, jets, features, weight=None, response=None):
        cell = np.digitize(jets.pt, CELLS[1:-1])
        self.n_cells = len(CELLS) - 1
        columns = np.column_stack([np.eye(self.n_cells)[cell], features, jets.response if response is None else response])
        w = np.ones(len(jets)) if weight is None else weight
        self.block = np.array([(columns[m] * w[m, None]).T @ columns[m] for m in (jets.block == k for k in range(BLOCKS))])
        total = self.block.sum(0)
        self.views = np.concatenate([total[None], total - self.block])      # the full sample, then each block left out

    def slopes(self, use):
        """[1 + BLOCKS, len(use)] slopes of the response on the chosen feature columns, momentum cells as free constants."""
        i = np.r_[np.arange(self.n_cells), self.n_cells + np.asarray(use, int)]
        out = []
        for g in self.views:
            live = i[np.diag(g)[i] > 0]
            s = np.zeros(g.shape[0])
            s[live] = np.linalg.lstsq(g[np.ix_(live, live)], g[live, -1], rcond=None)[0]
            out.append(s[i[self.n_cells:]])
        return np.array(out)

    def means(self):
        """[1 + BLOCKS, n_cells, features + 1]: mean of every feature and of the response in each momentum cell; and the cell sizes."""
        c = self.n_cells
        size = np.array([np.diag(g)[:c] for g in self.views])
        return self.views[:, :c, c:] / np.maximum(size, 1e-9)[:, :, None], size


def number(a, b):
    """a, b: the same quantity from views of two independent samples, already combined as f(A view, B full), f(A full, B view)."""
    err = np.sqrt(sum((BLOCKS - 1) / BLOCKS * ((v[1:] - v[1:].mean()) ** 2).sum() for v in (a, b)))
    return Number(float(a[0]), float(err))


def split(A, B, content, breaking=(), reference="B"):
    """Mean response of A minus B in the momentum cells of A, in parts: total, content, one part per breaking feature, unexplained.

    content part  = slope in the reference * (mean in A - mean in B)
    breaking part = (slope in A - slope in B) * mean in A
    """
    content, breaking = list(content), list(breaking)
    use = content + breaking
    (ma, na), (mb, nb) = A.means(), B.means()
    sa, sb = A.slopes(use), B.slopes(use)

    def parts(i, j):
        w = na[0] * (nb[0] > 0)
        w = w / w.sum()
        d = w @ (ma[i] - mb[j])
        level = w @ ma[i]
        s = (sb[j] if reference == "B" else sa[i])
        total = d[-1]
        c = s @ d[use]
        extra = [(sa[i][len(content) + k] - sb[j][len(content) + k]) * level[f] for k, f in enumerate(breaking)]
        return np.array([total, c, *extra, total - c - sum(extra)])

    left_a = np.array([parts(i, 0) for i in range(BLOCKS + 1)])
    left_b = np.array([parts(0, j) for j in range(BLOCKS + 1)])
    return [number(left_a[:, k], left_b[:, k]) for k in range(left_a.shape[1])]


def scan(A, B, content, candidates, breaking=()):
    """Slope difference A minus B for every candidate feature, each added alone to content and the features already found."""
    fixed = list(content) + list(breaking)
    rows = []
    for f in candidates:
        if f in fixed:
            continue
        a, b = A.slopes(fixed + [f])[:, -1], B.slopes(fixed + [f])[:, -1]
        rows.append((f, number(a - b[0], a[0] - b), number(a, a[0] + 0 * a), number(b, b[0] + 0 * b)))
    return rows


def find_breaking(A, B, content, candidates, threshold, smallest=0.0002, most=12):
    """Adds the most significant slope difference, one at a time, until none is above the threshold. Returns [(feature, difference, slope A, slope B)]."""
    found = []
    level = A.means()
    weight = level[1][0] / level[1][0].sum()
    mean = weight @ level[0][0]
    while len(found) < most:
        rows = [r for r in scan(A, B, content, candidates, [f[0] for f in found]) if abs(r[1].pull) > threshold and abs(r[1].value * mean[r[0]]) > smallest]
        if not rows:
            break
        found.append(max(rows, key=lambda r: abs(r[1].pull)))
    return found
