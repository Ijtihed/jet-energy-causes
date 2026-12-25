# The other hadrons with status 11 near the jets of C1b (generator information only, python 2, inside CMSSW). python c1d_meas.py OUT.json RECO.root ...
import sys, json, math, ROOT
ROOT.gROOT.SetBatch(True)
from DataFormats.FWLite import Events, Handle
def dphi(a, b): return (a - b + math.pi) % (2 * math.pi) - math.pi
def far(g): return g.status() == 11 and abs(g.pdgId()) > 100 and 2.9 < math.hypot(g.vx(), g.vy()) < 15
def below(g):
    todo = [g.mother(i) for i in range(g.numberOfMothers())]
    while todo:
        q = todo.pop()
        if not q: continue
        if far(q): return True
        todo += [q.mother(i) for i in range(q.numberOfMothers())]
    return False
out = []
for fn in sys.argv[2:]:
    J, G = Handle("std::vector<reco::GenJet>"), Handle("std::vector<reco::GenParticle>")
    for e in Events(fn):
        e.getByLabel("ak4GenJetsNoNu", J); e.getByLabel("genParticles", G); a = e.eventAuxiliary()
        T = [(g.pt(), g.eta(), g.phi(), abs(g.pdgId())) for g in G.product() if far(g) and not below(g)]
        for j in J.product():
            g = (j.pt(), j.eta(), j.phi())
            if not (100 < g[0] < 1000 and abs(g[1]) < 1.3): continue
            t = [q for q in T if math.hypot(q[1] - g[1], dphi(q[2], g[2])) < 0.4]
            out.append(dict(ev=[a.run(), a.luminosityBlock(), int(a.event())], pt=g[0], eta=g[1], k=sum(q[0] for q in t if q[3] == 311) / g[0], m=sum(q[0] for q in t if q[3] != 311) / g[0], ids=[q[3] for q in t if q[3] != 311]))
json.dump(out, open(sys.argv[1], "w")); print("%d jets, %d with other hadrons" % (len(out), sum(q["m"] > 0 for q in out)))
