"""One row per jet for the public demo: coord/k5b -> demo/tables/thesis.npz. The event number is only a label that keeps jets of one event together."""
import glob, numpy as np
out = {}
for name, rec in (("herwig", "63100"), ("pythia", "63104")):
    fl = [f for f in sorted(glob.glob(f"coord/k5b/{rec}/*.npz")) if "tmp" not in f]; a = [np.load(f)["r"] for f in fl]; r = np.concatenate(a); ev = np.repeat(np.arange(len(fl)), [len(x) for x in a]) * 10**8 + r[:, 0]
    out |= {name + "_event": np.unique(ev, return_inverse=True)[1].astype("i4"), name + "_pt": r[:, 1].astype("f4"), name + "_response": (r[:, 3] / r[:, 1]).astype("f4"), name + "_distance": r[:, 4].astype("f4"), name + "_kaons": r[:, 7].astype("f4"), name + "_others": np.round(r[:, 10] + r[:, 9] - r[:, 7], 7).astype("f4")}      # kaons as in K5; kaons + others = everything handed over twice, each decay chain once
np.savez_compressed("demo/tables/thesis.npz", **out); print({k: len(v) for k, v in out.items()})
