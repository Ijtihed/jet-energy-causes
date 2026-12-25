# Reads the stored Geant4 particles of each event (python 2, inside CMSSW). python c1a_read.py OUT.json FILE...
# A kaon counts as entering the detector when it is a primary or comes only from decays of B0, D0 or K0 (no K0_S/K0_L/K+ above it, no interaction in material).
import sys, json, math, ROOT
ROOT.gROOT.SetBatch(True)
from DataFormats.FWLite import Events, Handle
DEC, KA, out = {511, 421, 311}, {310, 130, 321}, []
for fn in sys.argv[2:]:
    T, V, H, C = Handle("std::vector<SimTrack>"), Handle("std::vector<SimVertex>"), Handle("edm::HepMCProduct"), Handle("std::vector<PCaloHit>")
    for e in Events(fn):
        e.getByLabel("g4SimHits", T); e.getByLabel("g4SimHits", V); e.getByLabel(("source", "generator"), H); t, v = list(T.product()), V.product(); byid = dict((k.trackId(), k) for k in t); keep, drop = [], []
        for k in t:
            if abs(k.type()) not in KA: continue
            chain, q, ok = [], k, True
            while True:
                par = v[q.vertIndex()].parentIndex()
                if par < 0: break
                if par not in byid: ok = False; chain.append("?"); break
                q = byid[par]; chain.append(q.type())
                if abs(q.type()) not in DEC: ok = False; break
            x = v[k.vertIndex()].position(); (keep if ok else drop).append(dict(type=k.type(), p=k.momentum().P(), gen=k.genpartIndex(), r=math.hypot(x.x(), x.y()), chain=chain))
        E = {}
        for c in ("EcalHitsEB", "EcalHitsEE", "HcalHits"): e.getByLabel(("g4SimHits", c), C); E[c] = sum(h.energy() for h in C.product())
        out.append(dict(ev=H.product().GetEvent().event_number(), kaons=keep, dropped=len(drop), E=E, primaries=sorted(k.type() for k in t if v[k.vertIndex()].parentIndex() < 0)))
json.dump(out, open(sys.argv[1], "w")); print("%d events" % len(out))
