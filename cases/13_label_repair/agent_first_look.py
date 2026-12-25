"""Do the stored matrix-element partons (LHEPart) belong to the same event as the jets?
Usage: python 17_lhe_sync.py TAG [TAG ...]   prints, for the hardest LHE parton (and the LHE dilepton if present), how it lines up with the hardest generator jet."""
import sys, glob, numpy as np, awkward as ak
from common import W
D = lambda x: (x + np.pi) % (2 * np.pi) - np.pi
for t in sys.argv[1:]:
    fs = sorted(glob.glob(f"{W}/data/skim/{t}/*.parquet"))[:12]; a = ak.concatenate([ak.from_parquet(p) for p in fs]); a = a[ak.num(a.GenJet_pt) > 0]
    id_ = abs(a.LHEout_pdgId); q = (id_ <= 5) | (id_ == 21); P = ak.zip({k: a["LHEout_" + k][q] for k in ("pt", "eta", "phi")}); has = ak.num(P.pt) > 0; b = a[has]; P = P[has]
    i = ak.argmax(P.pt, axis=1, keepdims=True); p = P[i][:, 0]; near = lambda f: ak.to_numpy(ak.min(np.hypot(f * p.eta - b.GenJet_eta, D(p.phi - b.GenJet_phi)), axis=1))
    k = ak.to_numpy(p.pt) > 60; print(f"== {t}: events {len(a)}, with LHE parton {ak.mean(has):.3f}, hardest LHE parton >60 GeV: {k.sum()}")
    print("   hardest LHE parton within 0.25 of any generator jet: %.3f; with eta sign flipped: %.3f" % (np.mean(near(1)[k] < .25), np.mean(near(-1)[k] < .25)))
    r = ak.to_numpy(np.abs(p.eta - b.GenJet_eta[:, 0])); print("   |eta parton - eta leading genjet| < 0.25 whatever phi: %.3f" % np.mean(r[k] < .25), " |dphi|<0.25 whatever eta: %.3f" % np.mean(abs(ak.to_numpy(D(p.phi - b.GenJet_phi[:, 0])))[k] < .25), " corr(pt parton, pt leading genjet): %.3f" % np.corrcoef(ak.to_numpy(p.pt), ak.to_numpy(b.GenJet_pt[:, 0]))[0, 1])
    d = D(ak.to_numpy(p.phi - b.GenJet_phi[:, 0]))[k]; print("   dphi histogram (8 bins):", np.histogram(d, np.linspace(-np.pi, np.pi, 9))[0].tolist())
    if "Z_pt" in a.fields:
        L = (id_ >= 11) & (id_ <= 16); px = lambda n, f: ak.to_numpy(ak.sum(a["LHEout_pt"][L] * f(a["LHEout_phi"][L]), axis=1)); x, y = px(0, np.cos), px(0, np.sin); zp = np.hypot(x, y); s = ak.to_numpy(ak.num(a["LHEout_pt"][L])) == 2; g = s & (zp > 60)
        print("   LHE dilepton found: %.3f; corr(pT LHE Z, pT reco Z) %.3f; median |dphi| %.3f (pT LHE Z>60, n=%d)" % (s.mean(), np.corrcoef(zp[s], ak.to_numpy(a.Z_pt)[s])[0, 1], np.median(abs(D(np.arctan2(y, x) - ak.to_numpy(a.Z_phi)))[g]) if g.sum() else -1, g.sum()))
