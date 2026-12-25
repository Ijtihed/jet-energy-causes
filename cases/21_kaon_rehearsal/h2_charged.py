"""number of charged particles per jet, for the same jets as h2_explore.py collect: python h2_charged.py SAMPLE"""
import os
import sys

import numpy as np

sys.path.insert(0, "demo"), sys.path.insert(0, "experiments/H2_kaon_design")
import h2_result as A

sample, out = sys.argv[1], []
for path in A.pieces(f"scope/{A.SAMPLES[sample]}"):
    if os.path.exists(f"scope/{A.SAMPLES[sample]}/v0_{os.path.basename(path)}"):
        with np.load(path) as z:
            j, p = {k[4:]: z[k] for k in z.files if k.startswith("jet.")}, {k[9:]: z[k] for k in ("particle.jet", "particle.id", "particle.final", "particle.share")}
        n, y = len(j["event"]), j["reco_pt"] / j["gen_pt"]
        lepton = p["final"] & np.isin(p["id"], (11, 13))
        good = (j["match_distance"] < .2) & (y > .3) & (y < 2) & (j["gen_pt"] > 50) & (j["gen_pt"] < 300) & (np.bincount(p["jet"][lepton], p["share"][lepton], n) < .5) & (j["hadron_flavour"] != 5)
        out.append(np.bincount(p["jet"][p["final"] & np.isin(p["id"], A.CHARGED)], minlength=n)[good])
np.savez(f"answers/h2/charged_{sample}.npz", charged=np.concatenate(out))
print(sample, sum(map(len, out)))
