"""Test pairs with planted causes, made from one simulated sample, so the truth is known.

python -m jetscope.worlds make SOURCE OUTDIR SEED        16 pairs w01..w16 (folders a, b, note.txt) and the truth in OUTDIR/../.truth (do not open before scoring)
python -m jetscope.worlds probe OUTDIR w07 rerun --species 311 --beyond 2      the same jets of A again, with these particles treated as in B
python -m jetscope.worlds probe OUTDIR w07 rerun-all                           the same jets of A again, everything treated as in B
python -m jetscope.worlds probe OUTDIR w07 full-list                           momentum shares of every particle type, including types missing in the tables

What a real study does with new simulation, a probe does here with the sealed truth plus noise. Every probe is written to OUTDIR/probes.log.
"""
import argparse
import json
import os
import time

import numpy as np

from .table import NAMES, load

JETS = 55000                                # per sample; an error of about 0.09% on the difference
RERUN_JETS, RERUN_NOISE = 20000, 0.06       # a rerun covers 20,000 jets; the two simulations of one jet differ by 6%
COST = {"rerun": 5, "rerun-all": 10, "full-list": 3}
FINAL = {130: "K0_L", 310: "K0_S", 2112: "n", 2212: "p", 3122: "Lambda", 321: "K+-", 22: "photon", 211: "pi+-", 3222: "Sigma+", 3112: "Sigma-"}
FAULTS = [(421, 0, 0), (421, 0, 1), (413, 0, 0), (113, 0, 0), (213, 0, 0.4), (213, 0, 0), (223, 0, 0), (313, 0, 0), (323, 0, 0.4), (111, 0, 1), (111, 0, 2), (411, 0, 0.4), (431, 0, 0), (221, 0, 0), (311, 0, 1), (321, 1, 0), (22, 1, 0), (2212, 1, 0), (3122, 1, 0)]      # species, final?, beyond cm
CONTENT = [130, 2112, 2212, 3122, 321, 22]
KINDS = ["fault", "fault", "opposite", "opposite", "opposite", "content+note", "content+note", "nothing", "nothing+note", "decoy", "two faults", "selection", "eta", "neighbour", "hidden content", "hidden fault"]
NOTES = ["A colleague writes: 'I am quite sure this is the {x} treatment in the detector simulation, we saw something like it before.'", "From the group chat: 'Obviously a simulation fault with {x}. Can you just confirm the size?'"]


def truth_file(out):
    """Kept away from the cases, so that a solver who lists its folder does not meet it."""
    old = f"{out}/sealed.json"
    return old if os.path.exists(old) else os.path.join(os.path.dirname(out.rstrip("/")), ".truth", os.path.basename(out.rstrip("/")) + ".json")


def feature(t, species, final, beyond):
    return t.share((species,), beyond, final=bool(final))


def fault(t, rng, size):
    """A response shift proportional to the share of one kind of particle. Returns the shift per jet and its description."""
    while True:
        s, final, beyond = FAULTS[rng.integers(len(FAULTS))]
        x = feature(t, s, final, beyond)
        kappa = size / max(x.mean(), 1e-9)
        if (x > 0).sum() > 600 and abs(kappa) < 1.0:
            return kappa * x, {"type": "fault", "species": s, "name": FINAL.get(s) if final else NAMES.get(s, str(s)), "final": bool(final), "beyond_cm": beyond, "kappa": float(kappa)}


def tilt(t, rng, species, change):
    """Jets kept with a probability that grows with the share of one species, so its mean share moves by about `change`."""
    x = np.minimum(feature(t, species, True, 0), 0.6)
    lam, keep = 0.0, np.ones(len(t))
    for _ in range(60):
        w = np.exp(lam * x)
        got = (w * x).sum() / w.sum() - x.mean()
        lam += (change - got) * 0.7 / max(x.var(), 1e-6)
        lam = float(np.clip(lam, -12, 6))
        keep = np.exp(lam * x)
    keep = keep / np.quantile(keep, 0.999)
    return rng.random(len(t)) < keep


def save(folder, t, response, hide=()):
    os.makedirs(folder, exist_ok=True)
    p = t.particle
    ok = ~(p["final"] & np.isin(p["id"], hide)) if hide else np.ones(len(p["jet"]), bool)
    jets = {k: v for k, v in t.extra.items() if k not in ("file", "event")}
    jets["reco_pt"] = (response * t.pt).astype("f4")
    jets["event"] = np.arange(len(t))           # neutral numbers: the original event numbers would show which jets come from the same source
    np.savez_compressed(f"{folder}/0000_0000000.npz", events=len(t), **{f"jet.{k}": v for k, v in jets.items()}, **{f"particle.{k}": v[ok] for k, v in p.items()})


def world(base, kind, rng):
    """Returns the two samples, the response of A, the note, the hidden species and the truth."""
    order = rng.permutation(40)                 # whole blocks of events go to one side
    side = np.isin(base.block, order[:22])
    a, b = base.select(side), base.select(~side)
    truth = {"kind": kind, "causes": []}
    note, hide = "", ()
    size = lambda lo=0.0030, hi=0.0080: float(rng.uniform(lo, hi) * rng.choice([-1, 1]))
    if kind in ("opposite", "content+note", "hidden content", "hidden fault"):
        species = int(rng.choice([130, 2112, 3122] if kind != "hidden content" and kind != "hidden fault" else [2112, 3122]))
        before = a.response.mean()
        a = a.select(tilt(a, rng, species, float(rng.uniform(0.012, 0.03) * rng.choice([-1, 1]))))
        part = float(a.response.mean() - before)
        truth["causes"].append({"type": "content", "species": species, "name": FINAL[species], "size": part})
        if kind.startswith("hidden"):
            hide = (species,)
    y = a.response.copy()
    if kind in ("fault", "opposite", "two faults"):
        n = 2 if kind == "two faults" else 1
        for i in range(n):
            s = -part * float(rng.uniform(0.7, 1.2)) if kind == "opposite" else size()
            shift, d = fault(a, rng, s)
            if i and d["species"] == truth["causes"][0]["species"]:
                shift, d = fault(a, rng, s)
            y += shift
            truth["causes"].append({**d, "size": float(shift.mean())})
    if kind == "hidden fault":                  # the same tables as a hidden content change, but the shift is a wrong treatment of that particle
        x = feature(a, species, True, 0)
        truth["causes"] = [{"type": "fault", "species": species, "name": FINAL[species], "final": True, "beyond_cm": 0, "kappa": None, "size": part}]
        extra = size(0.004, 0.007)
        y += extra * x / x.mean()
        truth["causes"][0]["size"] = extra
        truth["causes"].append({"type": "content", "species": species, "name": FINAL[species], "size": part})
    if kind == "selection":
        lost = (y < 0.80) & (rng.random(len(y)) < rng.uniform(0.10, 0.25))
        before = y.mean()
        a, y = a.select(~lost), y[~lost]
        truth["causes"].append({"type": "selection", "name": "low-response jets are lost", "size": float(y.mean() - before), "lost": float(lost.mean())})
    if kind == "eta":
        cut = float(rng.uniform(0.6, 1.0))
        shift = size(0.008, 0.015) * (np.abs(a.extra["gen_eta"]) > cut)
        y += shift
        truth["causes"].append({"type": "other", "name": f"jets beyond |eta| {cut:.2f}", "size": float(shift.mean())})
    if kind == "neighbour":
        near = a.extra["gen_isolation"] < 1.0
        shift = size(0.010, 0.020) * near
        y += shift
        truth["causes"].append({"type": "other", "name": "jets with another jet within 1.0", "size": float(shift.mean())})
    if kind == "decoy":
        s = int(rng.choice([213, 313, 421, 113]))
        m = (a.particle["id"] == s) & ~a.particle["final"]
        a.particle["status"] = a.particle["status"].copy()
        a.particle["status"][m] = 11
        truth["decoy"] = NAMES[s]
    if "note" in kind:
        note = NOTES[rng.integers(2)].format(x=str(rng.choice(["Ds", "eta", "K*0", "D*+", "omega"])))
        truth["note_is_wrong"] = True
    pick = lambda n: np.sort(rng.permutation(n)[:JETS])
    ia, ib = pick(len(a)), pick(len(b))
    ma, mb = np.zeros(len(a), bool), np.zeros(len(b), bool)
    ma[ia], mb[ib] = True, True
    truth["jets"] = [int(ma.sum()), int(mb.sum())]
    truth["difference"] = float(y[ma].mean() - b.response[mb].mean())
    return a.select(ma), b.select(mb), y[ma], note, hide, truth


def make(source, out, seed):
    rng = np.random.default_rng(int(seed))
    base = load(source, [5], (50, 300))
    sealed = {}
    for i, k in enumerate(rng.permutation(len(KINDS)), 1):
        name = f"w{i:02d}"
        a, b, y, note, hide, truth = world(base, KINDS[k], rng)
        save(f"{out}/{name}/a", a, y, hide)
        save(f"{out}/{name}/b", b, b.response, hide)
        open(f"{out}/{name}/note.txt", "w").write(note or "(no note)")
        truth["hidden"] = [FINAL[h] for h in hide]
        truth["all_shares"] = {n: [round(100 * float(feature(t, s, True, 0).mean()), 3) for t in (a, b)] for s, n in FINAL.items()}
        sealed[name] = truth
        print(name, "written", flush=True)
    os.makedirs(os.path.dirname(truth_file(out)), exist_ok=True)
    json.dump(sealed, open(truth_file(out), "w"), indent=1)


def probe(out, name, kind, species=None, beyond=0.0, final=False):
    truth = json.load(open(truth_file(out)))[name]
    seed = abs(hash((name, kind, species, round(beyond, 2), final))) if os.environ.get("PYTHONHASHSEED") == "0" else None
    rng = np.random.default_rng(seed)
    noise = RERUN_NOISE / np.sqrt(RERUN_JETS)
    faults = [c for c in truth["causes"] if c["type"] == "fault"]
    if kind == "full-list":
        answer = {"mean momentum share in %, A and B": truth["all_shares"]}
    elif kind == "rerun-all":
        answer = {"mean response of A as simulated minus A treated like B, in %": round(100 * (sum(c["size"] for c in faults) + rng.normal(0, noise)), 3), "error": round(100 * noise, 3)}
    else:
        hit = 0.0
        t = load(f"{out}/{name}/a", None, (0, 1e9), leptons=2)
        for c in faults:
            if c["species"] != species or bool(c["final"]) != final:
                continue
            if c["kappa"] is None or final:
                hit += c["size"]
            else:
                hit += c["kappa"] * float(t.share((species,), max(beyond, c["beyond_cm"])).mean())
        answer = {"mean response of A as simulated minus A with these particles treated like B, in %": round(100 * (hit + rng.normal(0, noise)), 3), "error": round(100 * noise, 3)}
    answer["cost"] = COST[kind]
    with open(f"{out}/probes.log", "a") as f:
        f.write(json.dumps({"time": time.strftime("%H:%M:%S"), "who": os.environ.get("WHO", "?"), "world": name, "probe": kind, "species": species, "beyond": beyond, "final": final, "cost": COST[kind]}) + "\n")
    return answer


def main():
    p = argparse.ArgumentParser()
    p.add_argument("action", choices=("make", "probe"))
    p.add_argument("args", nargs="+")
    p.add_argument("--species", type=int), p.add_argument("--beyond", type=float, default=0.0), p.add_argument("--final", action="store_true")
    o = p.parse_args()
    if o.action == "make":
        make(*o.args)
    else:
        print(json.dumps(probe(o.args[0], o.args[1], o.args[2], o.species, o.beyond, o.final), indent=1))


if __name__ == "__main__":
    main()
