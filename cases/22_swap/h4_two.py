import sys, ROOT
from DataFormats.FWLite import Events, Handle
for s in range(120, 240, 20):
    for e in Events("s_K_%d/sim.root" % s):
        T, G = Handle("std::vector<SimTrack>"), Handle("std::vector<reco::GenParticle>")
        e.getByLabel("g4SimHits", T); e.getByLabel("genParticles", G); g = G.product()
        for t in T.product():
            if t.genpartIndex() >= 0 and abs(t.type()) in (130, 310, 311):
                a = e.eventAuxiliary(); print("block", s, "event", a.luminosityBlock(), a.event(), "type", t.type(), "pt %.3f eta %.2f" % (t.momentum().pt(), t.momentum().eta()), "genpartIndex", t.genpartIndex(), "vertex", t.vertIndex())
                near = sorted(g, key=lambda p: abs(p.pt() - t.momentum().pt()) + abs(p.eta() - t.momentum().eta()))[:3]
                for p in near:
                    m = p.mother(0); chain = []
                    while m and len(chain) < 5: chain.append((m.pdgId(), m.status())); m = m.mother(0) if m.numberOfMothers() else None
                    print("   ", p.pdgId(), "status", p.status(), "pt %.3f eta %.2f" % (p.pt(), p.eta()), "vertex r %.3f" % (p.vx() ** 2 + p.vy() ** 2) ** .5, "mothers", chain)
