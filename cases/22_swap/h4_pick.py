# events with a jet of 100 to 200 GeV in which neutral kaons, or neutrons and hyperons, carry at least 15% of the momentum. Generator information only
import sys, json, math, ROOT
ROOT.gROOT.SetBatch(True)
from DataFormats.FWLite import Events, Handle
KIND = {130: 0, 310: 1, 2112: 2, 3122: 3, 3112: 3, 3222: 3, 3312: 3, 3322: 3, 3334: 3}
def dphi(a, b): return (a - b + math.pi) % (2 * math.pi) - math.pi
def shares(j, P):
    x = [0.] * 4
    for k, pt, eta, phi in P:
        if math.hypot(eta - j.eta(), dphi(phi, j.phi())) < .4: x[k] += pt / j.pt()
    return x
def rows(e, J, G):
    e.getByLabel("ak4GenJetsNoNu", J); e.getByLabel("genParticles", G)
    P = [(KIND[abs(g.pdgId())], g.pt(), g.eta(), g.phi()) for g in G.product() if g.status() == 1 and abs(g.pdgId()) in KIND and g.pt() > .05]
    return [(j, shares(j, P)) for j in J.product() if j.pt() > 50 and abs(j.eta()) < 1.3]
if __name__ == "__main__":
    out, n, jets, tot = [], 0, 0, [0.] * 4
    for e in Events(sys.argv[2]):
        n += 1; a = e.eventAuxiliary(); r = [(j, x) for j, x in rows(e, Handle("std::vector<reco::GenJet>"), Handle("std::vector<reco::GenParticle>")) if 100 < j.pt() < 200]
        for j, x in r: jets += 1; tot = [t + y for t, y in zip(tot, x)]
        if any(x[0] + x[1] >= .15 or x[2] + x[3] >= .15 for j, x in r): out.append(dict(file=sys.argv[2], run=a.run(), lumi=a.luminosityBlock(), ev=int(a.event()), x=[[round(y, 4) for y in x] for j, x in r], pt=[round(j.pt(), 1) for j, x in r]))
    json.dump(dict(read=n, jets=jets, mean=[t / max(jets, 1) for t in tot], picked=out), open(sys.argv[1], "w")); print("read %d events, %d jets, mean shares K0L K0S n hyperons %s, picked %d" % (n, jets, [round(t / max(jets, 1), 4) for t in tot], len(out)))
