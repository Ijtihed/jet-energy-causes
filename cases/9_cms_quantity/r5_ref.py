"""python r5_ref.py RECORD photon|z|zfast EVENTS PROCESSES     response of the jet that balances the boson, NanoAOD over the network"""
import json, multiprocessing as mp, os, socket, sys, time, urllib.request
import awkward as ak, numpy as np, uproot
os.environ.setdefault("XRD_NETWORKSTACK", "IPv4")
_find = socket.getaddrinfo; socket.getaddrinfo = lambda h, p, f=0, *a, **k: _find(h, p, socket.AF_INET, *a, **k)      # no IPv6 on this machine
STEP, B = 100000 if "zfast" in sys.argv else 20000, ["GenJet_pt", "GenJet_eta", "GenJet_phi", "Jet_pt", "Jet_eta", "Jet_phi", "GenPart_pt", "GenPart_eta", "GenPart_phi", "GenPart_pdgId", "GenPart_status"]
LIGHT = B[:6] + ["GenDressedLepton_pt", "GenDressedLepton_eta", "GenDressedLepton_phi"]
dphi = lambda a, b: (a - b + np.pi) % (2 * np.pi) - np.pi


def work(job):
    url, lo, hi, kind, out = job
    if os.path.exists(out): return out, -1
    for attempt in range(5):
        try:
            with uproot.open(url, timeout=90) as f:
                a = f["Events"].arrays(LIGHT if kind == "zfast" else B, entry_start=lo, entry_stop=hi)
            jet, reco, part = (ak.zip({k: a[f"{c}_{k}"] for k in ("pt", "eta", "phi")}) for c in ("GenJet", "Jet", "GenDressedLepton" if kind == "zfast" else "GenPart"))
            if kind == "zfast":
                use = part[(part.pt > 10) & (ak.num(part.pt) >= 2)]
            pid = None if kind == "zfast" else abs(a["GenPart_pdgId"])
            use = use if kind == "zfast" else part[((pid == 22) if kind == "photon" else (pid == 11) | (pid == 13) | (pid == 15)) & ((a["GenPart_status"] == 1) | (pid == 15)) & (part.pt > 10)]
            if kind == "photon":
                use = use[ak.argmax(use.pt, axis=1, keepdims=True)]
            near = ak.cartesian({"j": jet, "l": use}, axis=1, nested=True)
            clear = ak.fill_none(ak.min(np.hypot(near.j.eta - near.l.eta, dphi(near.j.phi, near.l.phi)), axis=2), 0.0) > 0.4      # no boson products: event dropped
            px, py = (ak.sum(use.pt * g(use.phi), axis=1) for g in (np.cos, np.sin))
            boson = np.arctan2(py, px)
            jet = jet[clear]; jet = jet[ak.argmax(jet.pt, axis=1, keepdims=True)]
            jet = jet[(abs(jet.eta) < 1.3) & (jet.pt > 50) & (jet.pt < 1000) & (abs(dphi(jet.phi, boson)) > 2.7)]
            pair = ak.cartesian({"j": jet, "r": reco}, axis=1, nested=True)
            d = np.hypot(pair.j.eta - pair.r.eta, dphi(pair.j.phi, pair.r.phi))
            best = ak.firsts(pair.r[ak.argmin(d, axis=2, keepdims=True)], axis=2)
            flat = lambda v, e: ak.to_numpy(ak.fill_none(ak.flatten(v), e))
            np.savez(out + ".tmp.npz", event=np.repeat(np.arange(lo, hi), ak.to_numpy(ak.num(jet.pt))), gen=flat(jet.pt, 0), reco=flat(best.pt, 0), d=flat(ak.min(d, axis=2), 99.0), events=hi - lo)
            os.replace(out + ".tmp.npz", out)
            return out, hi - lo
        except Exception as e:
            print("retry", out, repr(e)[:200], flush=True); time.sleep(3 * (attempt + 1))
    return out, "FAILED"


if __name__ == "__main__":
    rec, kind, want, procs = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
    d = f"scope/ref_{rec}" + ("b" if kind == "zfast" else ""); os.makedirs(d, exist_ok=True)
    m = json.load(urllib.request.urlopen(f"https://opendata.cern.ch/api/records/{rec}", timeout=120))["metadata"]
    files, jobs, n = [f for i in m["_file_indices"] for f in i["files"]], [], 0
    print(m["title"], len(files), "files", flush=True)
    for i, f in enumerate(files):
        if n >= want: break
        with uproot.open(f["uri"], timeout=90) as t: size = t["Events"].num_entries
        for lo in range(0, size, STEP):
            if n < want: jobs.append((f["uri"], lo, min(size, lo + STEP), kind, f"{d}/{i:04d}_{lo:08d}.npz")); n += STEP
    t0 = time.time()
    with mp.get_context("spawn").Pool(procs) as pool:
        for k, r in enumerate(pool.imap_unordered(work, jobs), 1): print(f"{k}/{len(jobs)}", r[0][-18:], r[1], f"{time.time() - t0:.0f} s", flush=True)
    print("REF_DONE", rec, flush=True)
