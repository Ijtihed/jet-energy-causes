"""python r6_labels.py herwig|pythia     one label file per piece of the particle tables: nearest outgoing matrix-element parton within 0.25 (0 = none, -1 = event not labelled)"""
import glob, json, multiprocessing as mp, os, sys, time
os.environ["XRD_NETWORKSTACK"] = "IPv4"
import awkward as ak, numpy as np

HW, PY, FIX, OUT = "scope/63116", "scope/63118", "data/skim/ht300_hwfix", "scope_labels"
dphi = lambda a, b: (a - b + np.pi) % (2 * np.pi) - np.pi


def nearest(eta, phi, e, f, i):
    """flat jets (eta, phi) against padded partons of their event [jets, k]; returns the type of the nearest one within 0.25"""
    d = np.hypot(eta[:, None] - e, dphi(phi[:, None], f))
    k = d.argmin(1); r = np.arange(len(eta))
    return np.where(d[r, k] < 0.25, i[r, k], 0)


def pad(x, n=8, v=99.0):
    return ak.to_numpy(ak.fill_none(ak.pad_none(x, n, clip=True), v))


def herwig():
    cols = ["GenJet_pt", "GenJet_eta", "GenJet_phi", "LHEout_eta", "LHEout_phi", "LHEout_pdgId", "rep_post"]
    a = ak.concatenate([ak.from_parquet(p, columns=cols) for p in sorted(glob.glob(FIX + "/*.parquet"))])
    q = (abs(a.LHEout_pdgId) <= 5) | (a.LHEout_pdgId == 21)
    P = [pad(a.LHEout_eta[q]), pad(a.LHEout_phi[q]), pad(abs(a.LHEout_pdgId[q]), v=0).astype(int)]
    use = (a.GenJet_pt > 49) & (abs(a.GenJet_eta) < 1.31)
    ev = np.repeat(np.arange(len(a)), ak.to_numpy(ak.sum(use, axis=1)))
    g = [ak.to_numpy(ak.flatten(a["GenJet_" + k][use])).astype("f8") for k in ("pt", "eta", "phi")]
    o = np.argsort(g[0]); g, ev = [x[o] for x in g], ev[o]
    print("repaired events", len(a), "their central jets", len(ev), flush=True)
    seen, jets, hit, both, evs = 0, 0, 0, 0, 0
    for path in sorted(glob.glob(HW + "/[0-9]*.npz")):
        if ".tmp" in path: continue
        with np.load(path) as f:
            pt, eta, phi, e = (f["jet." + k].astype("f8") for k in ("gen_pt", "gen_eta", "gen_phi", "event"))
        row = np.full(len(pt), -1)
        lo, hi = np.searchsorted(g[0], pt - 2e-3), np.searchsorted(g[0], pt + 2e-3)
        for k in np.where(hi > lo)[0]:
            s = np.arange(lo[k], hi[k])
            s = s[(np.abs(g[1][s] - eta[k]) < 2e-3) & (np.abs(dphi(g[2][s], phi[k])) < 2e-3)]
            if len(s): row[k] = ev[s[0]]
        # all jets of a matched event should be found: agreement check
        u, inv = np.unique(e, return_inverse=True)
        m = np.zeros(len(u)); np.maximum.at(m, inv, (row >= 0).astype(float))
        inside = m[inv] > 0
        jets += len(pt); hit += int((row >= 0).sum()); both += int(inside.sum()); evs += int(m.sum()); seen += len(u)
        r = np.maximum(row, 0)
        lab = np.where(row >= 0, nearest(eta, phi, P[0][r], P[1][r], P[2][r]), -1)
        np.save(f"{OUT}/63116/{os.path.basename(path)[:-4]}.npy", lab.astype("i2"))
    print(f"check (a): events with jets {seen}, matched {evs} ({evs / seen:.3f}); jets {jets}, matched {hit}; of the jets in matched events {hit / both:.4f} are found")


def lhe(raw):
    """Outgoing quarks and gluons of one LHEEventProduct, from its bytes (layout checked on the first events and by the assertions)."""
    w = np.asarray(raw, "u1").tobytes()
    i4, f8 = lambda o, n=1: np.frombuffer(w, ">i4", n, o), lambda o, n: np.frombuffer(w, ">f8", n, o)
    n, o = int(i4(12)[0]), 78
    out = []
    for _ in range(2):
        assert int(i4(o + 6)[0]) == n; out.append(i4(o + 10, n)); o += 10 + 4 * n
    for _ in range(2):
        assert int(i4(o + 12)[0]) == n; o += 16 + 8 * n
    assert int(i4(o + 8)[0]) == n
    p = f8(o + 12, 5 * n).reshape(n, 5)
    m = (out[1] == 1) & ((np.abs(out[0]) <= 5) | (out[0] == 21))
    return np.abs(out[0][m]), p[m]


def one(path):
    import uproot
    from uproot import AsDtype, AsJagged
    out = f"{OUT}/63118/{os.path.basename(path)[:-4]}.npy"
    if os.path.exists(out): return out, -1
    files = json.load(open("answers/r6_files.json"))
    num, lo = (int(x) for x in os.path.basename(path)[:-4].split("_"))
    with np.load(path) as f:
        eta, phi, e, n = (*(f["jet." + k].astype("f8") for k in ("gen_eta", "gen_phi")), f["jet.event"], int(f["events"]))
    for attempt in range(5):
        try:
            with uproot.open(files[num], timeout=90) as F:
                b = [x for x in F["Events"]["LHEEventProduct_externalLHEProducer__GEN."].branches if x.name.endswith("obj")][0]
                raw = b.array(AsJagged(AsDtype("u1")), entry_start=lo, entry_stop=lo + n)
            P = [np.full((n, 8), 99.0), np.full((n, 8), 99.0), np.zeros((n, 8), int)]
            for k, r in enumerate(raw):
                i, p = lhe(r); t = np.hypot(p[:, 0], p[:, 1]); q = min(len(i), 8)
                P[0][k, :q], P[1][k, :q], P[2][k, :q] = np.arcsinh(p[:, 2] / np.maximum(t, 1e-9))[:q], np.arctan2(p[:, 1], p[:, 0])[:q], i[:q]
            r = e - lo
            np.save(out, nearest(eta, phi, P[0][r], P[1][r], P[2][r]).astype("i2"))
            return out, n
        except AssertionError: raise
        except Exception as x:
            print("retry", path, repr(x)[:150], flush=True); time.sleep(3 * (attempt + 1))
    return out, "FAILED"


if __name__ == "__main__":
    os.makedirs(f"{OUT}/63116", exist_ok=True); os.makedirs(f"{OUT}/63118", exist_ok=True)
    if sys.argv[1] == "herwig": herwig()
    else:
        import urllib.request, socket
        meta = json.load(open("data/records/63118.json"))["metadata"]
        files = [f["uri"] for index in meta["_file_indices"] for f in index["files"]]
        json.dump(files, open("answers/r6_files.json", "w"))
        assert set(json.load(open(PY + "/source.json"))["files"]) == {files[int(os.path.basename(p)[:4])] for p in glob.glob(PY + "/[0-9]*.npz")}, "file order"
        jobs, t = [p for p in sorted(glob.glob(PY + "/[0-9]*.npz")) if ".tmp" not in p], time.time()
        with mp.get_context("spawn").Pool(int(sys.argv[2])) as pool:
            for k, (p, n) in enumerate(pool.imap_unordered(one, jobs), 1): print(k, len(jobs), p, n, f"{time.time() - t:.0f} s", flush=True)
        print("LABELS_DONE", flush=True)
