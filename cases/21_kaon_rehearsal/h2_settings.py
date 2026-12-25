"""Which Herwig settings can be told apart in the range a tracker sees? Jets made from scratch (experiments R8, R10), 100 to 200 GeV, truth only.
T CMS 2016, S one line corrected, N CMS 2024, P Pythia 8 CP5; G gluon jets, U quark jets. K0_L and K0_S together, halved. A calculation, no rule."""
import sys

import numpy as np

sys.path.insert(0, "demo"), sys.path.insert(0, "experiments/H2_kaon_design")
from h2_result import jackknife
from jetscope import table as T

out = {}
for g in "TSNP":
    for p in "GU":
        t = T.load(f"scope_r10/{g}{p}", [0], (100, 200), only=[130, 310])
        j = t.particle["jet"]
        k = t.particle["share"] * t.pt[j]
        x = [np.bincount(j[m], t.particle["share"][m], len(t)) * 50 for m in ((k > 1) & (k < 20), k >= 20, k > 0)]
        s = np.zeros((40, 4))
        np.add.at(s, t.block, np.column_stack([np.ones(len(t))] + x))
        out[g + p] = s
for name, i in (("1 to 20 GeV", 1), ("above 20 GeV", 2), ("all", 3)):
    print(name, "| K in gluon jets, in quark jets (percent of the jet momentum), ratio, difference")
    for g in "TSNP":
        v, e = jackknife(lambda a, b: np.array([a[i] / a[0], b[i] / b[0], (a[i] / a[0]) / (b[i] / b[0]), a[i] / a[0] - b[i] / b[0]]), out[g + "G"], out[g + "U"])
        print(f"  {g} jets {int(out[g + 'G'][:, 0].sum()):6d} {int(out[g + 'U'][:, 0].sum()):6d}  " + "  ".join(f"{a:.3f} +- {b:.3f}" for a, b in zip(v, e)))
