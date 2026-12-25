"""Repair the misplaced matrix-element partons of the Herwig multijet files (found with 17 to 20).
FACT behind it: inside one production job, event p carries LHE record p, but was made from record q(p) with q strictly increasing, about 3.4 p.
Method: a hidden Markov chain per job. State = q; step q -> q' > q with a geometric gap; evidence = ratio of the probability of the parton-to-jet
distance for true pairs (taken from the PYTHIA sample, same row) and for wrong pairs (PYTHIA, other row). Only angles are used, so pT is an independent check.
Control: with a 4th argument "thin" a PYTHIA sample is damaged on purpose in the same way (events dropped, records left in place) and repaired by the
same code, so the share of wrong pairs is measured, and PYTHIA labels go through the same matching as Herwig labels.
Usage: python 21_repair_make.py HWTAG HWRECID PYTAG [thin]  -> data/skim/HWTAGfix/*.parquet (events whose true record is stored, LHEout_* replaced, plus rep_post)"""
import sys, os, glob, json, numpy as np, awkward as ak, importlib.util
from scipy.signal import lfilter
from common import W
sys.argv, av = ["19_relabel.py", "none"], sys.argv; sp = importlib.util.spec_from_file_location("r", f"{W}/scripts/19_relabel.py"); r = importlib.util.module_from_spec(sp); sp.loader.exec_module(r); sys.argv = av
hw, rec, py, thin = av[1], int(av[2]), av[3], len(av) > 4; rng = np.random.default_rng(1); TR = []; ED = np.r_[np.linspace(0, .5, 11), 1, 1.5, 2, 99]; COL = ["LHEout_pt", "LHEout_eta", "LHEout_phi", "LHEout_pdgId", "GenJet_pt", "GenJet_eta", "GenJet_phi"]
a = ak.concatenate([ak.from_parquet(p, columns=COL) for p in sorted(glob.glob(f"{W}/data/skim/{py}/*.parquet"))[:2]]); P, J, n = r.arrays(a); T = np.zeros((5, len(ED) - 1)); F = np.zeros_like(T)
for lo in range(0, min(len(a), 60000), 500):
    i = np.arange(lo, lo + 500); c = np.minimum(r.cost(P, J, np.full(len(n), 9), i, i), 98)
    for m in range(5): k = n[i] == m; T[m] += np.histogram(np.diag(c)[k], ED)[0]; off = ~np.eye(500, dtype=bool); F[m] += np.histogram(c[:, k][off[:, k]], ED)[0]
LR = np.clip((T + .5) / (T + .5).sum(1, keepdims=True) / ((F + .5) / (F + .5).sum(1, keepdims=True)), 0.02, 1e5); LR[0] = 1
print("evidence ratio by number of hard partons (rows 0-4), distance bins", ED.tolist()); print(np.round(LR, 2))
def job(P, J, n, N, eps):
    """posterior[p, q]: probability that event p was made from record q; what is missing to 1 is the chance that the record is not stored"""
    M = min(N, int(0.55 * N) + 30); r_ = 1 - eps; c = np.minimum(r.cost(P, J, np.full(N, 9), np.arange(M), np.arange(N)), 98); e = LR[n[None, :], np.clip(np.digitize(c, ED) - 1, 0, len(ED) - 2)]
    toend = r_**(N - 1 - np.arange(N)); f = np.zeros((M, N)); off = np.zeros(M); s = np.zeros(M); v = eps * r_**np.arange(N); vo = r_**N
    for p in range(M):
        x = v * e[p]; s[p] = x.sum() + vo; f[p] = x / s[p]; off[p] = vo / s[p]; v = eps * lfilter([0, 1], [1, -r_], f[p]); vo = off[p] + (f[p] * toend).sum()
    B = np.ones(N); Bo = 1.; post = np.zeros((M, N))
    for p in range(M - 1, -1, -1):
        z = (f[p] * B).sum() + off[p] * Bo; post[p] = f[p] * B / z
        if p: h = eps * lfilter([0, 1], [1, -r_], (e[p] * B)[::-1])[::-1]; B = (h + toend * Bo) / s[p]; Bo = Bo / s[p]
    return post
os.makedirs(f"{W}/data/skim/{hw}fix", exist_ok=True); fs = sorted(glob.glob(f"{W}/data/skim/{hw}/*.parquet"))[:12 if thin else None]; groups = {}; eps = 0.3; tot = kept = 0; gaps = []; Q = dict(eps=[], jobs=0)
for p in fs: groups.setdefault(os.path.basename(p)[:3], []).append(p)
for g, ps in groups.items():
    A = ak.concatenate([ak.from_parquet(p, columns=COL) for p in ps]); P, J, n = r.arrays(A); ev = []; pr = []; po = []; tr = []; runs = []
    if thin:
        for x in range(0, len(A) - 1812, 906): q = np.cumsum(rng.geometric(0.303, 906)) - 1; q = q[q < 906]; runs.append((np.r_[x + q, x + 906 + np.arange(906 - len(q))], np.arange(x, x + 906), np.r_[q, np.full(906 - len(q), -1)]))
    else:
        E = np.concatenate([r.ids(hw, rec, p) for p in ps])[:, 1]; o = np.argsort(E); st = np.r_[0, np.where(np.diff(E[o]) != 1)[0] + 1, len(E)]; runs = [(o[x:y][:1500], o[x:y][:1500], np.full(min(y - x, 1500), -2)) for x, y in zip(st[:-1], st[1:]) if y - x >= 100]
    for i, i2, t in runs:
        N = len(i2); post = job([q[i2] for q in P], [q[i] for q in J], n[i2], N, eps); w = post.argmax(1); m = post.max(1); k = m > 0.5; Q["jobs"] += 1; tot += N
        ev.append(i[:len(w)][k]); pr.append(i2[w[k]]); po.append(m[k]); tr.append(t[:len(w)][k] == w[k]); d = np.diff(w[k])[np.diff(np.where(k)[0]) == 1]; gaps.append(d[d > 0])
        if Q["jobs"] in (20, 60): eps = 1 / np.concatenate(gaps).mean(); Q["eps"].append(eps)
    TR.append(np.c_[np.concatenate(tr), np.concatenate(po)])
    ev, pr, po = map(np.concatenate, (ev, pr, po)); full = ak.concatenate([ak.from_parquet(p) for p in ps]); z = full[ev]
    for c in [c for c in full.fields if c.startswith("LHEout_")]: z[c] = full[c][pr]
    z["rep_post"] = po; ak.to_parquet(z, f"{W}/data/skim/{hw}fix/{g}_00000000.parquet"); kept += len(z); open(f"{W}/data/skim/{hw}fix/{g}_00000000.parquet.json", "w").write(json.dumps(dict(n=len(z), sumw=float(ak.sum(z.genWeight))))); print(g, "events", len(A), "repaired", len(z), "posterior >0.95:", round(float((po > .95).mean()), 3), "eps", round(eps, 3), flush=True)
print("TOTAL", tot, "repaired", kept, json.dumps(Q)); TR = np.concatenate(TR); print("expected share of wrong pairs from the model: %.4f, for posterior >0.95: %.4f" % (1 - TR[:, 1].mean(), 1 - TR[TR[:, 1] > .95, 1].mean()))
if thin: print("MEASURED share of wrong pairs (truth known): %.4f, for posterior >0.95: %.4f" % (1 - TR[:, 0].mean(), 1 - TR[TR[:, 1] > .95, 0].mean()))
print("REPAIR_DONE", hw)
# independent check: pT was never used in the pairing
z = ak.concatenate([ak.from_parquet(p) for p in sorted(glob.glob(f"{W}/data/skim/{hw}fix/*.parquet"))]); b = ak.concatenate([ak.from_parquet(p, columns=COL) for p in sorted(glob.glob(f"{W}/data/skim/{py}/*.parquet"))[:6]]); w = ak.concatenate([ak.from_parquet(p, columns=COL) for p in fs[:6]])
def chk(a, nm):
    i = abs(a.LHEout_pdgId); q = (i <= 5) | (i == 21); a = a[(ak.sum(q, axis=1) > 0) & (ak.num(a.GenJet_pt) > 0)]; i = abs(a.LHEout_pdgId); q = (i <= 5) | (i == 21); P = ak.zip({k: a["LHEout_" + k][q] for k in ("pt", "eta", "phi")}); p = P[ak.argmax(P.pt, axis=1, keepdims=True)][:, 0]
    d = np.hypot(p.eta - a.GenJet_eta, r.DP(p.phi - a.GenJet_phi)); j = ak.argmin(d, axis=1, keepdims=True); ok = ak.to_numpy(ak.firsts(d[j]) < .25); x = ak.to_numpy(ak.firsts(a.GenJet_pt[j])) / ak.to_numpy(p.pt)
    print(f"{nm:22s} hardest parton within 0.25 of a generator jet {ok.mean():.3f}; its jet/parton pT ratio: median {np.median(x[ok]):.3f}, 16-84% {np.percentile(x[ok], 16):.2f}-{np.percentile(x[ok], 84):.2f}; correlation of log pT {np.corrcoef(np.log(ak.to_numpy(p.pt)), np.log(ak.to_numpy(a.GenJet_pt[:, 0])))[0, 1]:.3f}")
chk(b, "PYTHIA as stored"); chk(w, hw + " as stored"); chk(z, hw + " repaired"); chk(z[z.rep_post > .95], hw + " repaired >0.95")
