"""Table of the other hadrons that are handed over twice, for the public demo: per sample, flavour, block and momentum cell the number of jets and the summed momentum share. python copies_table.py
Counted: hadrons (code above 100, not K0) with status 11 made beyond 2.94 cm. rho(770) and K* only when no other such hadron of the jet sits at the same radius, because then they come from its decay."""
import numpy as np
from jetscope.scan import CELLS
from jetscope.table import load
LIGHT, out = (113, 213, 313, 323), {}
def others(t):
    p = t.particle; m = ~p["final"] & (p["status"] == 11) & (p["id"] > 100) & (p["id"] != 311) & (p["r"] >= 2.94); j, i, r, s = (p[k][m] for k in ("jet", "id", "r", "share")); low = np.isin(i, LIGHT); heavy = set(zip(j[~low].tolist(), r[~low].tolist())); keep = np.array([not (a and (x, y) in heavy) for a, x, y in zip(low, j.tolist(), r.tolist())], bool) if len(j) else np.zeros(0, bool)
    return np.bincount(j[keep], s[keep], len(t)), int(m.sum()), int(keep.sum())
for name, rec, pt in (("tt", "68046", (50, 300)), ("mj", "63116", (50, 300)), ("hi", "63076", (300, 1000))):
    for fl in (0, 4, 5):
        t = load(f"scope/{rec}", [fl], pt); x, a, b = others(t); c = np.digitize(t.pt, CELLS[1:-1]); C = len(CELLS) - 1
        out[f"{name}_{fl}"] = np.array([[np.bincount(c[t.block == k], minlength=C), np.bincount(c[t.block == k], x[t.block == k], C)] for k in range(40)]).transpose(0, 2, 1)
        print(name, fl, len(t), "jets, hadrons found", a, "kept", b, "| 92.5 x mean share per cell:", np.round(92.5 * out[f"{name}_{fl}"][:, :, 1].sum(0) / np.maximum(out[f"{name}_{fl}"][:, :, 0].sum(0), 1), 3), flush=True)
for rec, fl in (("63118", 5), ("67992", 5)): t = load(f"scope/{rec}", [fl], (50, 300)); print("Pythia", rec, "such hadrons:", others(t)[1])
np.savez_compressed("demo/tables/copies.npz", **out)
