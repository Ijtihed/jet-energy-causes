"""python r11_fractions.py RECORD EVENTS PROCESSES OUT.json     flavour of the jet opposite a Z boson, same selection as r5_ref.py zfast. Hadron label for b and c, parton label for the rest"""
import json, multiprocessing as mp, os, socket, sys, urllib.request
import awkward as ak, numpy as np, uproot
os.environ.setdefault("XRD_NETWORKSTACK", "IPv4")
_find = socket.getaddrinfo; socket.getaddrinfo = lambda h, p, f=0, *a, **k: _find(h, p, socket.AF_INET, *a, **k)      # no IPv6 on this machine
B = ["GenJet_pt", "GenJet_eta", "GenJet_phi", "GenJet_partonFlavour", "GenJet_hadronFlavour", "GenDressedLepton_pt", "GenDressedLepton_eta", "GenDressedLepton_phi"]
EDGES = (60, 100, 150, 200, 300)
dphi = lambda a, b: (a - b + np.pi) % (2 * np.pi) - np.pi


def work(job):
    url, lo, hi = job
    for _ in range(4):
        try:
            with uproot.open(url, timeout=90) as f: a = f["Events"].arrays(B, entry_start=lo, entry_stop=hi)
            break
        except Exception as e: print("retry", repr(e)[:100], flush=True)
    else: return None
    jet = ak.zip({k: a["GenJet_" + k] for k in ("pt", "eta", "phi", "partonFlavour", "hadronFlavour")}); lep = ak.zip({k: a["GenDressedLepton_" + k] for k in ("pt", "eta", "phi")})
    use = lep[(lep.pt > 10) & (ak.num(lep.pt) >= 2)]
    near = ak.cartesian({"j": jet, "l": use}, axis=1, nested=True)
    clear = ak.fill_none(ak.min(np.hypot(near.j.eta - near.l.eta, dphi(near.j.phi, near.l.phi)), axis=2), 0.0) > 0.4
    px, py = (ak.sum(use.pt * g(use.phi), axis=1) for g in (np.cos, np.sin)); boson = np.arctan2(py, px)
    jet = jet[clear]; jet = jet[ak.argmax(jet.pt, axis=1, keepdims=True)]
    jet = jet[(abs(jet.eta) < 1.3) & (abs(dphi(jet.phi, boson)) > 2.7)]
    pt, q, h = (ak.to_numpy(ak.fill_none(ak.flatten(jet[k]), 0)).astype(float) for k in ("pt", "partonFlavour", "hadronFlavour"))
    kind = np.select([h == 5, h == 4, abs(q) == 21, (abs(q) == 1) | (abs(q) == 2), abs(q) == 3], [3, 2, 0, 1, 5], 4)
    return np.histogram2d(pt, kind, bins=(EDGES, np.arange(7)))[0], hi - lo


if __name__ == "__main__":
    rec, want = sys.argv[1], int(sys.argv[2])
    m = json.load(urllib.request.urlopen(f"https://opendata.cern.ch/api/records/{rec}", timeout=120))["metadata"]
    jobs, n = [], 0
    for f in [f for i in m["_file_indices"] for f in i["files"]]:
        if n >= want: break
        with uproot.open(f["uri"].replace("root://eospublic.cern.ch//eos", "http://opendata.cern.ch/eos"), timeout=90) as t: size = t["Events"].num_entries
        for lo in range(0, size, 100000):
            if n < want: jobs.append((f["uri"].replace("root://eospublic.cern.ch//eos", "http://opendata.cern.ch/eos"), lo, min(size, lo + 100000))); n += min(size, lo + 100000) - lo
    with mp.get_context("spawn").Pool(int(sys.argv[3])) as pool: r = [x for x in pool.imap_unordered(work, jobs) if x]
    H, ev = sum(x[0] for x in r), sum(x[1] for x in r)
    print(m["title"], ev, "events"); json.dump(dict(record=rec, events=ev, edges=EDGES, kinds=["gluon", "ud", "c", "b", "no label", "s"], counts=H.tolist()), open(sys.argv[4], "w"))
    for i in range(len(EDGES) - 1): print(EDGES[i], EDGES[i + 1], int(H[i].sum()), "jets", dict(zip(("gluon", "uds", "c", "b", "none", "s"), (H[i] / H[i].sum()).round(3))))
