# python lep3.py OUT.json GEN.root ...      kaons and protons in quark and gluon jets of three-jet events at the Z. Rules in PREREG.md
import sys, json, math, numpy as np, ROOT
ROOT.gROOT.SetBatch(True)
from DataFormats.FWLite import Events, Handle
G = Handle("std::vector<reco::GenParticle>")
WEAK = {511, 521, 531, 541, 5122, 5132, 5232, 5332, 411, 421, 431, 4122, 4132, 4232, 4332}


def durham(p):
    """three jets at y_cut = 0.015 (E scheme), or None. Returns list of index lists and momenta."""
    s = p[:, 3].sum() ** 2; sets = [[i] for i in range(len(p))]; p = p.copy(); cut = 0.015 * s
    u = p[:, :3] / np.maximum(np.linalg.norm(p[:, :3], axis=1), 1e-12)[:, None]
    d = 2 * np.minimum.outer(p[:, 3] ** 2, p[:, 3] ** 2) * (1 - u.dot(u.T)); np.fill_diagonal(d, np.inf); alive = np.ones(len(p), bool); n = len(p)
    while n > 2:
        k = int(d.argmin()); i, j = divmod(k, len(p))
        if d[i, j] > cut: break
        p[i] += p[j]; sets[i] += sets[j]; alive[j] = False; d[j, :] = d[:, j] = np.inf; n -= 1
        u[i] = p[i, :3] / max(np.linalg.norm(p[i, :3]), 1e-12)
        v = 2 * np.minimum(p[:, 3] ** 2, p[i, 3] ** 2) * (1 - u.dot(u[i])); v[~alive] = np.inf; v[i] = np.inf; d[i, :] = d[:, i] = v
    if n != 3: return None
    a = np.where(alive)[0]; a = a[np.argsort(-p[a, 3])]
    return [sets[i] for i in a], p[a], u[a]


ang = lambda a, b: math.degrees(math.acos(max(-1, min(1, float(a.dot(b))))))
rows, n, three = [], 0, 0          # block, kind (0 = jets 2 and 3 of any event, 1 = gluon), charged, pi, K, p
for fn in sys.argv[2:]:
    for ev in Events(fn):
        n += 1; ev.getByLabel("genParticles", G); P, ids, H = [], [], []
        for g in G.product():
            a = abs(g.pdgId())
            if g.status() == 1 and a not in (12, 14, 16): P.append((g.px(), g.py(), g.pz(), g.energy())); ids.append((a, g.charge()))
            elif a in WEAK and g.status() != 1: H.append((g.px(), g.py(), g.pz()))
        r = durham(np.array(P))
        if r is None: continue
        sets, q, u = r; three += 1
        t12, t13, t23 = ang(u[0], u[1]), ang(u[0], u[2]), ang(u[1], u[2])
        if t12 + t13 + t23 < 355 or not (135 <= t12 <= 165 and 135 <= t13 <= 165) or min(q[:, 3]) < 5 or min(len(x) for x in sets) < 2: continue
        c = []
        for k in (1, 2):
            i = [ids[m] for m in sets[k]]; c.append([sum(1 for a, z in i if z), sum(1 for a, z in i if a == 211), sum(1 for a, z in i if a == 321), sum(1 for a, z in i if a == 2212)]); rows.append([n % 40, 0] + c[-1])
        if H:
            h = np.array(H); h = h / np.linalg.norm(h, axis=1)[:, None]; near = [min(ang(u[k], x) for x in h) for k in range(3)]
            if min(near[1:]) < 25 and near[0] < 25: rows.append([n % 40, 1] + c[0 if near[1] > near[2] else 1])
json.dump(dict(events=n, three=three, rows=np.array(rows).tolist()), open(sys.argv[1], "w")); print("events %d, three jets %d, Y jets %d, gluon jets %d" % (n, three, sum(r[1] == 0 for r in rows), sum(r[1] for r in rows)))
