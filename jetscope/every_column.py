"""A general comparison of two samples: every column, every simple sum. Written after I had seen the planted causes of the first test, before those of the small test.

python -m jetscope.every_column A B [ROWS]        ROWS: how many rows of the two lists are printed (9 and 7)
"""
import sys
import numpy as np
from jetscope.table import load

KIND = {"charged hadrons": (211, 321, 2212, 3112, 3222, 3312, 3334), "photons": (22,), "neutral hadrons": (130, 310, 2112, 3122, 3322), "baryons": (2112, 2212, 3112, 3122, 3222, 3312, 3322, 3334), "kaons": (130, 310, 321), "leptons": (11, 13)}
DECAYED = {"b hadrons": lambda i: ((i // 100) % 10 == 5) | ((i // 1000) % 10 == 5), "c hadrons": lambda i: ~(((i // 100) % 10 == 5) | ((i // 1000) % 10 == 5)) & (((i // 100) % 10 == 4) | ((i // 1000) % 10 == 4)), "strange hadrons": lambda i: np.isin(i, (311, 313, 323, 333, 3212, 3122, 310))}


def features(t):
    p, n, x = t.particle, len(t), t.extra
    add = lambda m, w=None: np.bincount(p["jet"][m], None if w is None else w[m], n)
    pt, f = p["share"] * t.pt[p["jet"]], p["final"]
    raw = {k: x["reco_e_" + k] / np.cosh(x["reco_eta"]) for k in ("charged", "neutral", "photon", "electron", "muon")}
    total = sum(raw.values())
    out = {"position in the file": np.arange(n) / max(n, 1), "generated pT": t.pt, "generated eta": x["gen_eta"], "generated phi": x["gen_phi"], "distance to next jet": np.minimum(x["gen_isolation"], 5), "reconstructed pT": x["reco_pt"], "jet area": x["reco_area"], "matching distance": x["match_distance"],
           "corrected over raw pT": x["reco_pt"] / np.maximum(total, 1e-3), "corrected minus raw pT, GeV": x["reco_pt"] - total, "parton flavour": np.abs(x["parton_flavour"]).astype(float)}
    out.update({f"energy fraction, {k}": v / np.maximum(total, 1e-3) for k, v in raw.items()})
    out["sum of particle shares"], out["number of particles"] = add(f, p["share"]), add(f).astype(float)
    out["particles below 0.5 GeV"], out["particles above 5 GeV"] = add(f & (pt < 0.5)).astype(float), add(f & (pt > 5)).astype(float)
    small = np.full(n, 9.0); np.minimum.at(small, p["jet"][f], pt[f]); out["softest particle, GeV"] = small
    big = np.zeros(n); np.maximum.at(big, p["jet"][f], p["share"][f]); out["share of hardest particle"] = big
    out["jet width"] = add(f, p["share"] * p["distance"])
    for k, ids in KIND.items():
        m = f & np.isin(p["id"], ids)
        out[f"share of {k}"], out[f"number of {k}"] = add(m, p["share"]), add(m).astype(float)
    for k, is_it in DECAYED.items():
        m = ~f & is_it(p["id"])
        out[f"number of decayed {k}"], out[f"share of decayed {k}"] = add(m).astype(float), add(m, p["share"])
        far = np.zeros(n); np.maximum.at(far, p["jet"][m], p["r"][m]); out[f"farthest origin of {k}, cm"] = far
    return out, {"response": t.response, "raw response": total / t.pt, **{f"raw {k} over generated pT": raw[k] / t.pt for k in ("charged", "neutral", "photon")}}


def main(a, b, rows_1=9, rows_2=7):
    A, B = (load(p, None, (0, 1e9), leptons=2) for p in (a, b))
    (fa, ya), (fb, yb) = features(A), features(B)
    print(f"jets {len(A)} and {len(B)}")
    for k in ya:
        d, e = ya[k].mean() - yb[k].mean(), np.sqrt(ya[k].var() / len(A) + yb[k].var() / len(B))
        print(f"  mean {k}: {100 * d:+.2f} +- {100 * e:.2f} % (A minus B)")
    print("tails of the response, share of jets in %, A / B: " + ", ".join(f"{'below' if lo else 'above'} {c}: {100 * u.mean():.2f} / {100 * v.mean():.2f}" for c, lo in ((.5, 1), (.6, 1), (.7, 1), (.8, 1), (1.2, 0), (1.3, 0)) for u, v in [((ya['response'] < c) if lo else (ya['response'] > c), (yb['response'] < c) if lo else (yb['response'] > c))]))
    rows = []
    for k in fa:
        a, b = np.sort(fa[k]), np.sort(fb[k])
        grid = np.unique(np.quantile(np.concatenate([a, b]), np.linspace(0, 1, 201)))
        ks = np.abs(np.searchsorted(a, grid, "right") / len(a) - np.searchsorted(b, grid, "right") / len(b))
        s = ks.max() * np.sqrt(len(a) * len(b) / (len(a) + len(b)))
        e = np.sqrt(a.var() / len(a) + b.var() / len(b))
        rows.append((s, k, grid[ks.argmax()], a.mean(), b.mean(), (a.mean() - b.mean()) / max(e, 1e-12)))
    print("distributions, largest differences (KS strength; above 1.9 is rarer than 1 in 1000):")
    for s, k, at, ma, mb, z in sorted(rows, reverse=True)[:rows_1]:
        print(f"  {s:6.1f}  {k}: largest gap at {at:.3g}; mean {ma:.4g} / {mb:.4g} ({z:+.1f} sigma)")
    prof = []
    for y in ya:
        for k in fa:
            edges = np.unique(np.quantile(fb[k], np.linspace(0, 1, 11)[1:-1]))
            ia, ib = np.digitize(fa[k], edges), np.digitize(fb[k], edges)
            n = len(edges) + 1
            ca, cb = np.bincount(ia, minlength=n), np.bincount(ib, minlength=n)
            ok = (ca > 50) & (cb > 50)
            if ok.sum() < 2:
                continue
            ma, mb = (np.bincount(i, v, n) / np.maximum(c, 1) for i, v, c in ((ia, ya[y], ca), (ib, yb[y], cb)))
            va, vb = (np.bincount(i, (v - m[i]) ** 2, n) / np.maximum(c, 1) ** 2 for i, v, c, m in ((ia, ya[y], ca, ma), (ib, yb[y], cb, mb)))
            d, w = (ma - mb)[ok], 1 / np.maximum(va + vb, 1e-12)[ok]
            chi = ((d - (d * w).sum() / w.sum()) ** 2 * w).sum()
            lo, hi = np.r_[-np.inf, edges][ok], np.r_[edges, np.inf][ok]
            prof.append(((chi - ok.sum() + 1) / np.sqrt(2 * (ok.sum() - 1)), y, k, " ".join(f"[{l:.3g},{h:.3g}):{100 * v:+.2f}" for l, h, v in zip(lo, hi, d))))
    print("A minus B in %, in steps of another column, least even first (strength; one untouched pair in two has a row above 4, one in ten above 5):")
    for s, y, k, text in sorted(prof, reverse=True)[:rows_2]:
        print(f"  {s:6.1f}  {y} against {k}: {text}")


if __name__ == "__main__":
    main(*sys.argv[1:3], *([int(sys.argv[3])] * 2 if len(sys.argv) > 3 else []))
