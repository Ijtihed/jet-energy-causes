"""python -m jetscope.compare FOLDER_A FOLDER_B [--flavour 5] [--pt 50 300]      the fixed pipeline: discrepancy, scan, split. No agent."""
import argparse
import json

import numpy as np

from .scan import BLOCKS, Number, Sums, find_breaking, number, split
from .table import NAMES, load, provenance

THRESHOLD = 4.5         # about 1 false alarm in 1000 scans of 100 features if errors are right; checked in calibrate()
GRID = np.r_[0.0, np.geomspace(0.4, 16, 38)]


def locate(a, b, species, fixed):
    """Where does the response to a species start to differ? Tries 'made beyond r0' for all r0 and keeps the most significant one.

    fixed: per sample, the columns already in the fit. Returns r0, the 68% range of r0 over blocks of events, and the slope difference.
    """
    tail = [np.column_stack([t.share((species,), r) for r in GRID]) for t in (a, b)]
    live = [i for i in range(len(GRID)) if min((x[:, i] > 0).sum() for x in tail) >= 150]
    k = fixed[0].shape[1]
    A, B = (Sums(t, np.column_stack([f, x[:, live]])) for t, f, x in zip((a, b), fixed, tail))
    rows = []
    for i in range(len(live)):
        sa, sb = (s.slopes(list(range(k)) + [k + i])[:, -1] for s in (A, B))
        rows.append((sa, sb, number(sa - sb[0], sa[0] - sb)))
    pull = np.array([abs(r[2].pull) for r in rows])
    best = int(pull.argmax())
    left = [int(np.argmax([abs((r[0][j] - r[1][j]) / r[2].error) for r in rows])) for j in range(1, BLOCKS + 1)]     # the same choice with block j left out of both
    x = np.log(np.maximum(GRID[live], 0.1))
    spread = np.sqrt((BLOCKS - 1) / BLOCKS * ((x[left] - x[left].mean()) ** 2).sum())
    step = np.log(GRID[2] / GRID[1])
    e = max(spread, step / 2)
    r0 = GRID[live][best]
    return r0, (r0 * np.exp(-e), r0 * np.exp(e)), rows[best][2], tail[0][:, live[best]], tail[1][:, live[best]]


def analyse(a, b, threshold=THRESHOLD, most=8):
    """Everything the fixed pipeline knows about the pair, as plain numbers."""
    names, extra = provenance(a, b)
    fixed, found = [a.content, b.content], []
    k0 = a.content.shape[1]
    while len(found) < most:
        k = fixed[0].shape[1]
        A, B = (Sums(t, np.column_stack([f, x])) for t, f, x in zip((a, b), fixed, extra))
        hit = find_breaking(A, B, list(range(k)), list(range(k, k + len(names))), threshold, most=1)
        if not hit:
            break
        species = names[hit[0][0] - k][0]
        if species in [f["species"] for f in found]:        # the same species again: keep the bin as it is
            j = hit[0][0] - k
            r0, around, d, xa, xb = names[j][1], (names[j][1], names[j][2]), hit[0][1], extra[0][:, j], extra[1][:, j]
            names, extra = names[:j] + names[j + 1:], [np.delete(x, j, 1) for x in extra]      # a bin counts once (the first benchmark ran without this line)
        else:
            r0, around, d, xa, xb = locate(a, b, species, fixed)
        status = [np.unique(t.particle["status"][(t.particle["id"] == species) & ~t.particle["final"]]).tolist() for t in (a, b)]
        found.append({"species": int(species), "name": NAMES.get(species, str(species)), "beyond_cm": float(r0), "range_cm": [float(v) for v in around], "slope_difference": [d.value, d.error], "status": status, "jets": [int((x > 0).sum()) for x in (xa, xb)]})
        fixed = [np.column_stack([f, x]) for f, x in zip(fixed, (xa, xb))]
    A, B = (Sums(t, f) for t, f in zip((a, b), fixed))
    content, broken = list(range(k0)), list(range(k0, fixed[0].shape[1]))
    show = lambda parts: [[p.value, p.error] for p in parts]
    return {"jets": [len(a), len(b)], "tested": len(names), "plain": show(split(A, B, content)), "found": found, "split": show(split(A, B, content, broken)), "split_reference_a": show(split(A, B, content, broken, reference="A"))}


def text(r):
    pc = lambda x: f"{100 * x[0]:+.2f} +- {100 * x[1]:.2f}"
    out = [f"jets: {r['jets'][0]} and {r['jets'][1]}; {r['tested']} provenance features tested", f"difference of the mean response in %: total {pc(r['plain'][0])} = content {pc(r['plain'][1])} + unexplained {pc(r['plain'][2])}"]
    for f in r["found"]:
        d = Number(*f["slope_difference"])
        out.append(f"  same content, different response: {f['name']} made beyond {f['beyond_cm']:.2f} cm (range {f['range_cm'][0]:.2f} to {f['range_cm'][1]:.2f}): slope difference {d} ({d.pull:.0f} sigma), {f['jets']} jets, status codes {f['status'][0]} and {f['status'][1]}")
    out.append("split in %, slopes of B (slopes of A)")
    labels = ["total", "content"] + [f"{f['name']} beyond {f['beyond_cm']:.2f} cm" for f in r["found"]] + ["unexplained"]
    out += [f"  {n:26s} {pc(p)}   ({100 * q[0]:+.2f})" for n, p, q in zip(labels, r["split"], r["split_reference_a"])]
    out.append("  A part named by species and distance is a suspect, not a cause: a fault and a hidden difference of content look the same here.")
    return "\n".join(out)


def main():
    p = argparse.ArgumentParser()
    p.add_argument("a"), p.add_argument("b"), p.add_argument("--flavour", nargs="*", type=int), p.add_argument("--pt", nargs=2, type=float, default=(50, 1000)), p.add_argument("--out")
    o = p.parse_args()
    result = analyse(*(load(f, o.flavour, o.pt) for f in (o.a, o.b)))
    print(text(result))
    if o.out:
        json.dump(result, open(o.out, "w"), indent=1)


if __name__ == "__main__":
    main()
