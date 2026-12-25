"""The hand-over from generator to detector simulation: when is momentum counted twice?

python -m jetscope.handover        checks three descriptions of the same thing against each other and against real CMSSW
python -m jetscope.handover lean   prints formal/JetFormal/Cases.lean, so that Lean checks its own definitions against the same cases

transcription   the loops of Generator::HepMC2G4 and Generator::particleAssignDaughters (CMSSW, SimG4Core/Generators), written down again
                line by line for an event record with status codes, decay points and marks (1000 + status). Left out: fiducial cuts, exotic
                particles, the very forward region.
model           the short recursion that is proved in formal/JetFormal/HandOver.lean
CMSSW           tables/handover_cmssw.json: 40 hand-made decays, nine versions of the real code (cases 2_kaon/RESULT_C1A.md and RESULT_C1C.md)
"""
import itertools
import json
import os
import sys

from .stored import TABLES

CUT = 2.9          # cm, RDecLenCut


# ---- event record: a list of particles in the order of their vertices, parents first ----------------------------------------------------
def record(tree):
    """tree = momentum (final particle) or (status, decays beyond the cut, [daughters]). Returns particles: status, momentum, far, daughters."""
    out = []

    def add(t):
        row = len(out)
        out.append(None)
        if isinstance(t, (int, float)):
            out[row] = {"status": 1, "p": t, "far": False, "daughters": []}
        else:
            status, far, daughters = t
            rows = [add(d) for d in daughters]
            out[row] = {"status": status, "p": sum(out[r]["p"] for r in rows), "far": far, "daughters": rows}
        return row

    add(tree)
    return out


def transcription(tree, final_state=False):
    """Momentum handed to Geant4. final_state is the CMSSW setting FixOfFinalStateRadiation."""
    event, given = record(tree), 0

    def assign_daughters(mother):
        for d in event[mother]["daughters"]:
            check = event[d]["status"] > 3 if final_state else False      # status 23 and a supersymmetric mother: not here
            if (event[d]["status"] == 2 or check) and event[d]["daughters"]:
                assign_daughters(d)
            event[d]["status"] += 1000                                      # "children should only be taken into account once"

    for k in range(len(event)):                                             # all particles, vertex by vertex
        status = event[k]["status"]
        if status == 1:
            given += event[k]["p"]
        elif status == 2 and event[k]["far"]:
            given += event[k]["p"]                                          # the particle itself, with its planned decay
            assign_daughters(k)
    return given


# ---- the model of the proof --------------------------------------------------------------------------------------------------------------
def made(t):
    return t if isinstance(t, (int, float)) else sum(map(made, t[2]))


def given(t, known=(2,)):
    if isinstance(t, (int, float)):
        return t
    status, far, daughters = t
    if status in known and far:
        return sum(map(made, daughters)) + sum(extra(d, known) for d in daughters)
    return sum(given(d, known) for d in daughters)


def extra(t, known=(2,)):
    if isinstance(t, (int, float)):
        return 0
    status, _, daughters = t
    return sum(extra(d, known) for d in daughters) if status in known else sum(given(d, known) for d in daughters)


def copied(t, known=(2,)):
    """The exact formula of the proof (Tree.given_eq): what arrives too much"""
    if isinstance(t, (int, float)):
        return 0
    status, far, daughters = t
    return sum((copied_in_plan if status in known and far else copied)(d, known) for d in daughters)


def copied_in_plan(t, known=(2,)):
    if isinstance(t, (int, float)):
        return 0
    status, _, daughters = t
    return sum(copied_in_plan(d, known) for d in daughters) if status in known else sum(made(d) + copied(d, known) for d in daughters)


def small_trees(depth, width=2):
    """Every decay tree up to this depth, one to `width` daughters, status 2 or 11, near or far. Momenta are powers of two, so a sum names its terms."""
    def shapes(d):
        yield 1
        if d:
            for n in range(1, width + 1):
                for daughters in itertools.product(list(shapes(d - 1)), repeat=n):
                    for status, far in itertools.product((2, 11), (False, True)):
                        yield (status, far, list(daughters))

    def number(t, counter):
        return 2 ** next(counter) if t == 1 else (t[0], t[1], [number(d, counter) for d in t[2]])

    for t in shapes(depth):
        yield number(t, itertools.count())


def handmade(case):
    """The decays of case 2 as trees: B0 to K0 (or K+) and two pions, directly or through a D0."""
    far = case["r"] > CUT
    kaon = 20 if case["child"] == 321 else (case["status"], False, [20])
    if case["kind"] == "K0 at origin":
        return kaon
    if case["kind"] == "through D0":
        return (2, far, [(2, far, [kaon, 5, 7]), 11, 13])
    return (2, far, [kaon, 11, 13])


def check(depth=3):
    n = wrong = 0
    for t in small_trees(depth):
        n += 1
        wrong += transcription(t) != given(t) or transcription(t, True) != given(t, (2, 11)) or given(t, (2, 11)) != made(t) or given(t) != made(t) + copied(t)
    print(f"{n} decay trees: transcription, model and theorems disagree in {wrong}")
    data, cells, bad = json.load(open(os.path.join(TABLES, "handover_cmssw.json"))), 0, 0
    for case in data["cases"]:
        for version, ratio in case["measured"].items():
            tree, on = handmade(case), data["versions"][version] == "repaired"
            kaons = 1 + (given(tree, (2, 11) if on else (2,)) - made(tree)) / 20      # every copy in these decays is the kaon
            cells, bad = cells + 1, bad + (abs(kaons - ratio) > 0.02)
    print(f"{cells} outcomes of real CMSSW ({len(data['versions'])} versions of the code): model wrong in {bad}")
    return wrong + bad


def lean():
    """The definitions of the proof, evaluated by Lean on all 361 trees of depth two and on the hand-made decays."""
    flag = lambda x: "true" if x else "false"

    def term(t):
        if isinstance(t, (int, float)):
            return f".final {t}"
        forest = ".nil"
        for d in reversed(t[2]):
            forest = f"(.cons ({term(d)}) {forest})"
        return f".decayed {flag(t[0] == 2)} {flag(t[1])} {forest}"

    print("import JetFormal.HandOver\n/-! Written by `python -m jetscope.handover lean`. The build fails if one line is wrong. -/\nnamespace JetFormal.HandOver")
    print("\n/-- Every decay tree of depth two: tree, momentum handed over by the transcription of the CMSSW loops, momentum made. -/\ndef small : List (Tree × ℚ × ℚ) := [")
    print(",\n".join(f"  ({term(t)}, {transcription(t)}, {made(t)})" for t in small_trees(2)) + "]")
    print("#guard small.length == 361\n#guard small.all fun c => c.1.given == c.2.1 && c.1.made == c.2.2")
    data = json.load(open(os.path.join(TABLES, "handover_cmssw.json")))
    released = [v for v, kind in data["versions"].items() if kind == "as released"]
    print("\n/-- Real CMSSW, as released: tree, how often the kaon entered the detector simulation (the same in " + f"{len(released)} versions). -/\ndef cmssw : List (Tree × ℚ) := [")
    rows = []
    for case in data["cases"]:
        seen = {round(case["measured"][v]) for v in released}
        assert len(seen) == 1
        rows.append(f"  ({term(handmade(case))}, {seen.pop()})")
    print(",\n".join(rows) + "]\n#guard cmssw.length == 40\n#guard cmssw.all fun c => c.1.given == c.1.made + 20 * (c.2 - 1)\n\nend JetFormal.HandOver")


if __name__ == "__main__":
    if sys.argv[1:] == ["lean"]:
        raise SystemExit(lean())
    raise SystemExit(int(check() > 0))
