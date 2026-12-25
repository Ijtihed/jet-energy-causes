"""python r10_n.py      step 4 (setting N, CMS 2024) and, with the same code, S and V; rules in PREREG.md. Writes demo_tables/settings.npz
Kinds of the LEP counts: 0 jets 2 and 3 of all events, 1 gluon jets, 2 jets 2 and 3 of events without b and c hadrons"""
import glob, json, sys
import numpy as np
import jetscope.table as T
import r4_result as r
from jetscope.scan import BLOCKS, CELLS
from r2_sums import columns
C, out = r.C, {}


def pure(folder):
    t = T.load(folder, [0], (50, 300), only=[]); S = np.zeros((BLOCKS, C, 11))
    np.add.at(S, (t.block, np.digitize(t.pt, CELLS[1:-1])), np.column_stack([np.ones(len(t)), t.content])); return S


def plain(folder, flavour):
    t = T.load(folder, [flavour], (50, 300)); k = np.digitize(t.pt, CELLS[1:-1]); S = np.zeros((BLOCKS, C, 57))
    np.add.at(S, (t.block, k), np.column_stack([np.ones(len(t)), columns(t)[:, :56]])); return S


for g in "TPSVN":
    for p in "GU": out[f"pure_{g}{p}"] = pure(f"scope_r10/{g}{p}")
for g in "TSN":
    out[f"b_{g}"] = plain(f"scope_r7/{g}B", 5); out[f"light_{g}"] = plain(f"scope_r7/{g}Q", 0)
for g, tag in (("T", "Td"), ("P", "Pd"), ("S", "R10Sd"), ("V", "R10Vd"), ("N", "R10Nd")):
    S = np.zeros((40, 3, 5))
    for f in sorted(glob.glob(f"cms/r9/dus{tag}_*.json")):
        a = np.array(json.load(open(f))["rows"]); np.add.at(S, (a[:, 0].astype(int), a[:, 1].astype(int)), np.column_stack([np.ones(len(a)), a[:, 2:]]))
    out[f"lep_{g}"] = S
np.savez_compressed("demo_tables/settings.npz", **out)
print({k: (v.shape, int(v[..., 0].sum())) for k, v in out.items()})
