"""compact tables for the demonstration: gluon and quark sums (R6), pure jets (R8), LEP three-jet counts (R9)"""
import glob, json
import numpy as np
import jetscope.table as T
from jetscope.scan import BLOCKS, CELLS
o = "demo_tables/"
d = {}
for s, r in (("herwig", "63116"), ("pythia", "63118")):
    with np.load(f"answers/r6_{r}.npz") as f: d.update({f"{s}_{k}": f[n][:, :-3, :-3] for k, n in ((21, "g"), (1, "q"))})
np.savez_compressed(o + "flavours_gl.npz", **d)
p = {}
for g in "TMP":
    for q in "GU":
        t = T.load(f"scope_r8/{g}{q}", [0], (50, 300), only=[]); S = np.zeros((BLOCKS, len(CELLS) - 1, 11))
        np.add.at(S, (t.block, np.digitize(t.pt, CELLS[1:-1])), np.column_stack([np.ones(len(t)), t.content])); p[g + q] = S
np.savez_compressed(o + "pure_jets.npz", **p)
l = {}
for n, tag in (("herwig", "Td"), ("pythia", "Pd")):
    S = np.zeros((40, 2, 5))
    for f in sorted(glob.glob(f"cms/r9/{tag}_*.json")):
        a = np.array(json.load(open(f))["rows"]); np.add.at(S, (a[:, 0], a[:, 1]), np.column_stack([np.ones(len(a)), a[:, 2:]]))
    l[n] = S
np.savez_compressed(o + "lep_three_jet.npz", **l)
print({k: v.shape for x in (d, p, l) for k, v in x.items()})
