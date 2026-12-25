"""H4, before anything is simulated: what the table predicts for the swap, and how precise the test can be. python h4_power.py (from the project folder)"""
import json, sys
import numpy as np
sys.path.insert(0, "demo")
from jetscope import causes as c, flavours as f
D = c.load()
names = "K0L K0S n p hyperons K+- photon e,mu number hardest far".split()
print("slopes of the response, Pythia; error from 40 blocks")
for s, k in (("hi", 5), ("hi", 4), ("mj", 5), ("mj", 4), ("gl", 21), ("gl", 1), ("tl", 21), ("tl", 1), ("tt", 5), ("tt", 4)):
    p = D["pythia", s, k][0]; a = p.sum(0); v = c.fit(a); l = np.array([c.fit(a - x) for x in p]); e = np.sqrt(39 / 40 * ((l - l.mean(0)) ** 2).sum(0))
    print(f"{s}_{k:<3d}" + " ".join(f"{n} {x:+.3f}+-{y:.3f}" for n, x, y in list(zip(names, v, e))[:5]))
J, O = (json.load(open(f"cms/c1b/all_{i}.json")) for i in (1, 0))
x = np.array([j["x_out"] + j["x_in"] + j["x_far"] for j in J]); fl = np.array([j["fl"] for j in J]); pt = np.array([j["pt"] for j in J]); ok = np.array([bool(j["corr"]) for j in J])
for k in (0, 4, 5): m = ok & (fl == k); print("flavour", k, "jets", m.sum(), "mean pt", pt[m].mean().round(), "mean share of K0", x[m].mean().round(3), "root of the sum of squares", np.sqrt((x[m] ** 2).sum()).round(2))
key = lambda j: (*j["ev"], round(j["pt"], 3)); o = {key(j): j for j in O if j["corr"]}
d = np.array([o[key(j)]["corr"] / j["pt"] - j["corr"] / j["pt"] for j in J if j["corr"] and key(j) in o and j["x_out"] == 0 and j["x_far"] == 0]); print("two simulations of the same jet, no far kaon:", len(d), "jets, scatter", d.std().round(3), "half width of 68%", (np.percentile(d, 84) - np.percentile(d, 16)) / 2)
