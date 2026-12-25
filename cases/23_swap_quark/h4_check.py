# h4_check.py OUT.json START...     checks a and b on simulated files: kinds of the primary particles of the simulation in every arm, energy in the calorimeters, base against the unchanged program
import sys, os, json, ROOT
ROOT.gROOT.SetBatch(True)
from DataFormats.FWLite import Events, Handle
K, N = (130, 310, 311), (2112, 3122, 3112, 3222, 3312, 3322, 3334)
HITS = ("EcalHitsEB", "EcalHitsEE", "HcalHits")
out = {}
for s in sys.argv[2:]:
    for arm in ("plain", "base", "K", "N"):
        fn = "s_%s_%s/sim.root" % (arm, s)
        if not os.path.exists(fn): continue
        r = out.setdefault(arm, dict(events=0, kaons=0, baryons=0, pions=0, generator_kaons=0, generator_baryons=0, energy={}))
        for e in Events(fn):
            a = e.eventAuxiliary(); r["events"] += 1; T, G = Handle("std::vector<SimTrack>"), Handle("std::vector<reco::GenParticle>")
            e.getByLabel("g4SimHits", T); e.getByLabel("genParticles", G)
            for t in T.product():
                if t.genpartIndex() < 0: continue
                k = abs(t.type()); r["kaons"] += k in K; r["baryons"] += k in N; r["pions"] += k == 211
            for g in G.product():
                if g.status() == 1 and abs(g.eta()) < 1.7 and g.pt() > .3: k = abs(g.pdgId()); r["generator_kaons"] += k in K; r["generator_baryons"] += k in N
            E = []
            for h in HITS:
                H = Handle("std::vector<PCaloHit>"); e.getByLabel("g4SimHits", h, H); E.append(sum(x.energy() for x in H.product()))
            r["energy"]["%d:%d" % (a.luminosityBlock(), a.event())] = E
for arm in ("plain", "base", "K", "N"):
    if arm in out: r = out[arm]; print("%-6s %s events, primary neutral kaons %d, neutrons and hyperons %d, charged pions %d; generator, central and above 0.3 GeV: %d and %d" % (arm, r["events"], r["kaons"], r["baryons"], r["pions"], r["generator_kaons"], r["generator_baryons"]))
if "plain" in out and "base" in out:
    p, b = out["plain"]["energy"], out["base"]["energy"]; same = [k for k in p if k in b and p[k] == b[k]]; print("unchanged program against base: %d of %d events with exactly the same energy in all three calorimeters" % (len(same), len(p)))
json.dump(out, open(sys.argv[1], "w"))
