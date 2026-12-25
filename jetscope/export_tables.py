"""Writes the compact tables of the public demonstration. python export.py PART       parts: tt5 tt4 tt0 mj5 mj4 mj0 b1 data"""
import json, sys
import numpy as np
sys.path[:0] = ["prototype", "experiments/B1_b_baryons", "experiments/S1_kaons_and_response", "experiments/D1_collision_data"]
from jetscope.scan import Sums
from jetscope.table import load
out, part = "demo_tables", sys.argv[1]
SETS = {"tt": ("68046", "67992"), "mj": ("63116", "63118")}
if part[:2] in SETS:
    fl = int(part[2])
    found = [(f["species"], f["beyond_cm"]) for f in json.load(open(f"answers/budget/{part[:2]}_{fl}.json"))["found"]]
    save = {"found": np.array(found, float).reshape(-1, 2)}
    for name, r in zip(("herwig", "pythia"), SETS[part[:2]]):
        t = load(f"scope/{r}", [fl], (50, 300), only=None if found else [])
        extra = [t.share((int(s),), c) for s, c in found]
        g = lambda *n: t.content[:, list(n)].sum(1)
        old = np.column_stack([g(0, 2), g(0, 1, 2, 3, 4, 5), t.content[:, 8]])                    # the three quantities of the withdrawn claim
        two = np.column_stack([g(2, 3, 4), g(0, 1, 5)])                                           # baryons, kaons
        X = np.column_stack([t.content, two, old] + extra)
        save[name] = Sums(t, X).block; save[name + "_jets"] = len(t); save["columns"] = np.array(list(t.content_names) + ["baryons", "kaons", "long-lived neutrals", "baryons+kaons", "number again"] + [f"{int(s)} beyond {c:.2f} cm" for s, c in found])
        if part == "mj0":
            import s1_result
            u = t.select((t.pt > 70)); save[name + "_n"], save[name + "_y"], save[name + "_x"] = s1_result.sums(u); save[name + "_s1"] = Sums(u, u.content).block
    np.savez_compressed(f"{out}/budget_{part}.npz", **save)
if part == "b1":
    import b1_result as b
    save = {}
    for tag, (rh, rp), pt in (("tt", SETS["tt"], [50, 70, 100, 150, 300]), ("mj", SETS["mj"], [70, 100, 150, 300])):
        b.PT = np.array(pt)
        for name, r, copy in (("herwig", rh, .925), ("pythia", rp, 0.0)):
            save[f"{tag}_{name}_n"], save[f"{tag}_{name}_s"] = b.sample(f"scope/{r}", copy, False, np.random.default_rng(7))
    np.savez_compressed(f"{out}/b_baryons.npz", **save)
if part == "data":
    import d1_result as d
    golden, save = json.load(open("data/golden2016.json")), {}
    cuts = {"main": d.SHORT, "far": lambda v: (v["radius"] >= 4) * 1.0, **{f"life{i}": (lambda v, lo=lo, hi=hi: ((v["life"] > lo) & (v["life"] <= hi)) * 1.0) for i, (lo, hi) in enumerate(zip(d.LIFE["K"][:-1], d.LIFE["K"][1:]))}}
    for name in ("data", "pythia", "herwig"):
        s = d.Sample("collide", name, golden)
        for c, f in cuts.items():
            save[f"{name}_{c}"], save[f"{name}_jets"] = d.yields(s, "K", f)
        h = np.histogram(s.v0["K"]["mass"], bins=41, range=(.4976 - .0375, .4976 + .0375), weights=s.v0["K"]["w"]); save[f"{name}_mass"], save["mass_edges"] = h
    np.savez_compressed(f"{out}/collision_data.npz", **save)
print(part, "written", flush=True)
