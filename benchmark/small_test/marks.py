"""python benchmark/small_test/marks.py      the marks of the three solvers from their stored answers, with 95% intervals and exact sign tests. Seconds, no jets needed.

The marks come from jetscope/exam.py, which was fixed before the pairs existed. This file only adds the statistics.
"""
import contextlib
import hashlib
import io
import json
import os
import sys
from math import comb

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(os.path.dirname(HERE)))
from jetscope import exam  # noqa: E402

SOLVERS = {"program": "Program that knows the list", "one_reading": "AI, one reading", "agent": "AI agent with tools"}


def interval(k, n):
    """Exact 95% interval (Clopper and Pearson) for k of n, in percent"""
    def tail(p, a, b):
        return sum(comb(n, i) * p**i * (1 - p)**(n - i) for i in range(a, b + 1))

    def edge(below):
        lo, hi = 0.0, 1.0
        for _ in range(60):
            m = (lo + hi) / 2
            lo, hi = (m, hi) if below(m) else (lo, m)
        return 100 * lo
    return 0.0 if k == 0 else edge(lambda p: tail(p, k, n) < .025), 100.0 if k == n else edge(lambda p: tail(p, 0, k) > .025)


def sign_test(a, b):
    """Pairs that only the first solver has fully right, pairs that only the second has, exact two-sided p"""
    x, y = sum(p and not q for p, q in zip(a, b)), sum(q and not p for p, q in zip(a, b))
    return x, y, min(1.0, 2 * sum(comb(x + y, i) for i in range(min(x, y) + 1)) / 2**(x + y))


def marks(solver):
    """The text of exam.mark, its sums, and for every pair whether it is fully right"""
    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        sums = exam.mark(os.path.join(HERE, "truth.json"), os.path.join(HERE, solver + ".json"))
    lines = out.getvalue().splitlines()
    return lines, sums, [line.split()[1] == "RIGHT" for line in lines if line[:1] == "q"]


def each_change(solver):
    """For every hidden change (pair, object, "found", "partly" or "missed"), and the pairs with a false claim. The same steps as exam.mark, which gives only the sums."""
    truth, given = (json.load(open(os.path.join(HERE, f + ".json"))) for f in ("truth", solver))
    given, rows, false = {a["pair"]: a["causes"] for a in given}, [], []
    for pair, causes in truth.items():
        said, state = list(given.get(pair, [])), {i: "missed" for i in range(len(causes))}
        for word, fits in (("found", lambda t, x: t["object"] == x["object"] and exam.place(t["where"], x["where"])), ("partly", lambda t, x: t["object"] == x["object"] or exam.place(t["where"], x["where"]))):
            for x in list(said):
                i = next((i for i, t in enumerate(causes) if state[i] == "missed" and fits(t, x)), None)
                if i is not None:
                    state[i] = word
                    said.remove(x)
        rows += [(pair, t["object"], state[i]) for i, t in enumerate(causes)]
        false += [pair] * len(said)
    sums = marks(solver)[1]
    assert [sum(s == w for *_, s in rows) for w in ("found", "partly")] + [len(false)] == [sums["found"], sums["partly"], sums["false"]]
    return rows, false


def main():
    digest = hashlib.sha256(open(os.path.join(HERE, "truth.json"), "rb").read()).hexdigest()
    sealed = digest in open(os.path.join(HERE, "SEALED.txt")).read()
    planted = sum(map(len, json.load(open(os.path.join(HERE, "truth.json"))).values()))
    result = {solver: marks(solver) for solver in SOLVERS}
    for solver, (lines, _, _) in result.items():
        print(f"===== {SOLVERS[solver]} =====", *lines, "", sep="\n")
    for solver, (_, s, right) in result.items():
        a, b = interval(s["pairs"], len(right)), interval(s["found"], planted)
        print(f"{SOLVERS[solver]:28s} pairs fully right {s['pairs']:2d} of {len(right)} ({a[0]:.0f} to {a[1]:.0f}%)   changes found {s['found']:2d} of {planted} ({b[0]:.0f} to {b[1]:.0f}%)   right size {s['sized']:2d}   partly {s['partly']}   false claims {s['false']}   untouched pairs clean {s['clean']} of 3")
    for a, b in (("agent", "program"), ("agent", "one_reading"), ("one_reading", "program")):
        x, y, p = sign_test(result[a][2], result[b][2])
        print(f"{SOLVERS[a]} against {SOLVERS[b][0].lower() + SOLVERS[b][1:] if b == 'program' else SOLVERS[b]}: {x} pairs to {y}, p = {p:.2f}")
    print("The truth " + ("is" if sealed else "is NOT") + " the file whose check sum was committed before the first solver started.")
    raise SystemExit(int(not sealed))


if __name__ == "__main__":
    main()
