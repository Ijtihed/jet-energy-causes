"""All numbers of the flavour table and the momentum steps, as JSON for the figure and the demonstration."""
import json, os
import numpy as np
import r4_result as r
n = {k: r.events(k) for k in ("67840", "67992", "67800")}
share = {"67840": 0.457, "67992": 0.438, "67800": 0.105}
each = {k: r.blocks("tt", k, share[k] / n[k] * 2e5) for k in n}
sets = {"tt": (r.blocks("tt", "68046"), {f: sum(each[k][f] for k in each) for f in (0, 4, 5)}), "mj": (r.blocks("mj", "63116"), r.blocks("mj", "63118"))}
if os.path.exists("answers/r2/hi_63078.npz"):
    sets["hi"] = r.blocks("hi", "63076"), r.blocks("hi", "63078")
out = {}
for s, (H, P) in sets.items():
    np.savez_compressed(f"demo_tables/flavours_{s}.npz", **{f"{a}_{f}": x[f][:, :-3, :-3] for a, x in (("herwig", H), ("pythia", P)) for f in (0, 4, 5)})
    for fl in (5, 4):
        far = [r.K0, r.A1] if (s, fl) == ("tt", 5) else [r.K0]
        for d, terms in (("ten", r.TEN), ("55", r.FULL)):
            for b in (["500-1000", "300-500"] if s == "hi" else ["50-300"] + (["50-70", "70-100", "100-150", "150-300"] if fl == 5 else [])):
                v, e = r.result(H, P, terms, r.BINS[b], (fl, 0, far))
                out[f"{s} {fl} {d} {b}"] = {"flavour": [v[0].tolist(), e[0].tolist()], "light": [v[1].tolist(), e[1].tolist()], "difference": [v[2].tolist(), e[2].tolist()]}
                print(f"{s} {fl} {d:3s} {b:8s} minus light: " + " ".join(f"{q} {v[2, i]:+.2f} +- {e[2, i]:.2f}" for i, q in enumerate(("total", "content", "faults", "rest"))), "| flavour alone:", f"{v[0, 0]:+.2f} +- {e[0, 0]:.2f}", flush=True)
json.dump(out, open("answers/r4_table.json", "w"), indent=1)
