"""e1_fit.py SET TERMS     SET: gl_21 gl_1 mj_4 mj_5 tt_4 tt_5 hi_4 hi_5, and since E2 tl_1 tl_21 (top pairs, true label); TERMS: ten or all. Writes block sums to answers/e1/fit_SET_TERMS.npz. See PREREG.md"""
import sys, time
import numpy as np
sys.path[:0] = ["lib_e1", "demo"]
from sklearn.ensemble import HistGradientBoostingClassifier as Clf, HistGradientBoostingRegressor as Reg
from jetscope.scan import CELLS
C, B, FOLDS = 10, 40, 5
SHARE = {"67840": 0.457, "67992": 0.438, "67800": 0.105}
which, terms = sys.argv[1:3]; s, fl = which.split("_"); fl = int(fl)


def jets(record, low, scale=1.0):
    z = np.load(f"answers/e1/{record}_{low}.npz"); f, l = z["flavour"], z["label"]
    if s == "tl": e = np.load(f"answers/e2/{record}.npz"); l = np.where((e["w_dr"] < .25) & (e["w_id"] >= 1) & (e["w_id"] <= 3), 1, np.where((e["x_id"] == 21) & (e["x_dr"] < 1) & (e["w_dr"] > .4), 21, -9))
    m = {21: (l == 21) & (f == 0), 1: (l >= 1) & (l <= 3) & (f == 0)}.get(fl, f == fl)
    return z["X"][m].astype("f8"), z["pt"][m].astype("f8"), z["block"][m].astype(int), np.full(m.sum(), scale if scale == 1 else scale / float(z["events"]) * 2e5)


low = 300 if s == "hi" else 50
H = jets({"gl": "63116", "mj": "63116", "tt": "68046", "tl": "68046", "hi": "63076"}[s], low)
P = [np.concatenate(x) for x in zip(*([jets(r, low, v) for r, v in SHARE.items()] if s in ("tt", "tl") else [jets({"gl": "63118", "mj": "63118", "hi": "63078"}[s], low)]))]
use = list(range(10)) if terms == "ten" else list(range(56))
(Xh, ph, bh, wh), (Xp, pp, bp, wp) = H, P
ch, cp = np.digitize(ph, CELLS[1:-1]), np.digitize(pp, CELLS[1:-1]); Fh, Fp = (np.column_stack([X[:, use], np.log(p)]) for X, p in ((Xh, ph), (Xp, pp)))
y = Xp[:, 57]; small = len(y) < 30000
opt = dict(max_iter=400, learning_rate=.05, max_leaf_nodes=8 if small else 24, min_samples_leaf=max(60, len(y) // 400), l2_regularization=5.0, early_stopping=True, validation_fraction=.15, n_iter_no_change=15, random_state=1)
rng = np.random.default_rng(3)


def regression(y):
    rp, rh = np.zeros(len(y)), np.zeros(len(Fh))
    for k in range(FOLDS):
        t = bp % FOLDS != k; m = Reg(**opt).fit(Fp[t], y[t], sample_weight=wp[t]); rp[~t] = m.predict(Fp[~t]); q = bh % FOLDS == k; rh[q] = m.predict(Fh[q])
    return rp, rh


def odds():
    w = np.zeros(len(y))
    for k in range(FOLDS):
        th, tp = bh % FOLDS != k, bp % FOLDS != k; a = np.r_[np.ones(th.sum()), np.zeros(tp.sum())]; ww = np.r_[np.full(th.sum(), wp[tp].sum() / th.sum()), wp[tp]]
        p = Clf(**opt).fit(np.concatenate([Fh[th], Fp[tp]]), a, sample_weight=ww).predict_proba(Fp[~tp])[:, 1]; w[~tp] = np.clip(p / np.maximum(1 - p, 1e-6), 0, 20)
    return w


def add(b, c, *v):
    out = np.zeros((B, C, len(v)))
    for i, x in enumerate(v): np.add.at(out[:, :, i], (b, c), x)
    return out


t0 = time.time(); w = odds(); rp, rh = regression(y)
full = Reg(**opt).fit(Fp, y, sample_weight=wp); gp, gh = full.predict(Fp), full.predict(Fh); res = y - rp
for c in range(C): q = np.flatnonzero(cp == c); res[q] = res[rng.permutation(q)] - np.average(res[q], weights=wp[q]) if len(q) else 0
fake = gp + res; fp, fh = regression(fake)
Z = lambda X, c, Y: np.column_stack([np.eye(C)[c], X[:, :10], X[:, 55], Y])
G = lambda X, c, b, v, Y: np.array([(Z(X, c, Y)[b == k] * v[b == k, None]).T @ Z(X, c, Y)[b == k] for k in range(B)])
np.savez(f"answers/e1/fit_{which}_{terms}.npz", h=add(bh, ch, np.ones(len(bh)), rh, fh, gh), p=add(bp, cp, wp, wp * y, wp * w, wp * w * (y - rp), wp * fake, wp * w * (fake - fp), wp * gp), gh=G(Xh, ch, bh, wh, Xh[:, 57]), gp=G(Xp, cp, bp, wp, y), gfake=G(Xp, cp, bp, wp, fake))
r2 = lambda a, b: 1 - np.average((a - b) ** 2, weights=wp) / np.average((a - np.average(a, weights=wp)) ** 2, weights=wp)
m = np.average(w, weights=wp); gap = lambda X: np.abs(np.average(Xp[:, :10], axis=0, weights=wp * X) - Xh[:, :10].mean(0)) / np.maximum(np.abs(np.average(Xp[:, :10], axis=0, weights=wp) - Xh[:, :10].mean(0)), 1e-9)
print(which, terms, len(Fh), "Herwig", len(Fp), "Pythia jets; share of the scatter explained", round(r2(y, rp), 4), "| mean weight", round(m, 3), "effective share", round(np.average(w, weights=wp) ** 2 / np.average(w ** 2, weights=wp), 2), "| left of the difference of the ten means after weighting", gap(w).round(2), f"{time.time() - t0:.0f}s", flush=True)
