"""Sums of the reference jets for the demonstration: tables/reference.npz, blocks x cells (150-200, 200-300 GeV) x (jets, sum of response)"""
import contextlib, io, sys
import numpy as np
sys.argv = ["r5_result.py", "z"]
with contextlib.redirect_stdout(io.StringIO()):
    import r5_result as r
E = (150, 200, 300)
np.savez_compressed("demo_tables/reference.npz", **{f"{k}_{s}": r.reference(rec, E)[0] for k, s, rec in (("z", "herwig", "35667b"), ("z", "pythia", "35671b"), ("photon", "herwig", "36931"), ("photon", "pythia", "36933"))})
