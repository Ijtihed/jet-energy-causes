"""Plants one fault in public jets, so that you can test an AI (or a person).

python try_it/plant.py surprise     a hidden fault, or none, chosen at random. The answer goes to try_it/answer.txt, encoded so that nobody reads it by accident
python try_it/plant.py mine         your own fault: edit the function mine() below
python try_it/plant.py answer       shows the answer

Whoever looks for the fault gets try_it/pair and must not open this file or answer.txt.
"""
import base64
import os
import shutil
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
E = ("charged", "neutral", "photon", "electron", "muon")
rng = np.random.default_rng()


def mine(j, p):
    """j: one value per jet. p: one value per generated particle, p['jet'] is the row of its jet. Change them as you like and return a sentence that says what you did.

    This example removes a third of the photon energy at 0 < eta < 0.4.
    """
    here = (j["reco_eta"] > 0) & (j["reco_eta"] < 0.4)
    energy(j, "photon", np.where(here, 0.67, 1.0))
    return "A third of the photon energy is lost at 0 < eta < 0.4."


def energy(j, kind, factor):
    """Multiplies one kind of reconstructed energy and moves the jet momentum with it."""
    old = sum(j["reco_e_" + k] for k in E)
    j["reco_e_" + kind] = (j["reco_e_" + kind] * factor).astype("f4")
    j["reco_pt"] = (j["reco_pt"] * sum(j["reco_e_" + k] for k in E) / old).astype("f4")


def move(j, new, kind=None):
    """Gives the jets a new reconstructed momentum and moves the raw energies with it, so that the fault does not show up as one column against another.
    kind: the energy that takes the change, the rest goes to the charged one. None: all energies by the same factor."""
    f, old = new / j["reco_pt"], sum(j["reco_e_" + k] for k in E)
    if kind is None:
        for k in E:
            j["reco_e_" + k] = (j["reco_e_" + k] * f).astype("f4")
    else:
        change = (f - 1) * old
        first = np.maximum(j["reco_e_" + kind] + change, 0) - j["reco_e_" + kind]
        j["reco_e_" + kind] = (j["reco_e_" + kind] + first).astype("f4")
        j["reco_e_charged"] = np.maximum(j["reco_e_charged"] + change - first, 0).astype("f4")
    j["reco_pt"] = new.astype("f4")


def share(j, p, ids, far=0.0, final=False):
    """Momentum share per jet of some species. Decayed particles: only those made beyond `far` cm."""
    m = np.isin(p["id"], ids) & (p["final"] == final) & (p["r"] >= far if not final else True)
    return np.bincount(p["jet"][m], p["share"][m], len(j["gen_pt"]))


def region(j, p):
    phi, width, left = rng.uniform(-3, 2.4), rng.uniform(0.3, 0.6), rng.uniform(0.2, 0.6)
    kind, side = rng.choice(["photon", "neutral"]), rng.choice([-1, 1])
    here = (j["gen_phi"] > phi) & (j["gen_phi"] < phi + width) & (j["reco_eta"] * side > 0)
    energy(j, kind, np.where(here, left, 1.0))
    return f"Only {left:.0%} of the {kind} energy is kept at {phi:.2f} < phi < {phi + width:.2f}, eta {'above' if side > 0 else 'below'} 0."


def offset(j, p):
    x = rng.choice([-1, 1]) * rng.uniform(0.4, 0.9)
    move(j, j["reco_pt"] + x)
    return f"Every jet has {x:+.2f} GeV of reconstructed momentum, whatever its momentum."


def stretch(j, p):
    n = len(j["gen_pt"])
    lo, size, f = rng.uniform(0.1, 0.7), rng.uniform(0.1, 0.25), rng.choice([0.96, 0.97, 1.03, 1.04])
    row = np.arange(n) / n
    move(j, np.where((row > lo) & (row < lo + size), j["reco_pt"] * f, j["reco_pt"]))
    return f"One stretch of the file, from {lo:.0%} to {lo + size:.0%}, has its reconstructed momentum multiplied by {f}."


def far_decays(j, p):
    name, ids, size = [("neutral kaons", (311,), 0.6), ("charm hadrons", (411, 421, 431, 4122), 0.08)][rng.integers(2)]
    far, f = rng.uniform(0.5, 2.0), rng.choice([-1, 1]) * size
    move(j, np.maximum(j["reco_pt"] + f * share(j, p, ids, far) * j["gen_pt"], 1), "neutral")
    return f"{'Extra' if f > 0 else 'Missing'} energy, {abs(f):.0%} of the momentum of {name} made beyond {far:.1f} cm from the beam."


def species(j, p):
    name, ids = [("protons", (2212,)), ("charged kaons", (321,)), ("K0_L", (130,))][rng.integers(3)]
    f = rng.choice([-0.25, 0.25])
    move(j, np.maximum(j["reco_pt"] + f * share(j, p, ids, final=True) * j["gen_pt"], 1), "neutral" if name == "K0_L" else "charged")
    return f"The response to {name} is {f:+.0%} of their momentum."


def smear(j, p):
    s = rng.uniform(0.06, 0.1)
    move(j, j["reco_pt"] * rng.normal(1, s, len(j["reco_pt"])))
    return f"No shift: the reconstructed momentum is smeared by {s:.1%}."


def nothing(j, p):
    return "Nothing. Both samples are random halves of the same jets."


def halves():
    with np.load(os.path.join(HERE, "jets.npz")) as f:
        j, p = ({k[len(s):]: f[k] for k in f.files if k.startswith(s)} for s in ("jet.", "particle."))
    p["jet"], p["share"], p["distance"], p["r"] = p["jet"].astype("i8"), p["share"].astype("f4"), p["distance"].astype("f4"), p["r"].astype("f4")
    side = rng.permutation(len(j["gen_pt"])) % 2 == 0
    for m in (side, ~side):
        keep, row = m[p["jet"]], np.cumsum(m) - 1
        q = {k: v[keep] for k, v in p.items()}
        q["jet"] = row[q["jet"]]
        h = {k: v[m] for k, v in j.items()}
        h["event"] = np.arange(m.sum())
        yield h, q


def main(what):
    answer = os.path.join(HERE, "answer.txt")
    if what == "answer":
        return print(base64.b64decode(open(answer).read()).decode())
    a, b = halves()
    text = mine(*a) if what == "mine" else [region, offset, stretch, far_decays, species, smear, nothing][rng.integers(7)](*a)
    for name, (j, p) in (("a", a), ("b", b)):
        folder = os.path.join(HERE, "pair", name)
        os.makedirs(folder, exist_ok=True)
        np.savez_compressed(os.path.join(folder, "0000_0000000.npz"), events=len(j["gen_pt"]), **{"jet." + k: v for k, v in j.items()}, **{"particle." + k: v for k, v in p.items()})
    open(answer, "w").write(base64.b64encode(text.encode()).decode())
    shutil.copy(os.path.join(HERE, "PROMPT.md"), os.path.join(HERE, "pair", "PROMPT.md"))
    print("Written: try_it/pair/a and try_it/pair/b. The answer is in try_it/answer.txt (python try_it/plant.py answer).")


if __name__ == "__main__":
    if sys.argv[1:] not in (["surprise"], ["mine"], ["answer"]):
        raise SystemExit(__doc__)
    main(sys.argv[1])
