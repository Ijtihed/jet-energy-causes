# one row per generator jet (50 GeV and more, |eta| < 1.3) of a reconstructed file: shares of the swapped kinds, corrected and raw momentum of the nearest reconstructed jet
import sys, json, math, ROOT
ROOT.gROOT.SetBatch(True)
from DataFormats.FWLite import Events, Handle
from h5_pick import rows, dphi
out = []
for fn in sys.argv[2:]:
    for e in Events(fn):
        a, r = e.eventAuxiliary(), rows(e, Handle("std::vector<reco::GenJet>"), Handle("std::vector<reco::GenParticle>")); C, R = Handle("std::vector<reco::PFJet>"), Handle("std::vector<reco::PFJet>")
        e.getByLabel("jetsCorr", C); e.getByLabel("ak4PFJetsCHS", R); cj, rj = ([(j.pt(), j.eta(), j.phi()) for j in h.product() if j.pt() > 10] for h in (C, R))
        for j, x in r:
            m = [min([(math.hypot(c[1] - j.eta(), dphi(c[2], j.phi())), c[0]) for c in s] or [(9, 0)]) for s in (cj, rj)]
            out.append(dict(ev=[a.run(), a.luminosityBlock(), int(a.event())], pt=j.pt(), eta=j.eta(), x=x, corr=m[0][1] if m[0][0] < .2 else None, raw=m[1][1] if m[1][0] < .2 else None))
json.dump(out, open(sys.argv[1], "w")); print("%d jets" % len(out))
