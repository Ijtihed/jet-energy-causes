# lep_count.py GEN.root OUT.json      mean number and energy share of hadrons, kinds of weakly decaying b hadrons
import sys, json, collections, ROOT
ROOT.gROOT.SetBatch(True)
from DataFormats.FWLite import Events, Handle
FINAL = {211: "pi+-", 321: "K+-", 310: "K0_S", 130: "K0_L", 2212: "p", 2112: "n", 3122: "Lambda", 3112: "Sigma-", 3222: "Sigma+", 3312: "Xi-", 3322: "Xi0", 3334: "Omega-", 22: "photon"}
WEAK = {511, 521, 531, 541, 5122, 5132, 5232, 5332}
number, energy, weak, total, events, b = collections.Counter(), collections.Counter(), collections.Counter(), 0.0, 0, 0
G = Handle("std::vector<reco::GenParticle>")
for ev in Events(sys.argv[1]):
    ev.getByLabel("genParticles", G); events += 1; found = 0
    for g in G.product():
        a = abs(g.pdgId())
        if g.status() == 1:
            e = g.energy(); total += e
            if a in FINAL: number[a] += 1; energy[a] += e
        elif a in WEAK and all(abs(g.daughter(i).pdgId()) != a for i in range(g.numberOfDaughters())) and g.numberOfDaughters(): weak[a] += 1; found = 1
    b += found
s = float(sum(weak.values()))
json.dump(dict(events=events, b_events=b, number={FINAL[k]: round(v / float(events), 4) for k, v in number.items()}, energy_share_percent={FINAL[k]: round(100 * v / total, 3) for k, v in energy.items()}, energy_per_event=round(total / events, 2), weak=weak, weak_per_b_event=round(s / max(b, 1), 3), b_baryon_fraction=round(sum(weak[k] for k in (5122, 5132, 5232, 5332)) / max(s, 1), 4)), open(sys.argv[2], "w"), indent=1, sort_keys=True)
