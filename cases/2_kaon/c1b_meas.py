# One row per generator jet (100 to 1000 GeV, |eta| < 1.3) of a reconstructed file (python 2, inside CMSSW). python c1b_meas.py OUT.json RECO.root ...
# Definitions: PREREG.md amendment 1. K0 shares as in K1b (pT > 0 K0, dR < 0.4, by production radius).
import sys, json, math, ROOT
ROOT.gROOT.SetBatch(True)
from DataFormats.FWLite import Events, Handle
def dphi(a, b): return (a - b + math.pi) % (2 * math.pi) - math.pi
def dr(a, b): return math.hypot(a[1] - b[1], dphi(a[2], b[2]))
def heavy(i, q): i = abs(i); return i < 1000000 and ((i // 100) % 10 == q and i > 100 and i < 10000 or (i // 1000) % 10 == q)
out = []
for fn in sys.argv[2:]:
    J, G, C, R = Handle("std::vector<reco::GenJet>"), Handle("std::vector<reco::GenParticle>"), Handle("std::vector<reco::PFJet>"), Handle("std::vector<reco::PFJet>")
    for e in Events(fn):
        e.getByLabel("ak4GenJetsNoNu", J); e.getByLabel("genParticles", G); e.getByLabel("jetsCorr", C); e.getByLabel("ak4PFJetsCHS", R); a = e.eventAuxiliary(); gp = list(G.product())
        K = [(g.pt(), g.eta(), g.phi(), math.hypot(g.vx(), g.vy()), abs(g.pdgId())) for g in gp if abs(g.pdgId()) in (311, 321)]; H = dict((q, [(g.pt(), g.eta(), g.phi()) for g in gp if heavy(g.pdgId(), q) and g.pt() > 5]) for q in (4, 5)); cj, rj = ([(j.pt(), j.eta(), j.phi()) for j in h.product() if j.pt() > 10] for h in (C, R))
        for j in J.product():
            g = (j.pt(), j.eta(), j.phi())
            if not (100 < g[0] < 1000 and abs(g[1]) < 1.3): continue
            f = 5 if any(dr(h, g) < 0.4 for h in H[5]) else 4 if any(dr(h, g) < 0.4 for h in H[4]) else 0; k = [q for q in K if dr(q, g) < 0.4]; sh = lambda i, lo, hi: sum(q[0] for q in k if q[4] == i and lo < q[3] < hi) / g[0]
            m = [min([(dr(c, g), c[0]) for c in s] or [(9, 0)]) for s in (cj, rj)]
            out.append(dict(ev=[a.run(), a.luminosityBlock(), int(a.event())], pt=g[0], eta=g[1], phi=g[2], fl=f, x_out=sh(311, 2.9, 15), x_in=sh(311, -1, 2.9), x_far=sh(311, 15, 1e9), kp_out=sh(321, 2.9, 15), corr=m[0][1] if m[0][0] < 0.2 else None, raw=m[1][1] if m[1][0] < 0.2 else None))
json.dump(out, open(sys.argv[1], "w")); print("%d jets" % len(out))
