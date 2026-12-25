# python r7_table.py GEN.root OUT.npz      same columns as jetscope/read.py, from generator events. No response: reco_pt = gen_pt.
import sys, math, collections, numpy as np, ROOT
ROOT.gROOT.SetBatch(True)
from DataFormats.FWLite import Events, Handle
J, G = Handle("std::vector<reco::GenJet>"), Handle("std::vector<reco::GenParticle>")
dphi = lambda a, b: (a - b + math.pi) % (2 * math.pi) - math.pi
heavy = lambda a: 5 if (a // 100) % 10 == 5 or (a // 1000) % 10 == 5 else 4 if (a // 100) % 10 == 4 or (a // 1000) % 10 == 4 else 0
jet, part, n = collections.defaultdict(list), collections.defaultdict(list), 0
for ev in Events(sys.argv[1]):
    ev.getByLabel("ak4GenJetsNoNu", J); jets = [j for j in J.product() if 50 < j.pt() < 1000 and abs(j.eta()) < 1.3]; n += 1
    if not jets: continue
    ev.getByLabel("genParticles", G); rows, fl, base = [], [0] * len(jets), len(jet["event"])
    for g in G.product():
        a, s, pt = abs(g.pdgId()), g.status(), g.pt()
        final = s == 1
        if final and (a in (12, 14, 16) or pt < 0.05) or not final and (a <= 100 and a != 15 or a >= 1000000 or pt < 0.2 or 81 <= a <= 100): continue
        eta, phi = g.eta(), g.phi()
        for k, j in enumerate(jets):
            d = math.hypot(eta - j.eta(), dphi(phi, j.phi()))
            if d < 0.4:
                part["jet"].append(base + k); part["id"].append(a); part["final"].append(final); part["share"].append(pt / j.pt()); part["distance"].append(d); part["status"].append(s); part["r"].append(-1 if final else math.hypot(g.vx(), g.vy()))
            if not final and pt > 5 and d < 0.3: fl[k] = max(fl[k], heavy(a))
    for k, j in enumerate(jets):
        for c, v in (("event", n - 1), ("gen_pt", j.pt()), ("gen_eta", j.eta()), ("gen_phi", j.phi()), ("gen_isolation", 9), ("reco_pt", j.pt()), ("reco_eta", j.eta()), ("reco_area", 0.5), ("reco_e_charged", 0), ("reco_e_neutral", 0), ("reco_e_photon", 0), ("reco_e_electron", 0), ("reco_e_muon", 0), ("hadron_flavour", fl[k]), ("parton_flavour", 0), ("match_distance", 0)): jet[c].append(v)
ints = {"event": "i8", "hadron_flavour": "i2", "parton_flavour": "i2"}
out = {"jet." + k: np.array(v, ints.get(k, "f4")) for k, v in jet.items()}; out.update({"particle." + k: np.array(v, {"jet": "i4", "id": "i4", "final": "?", "status": "i2"}.get(k, "f4")) for k, v in part.items()})
np.savez_compressed(sys.argv[2], events=n, bytes=0, **out); print("events %d jets %d particles %d b %d c %d" % (n, len(jet["event"]), len(part["jet"]), jet["hadron_flavour"].count(5), jet["hadron_flavour"].count(4)))
