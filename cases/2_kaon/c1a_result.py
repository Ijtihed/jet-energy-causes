"""Judges C1a by the rule in PREREG.md. python c1a_result.py CASES.json P.json F0.json F1.json R.json"""
import json, sys
import statistics as st
C = json.load(open(sys.argv[1])); D = dict(zip(("P", "F0", "F1", "R"), (json.load(open(f)) for f in sys.argv[2:6]))); bad, seen, N = [], 0, {}
for v, evs in D.items():
    for e in evs:
        c = e["ev"] // 100 - 1; ids = {321} if C[c]["child"] == 321 else {310, 130}; N.setdefault((v, c), []).append((sum(k["p"] for k in e["kaons"] if abs(k["type"]) in ids) / C[c]["p"], e["E"]["EcalHitsEB"] + e["E"]["EcalHitsEE"] + 125 * e["E"]["HcalHits"]))
print("N = momentum of the kaons entering the detector / momentum of the generator kaon (mean; lowest to highest of the repeats), then mean calorimeter energy in GeV"); print(f"{'case':42s}" + "".join(f"{v:>30s}" for v in D))
for c, x in enumerate(C):
    row = f"{x['kind']:13s} r {x['r']:4.1f} cm status {x['status']:2d} {x['child']:4d}  "
    for v in D:
        a = N.get((v, c), []); two = x["child"] != 321 and x["status"] == 11 and x["r"] > 2.9 and v in ("P", "F0"); want = 2.0 if two else 1.0
        if len(a) < 20: bad.append((v, c, "only %d events" % len(a))); row += f"{'missing':>30s}"; continue
        n = [q[0] for q in a]; m = st.mean(n); seen += 1; ok = all(abs(q - want) <= 0.02 for q in n)
        if not ok: bad.append((v, c, round(m, 3), "expected", want))
        row += f"{m:9.3f} ({min(n):.2f},{max(n):.2f}) {st.mean(q[1] for q in a):6.1f}{' ' if ok else '!'}"
    print(row)
ref = [N[("P", c)] for c, x in enumerate(C) if ("P", c) in N and x["child"] != 321 and x["status"] == 11 and x["r"] > 2.9]
print("cells judged", seen, "of", 4 * len(C)); print("deviations:", bad if bad else "none")
print("VERDICT:", "INCOMPLETE" if seen < 4 * len(C) else "VERIFIED" if not bad else "REFUTED" if ref and all(abs(st.mean(q[0] for q in a) - 1) < 0.02 for a in ref) else "MIXED, explain every deviation before using it")
