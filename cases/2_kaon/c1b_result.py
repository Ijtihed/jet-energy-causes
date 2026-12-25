"""C1b verdict by the rule in PREREG.md. c1b_result.py OFF.json ON.json [dry]   dry: made-up responses, to test this script before the real ones are read"""
import json, sys, numpy as np
hard = lambda e: "L%d-%d" % ((e[1] - 5000) // 100, e[2]) if 5100 <= e[1] < 7000 else "g%d-%d" % (e[1], e[2])      # the MadGraph event: the showers of one input file share it (PREREG.md amendment 2)
rng = np.random.default_rng(3); A, B = (json.load(open(f)) for f in sys.argv[1:3]); key = lambda j: (*j["ev"], round(j["pt"], 3), round(j["eta"], 4)); b = {key(j): j for j in B}
P = [(j, b[key(j)]) for j in A if key(j) in b]; print("generator jets", len(A), len(B), "in both", len(P)); P = [(j, k) for j, k in P if j["fl"] in (4, 5)]; lost = [(j["corr"] is None, k["corr"] is None) for j, k in P]; print("b and c jets", len(P), "no reconstructed partner off / on", sum(x for x, _ in lost), sum(y for _, y in lost)); P = [(j, k) for j, k in P if j["corr"] and k["corr"]]
x = np.array([j["x_out"] for j, _ in P]); g = np.array([j["pt"] for j, _ in P]); ev = np.unique([hard(j["ev"]) for j, _ in P], return_inverse=True)[1]; other = np.array([j["x_in"] for j, _ in P]); fl = np.array([j["fl"] for j, _ in P])
def verdict(ro, rn, tag):
    D = ro - rn; n = ev.max() + 1; aff = x >= 0.05; none = x == 0
    fit = lambda y, i: np.linalg.lstsq(np.c_[np.ones(len(i)), x[i]], y[i], rcond=None)[0][1]
    order = np.argsort(ev, kind="stable"); st = np.searchsorted(ev[order], np.arange(n + 1)); T = []
    for _ in range(1000):
        i = np.concatenate([order[st[k]:st[k + 1]] for k in rng.integers(0, n, n)]); T.append((fit(D, i), D[i][none[i]].mean(), fit(ro, i), fit(rn, i), D[i][aff[i]].mean()))
    al = np.arange(len(x)); v = np.array([fit(D, al), D[none].mean(), fit(ro, al), fit(rn, al), D[aff].mean()]); s = np.std(T, axis=0)
    print(f"\n[{tag}] jets {len(x)}, affected (x_out >= 0.05) {aff.sum()}, without a far K0 {none.sum()}, events {n}")
    for q, a, c in zip(("slope of Delta against x_out", "mean Delta, jets without a far K0", "slope, setting off", "slope, setting on", "mean Delta, affected jets"), v, s): print(f"  {q:36s} {a:+.4f} +- {c:.4f}")
    ok = 0.7 <= v[0] <= 1.1 and v[0] > 5 * s[0] and abs(v[1]) < 2 * s[1]; on = abs(v[3] + 0.07) < 0.2
    r = "TOO FEW JETS" if aff.sum() < 200 else "CAUSAL" if ok else "NOT THE CAUSE" if v[0] < 0.2 and s[0] < 0.1 else "UNCLEAR"; print("  slope with the setting on within 0.2 of -0.07:", "yes" if on else "no"); print("  VERDICT:", r); return r, on
if len(sys.argv) > 3:
    noise = lambda: rng.normal(0, 0.09, len(x)); base = 1 - 0.07 * x; r = [verdict(base + s * x + noise(), base + noise(), t) for s, t in ((0.92, "dry: second copy present"), (0.0, "dry: no effect"), (0.4, "dry: partial effect"))]; e = verdict(base + 0.92 * x + 0.03 + noise(), base + noise(), "dry: second copy plus a shift of all jets"); print("\nDRY RUN", "PASSED" if [q[0] for q in r] == ["CAUSAL", "NOT THE CAUSE", "UNCLEAR"] and e[0] == "UNCLEAR" else "CHECK")
else: verdict(np.array([j["corr"] for j, _ in P]) / g, np.array([k["corr"] for _, k in P]) / g, "same Herwig 7 events, official setting off against on")
