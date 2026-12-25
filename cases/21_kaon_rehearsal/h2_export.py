"""Sums of the third and fourth design for the demonstration: python h2_export.py  -> demo/tables/kaon_rehearsal.npz (read by jetscope/kaons.py)"""
import json
import sys

import numpy as np

sys.path.insert(0, "demo"), sys.path.insert(0, "experiments/H2_kaon_design")
import h2_fourth
import h2_third
from h2_result import OUT
from jetscope import table as T

out = {"opposite_z": np.array(json.load(open(f"{OUT}/strange_share.json"))["counts"])[1:3].sum(0)[[0, 1, 5, 2]]}
for name, m in (("soft", h2_third), ("hard", h2_fourth)):
    for s in ("mj", "tt"):
        for p in m.PROGRAMS:
            d = m.Sample(f"{s}_{p}")
            out[f"{name}_{s}_{p}"], out[f"{name}_count_{s}_{p}"] = d.sums(), d.counts()
            out[f"{name}_wrong_{s}_{p}"] = np.stack([d.sums(i).sum(0) for i in range(1, 6)])
            if s == "tt":
                y = d.per_jet(m.eff(out[f"{name}_count_mj_{p}"].sum(0)))
                out[f"{name}_spread_{p}"] = np.array([[(d.kind == k).sum(), y[d.kind == k].sum(), (y[d.kind == k] ** 2).sum()] for k in m.KINDS])
for g in "TSNP":
    for q in "GU":
        t = T.load(f"scope_r10/{g}{q}", [0], (100, 200), only=[130, 310])
        j = t.particle["jet"]
        k = t.particle["share"] * t.pt[j]
        x = [np.bincount(j[c], t.particle["share"][c], len(t)) * 50 for c in ((k > 1) & (k < 20), k >= 20, k > 0)]
        s = np.zeros((40, 4))
        np.add.at(s, t.block, np.column_stack([np.ones(len(t))] + x))
        out[f"pure_{g}{q}"] = s
np.savez_compressed("demo/tables/kaon_rehearsal.npz", **out)
print({k: v.shape for k, v in out.items()})
