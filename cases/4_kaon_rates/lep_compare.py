# compares out.yoda of the settings with the measured values shipped with Rivet. Runs in the CMS software area.
import os, sys, re, glob, yoda, subprocess, json, math
SEED = sys.argv[1]; S = sys.argv[2:]
pts_of = lambda s: s.points if not callable(s.points) else s.points()
dirs = [p for p in os.environ.get("RIVET_REF_PATH", "").split(":") + os.environ.get("RIVET_DATA_PATH", "").split(":") + [subprocess.check_output(["rivet-config", "--datadir"]).decode().strip()] if p]
def ref(name):
    for d in dirs:
        for p in (d + "/" + name + ".yoda", d + "/" + name + ".yoda.gz"):
            if os.path.exists(p): return yoda.read(p), p.replace(".yoda.gz", "").replace(".yoda", "") + ".plot"
sim = {s: yoda.read("lep/%s_%s/out.yoda" % (s, SEED)) for s in S}
names = sorted({k.split("/")[1] for k in sim[S[0]] if not k.startswith(("/RAW", "/_"))})
out = {}
for a in names:
    r = ref(a)
    if not r: print("no reference for", a); continue
    R, plot = r; title = {}
    if os.path.exists(plot):
        for m in re.finditer(r"BEGIN PLOT (\S+)(.*?)END PLOT", open(plot).read(), re.S):
            t = re.search(r"Title=(.*)", m.group(2)); title[m.group(1)] = t.group(1) if t else ""
    tot = {s: [0.0, 0] for s in S}
    for k in sorted(sim[S[0]]):
        if not k.startswith("/" + a + "/") or "/REF" + k not in R: continue
        ro = R["/REF" + k]; ro = ro if str(ro.type).startswith("Scatter") else ro.mkScatter(); row = {}
        for s in S:
            so = sim[s][k]; so = so if str(so.type).startswith("Scatter") else so.mkScatter()
            chi, n, pts = 0.0, 0, []
            for p in pts_of(ro):
                q = [x for x in pts_of(so) if abs(x.x - p.x) < 1e-6 * max(1, abs(p.x))]
                if not q or p.y == 0: continue
                q = q[0]; e = math.sqrt(max(p.yErrs) ** 2 + max(q.yErrs) ** 2)
                if e > 0 and q.y > 0: chi += ((q.y - p.y) / e) ** 2; n += 1; pts.append((p.x, p.y, max(p.yErrs), q.y, max(q.yErrs)))
            row[s] = (chi, n, pts); tot[s][0] += chi; tot[s][1] += n
        if a.startswith("PDG") and row[S[0]][2]:
            m = row[S[0]][2][-1]; t = title.get(k, k); print("%-46s measured %.4f +- %.4f | " % (t[:46], m[1], m[2]) + "  ".join("%s %.4f (%.2f)" % (s, row[s][2][-1][3], row[s][2][-1][3] / m[1]) for s in S if row[s][2]))
        elif row[S[0]][1]: out.setdefault(a, []).append((k.split("/")[-1], title.get(k, "")[:60], {s: round(row[s][0] / max(row[s][1], 1), 2) for s in S}))
    print("== %s chi2/n: " % a + "  ".join("%s %.1f/%d" % (s, tot[s][0], tot[s][1]) for s in S))
for a, rows in out.items():
    print(a)
    for r in rows: print("   ", r[0], r[1], r[2])
