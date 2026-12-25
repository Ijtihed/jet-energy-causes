"""Merges the picks and answers the question of the PREREG: 0.13 / sqrt(sum P^2) from the content of the selected jets, before any simulation"""
import json, math
out, read, jets = [], 0, 0
for s in (1, 2, 3):
    d = json.load(open("h5/pick_%d.json" % s)); out += d["picked"]; read += d["read"]; jets += d["jets"]; print(s, d["read"], d["jets"], [round(m, 4) for m in d["mean"]])
err = lambda n: [.13 / math.sqrt(sum((a * x[i] + b * x[i + 1]) ** 2 for e in out[:n] for x in e["x"])) for a, b, i in ((.292, .236, 0), (.337, .219, 2))]
n = 480 if max(err(480)) <= .15 else 720
print("picked", len(out), "of", read, "events,", jets, "jets; expected error of A with 480 events: K %.3f, N %.3f -> %d events (%s)" % (*err(480), n, " ".join("%.3f" % e for e in err(n)))); assert len(out) >= n
json.dump(dict(read=read, jets=jets, picked=out[:n]), open("h5/pick.json", "w"))
