"""K5b step 1: as k5_extract.py, jets of 750 to 1500 GeV, with the other status 11 hadrons. k5b_extract.py NPROC MAXEVENTS RECID    writes coord/k5b/RECID/FILE_START.npz"""
import sys, os, time, multiprocessing as mp
sys.path.insert(0, "scripts"); sys.path.insert(0, "coord")
import numpy as np, uproot, awkward as ak
from common import files, traffic, traffic_total, record, W
from k1_extract import flat as flat1, G, NG, dphi
def flat(T, top, name, lo, hi):
    a = [flat1(T, top, name, x, min(x + STEP[0], hi)) for x in range(lo, hi, STEP[0])]; return tuple(np.concatenate(v) for v in zip(*a))
J = "patJets_slimmedJets__PAT."; GJ = "recoGenJets_slimmedGenJets__PAT."; P4 = "obj.m_state.p4Polar_.fCoordinates."; CH = 8000; STEP = [4000]      # events per read; halved after a refusal by the server
isb = lambda i: ((np.abs(i) // 100) % 10 == 5) & (np.abs(i) > 500) & (np.abs(i) < 1000000) | ((np.abs(i) // 1000) % 10 == 5) & (np.abs(i) < 1000000)
def children(T, lo, hi):
    """child lists per event: 6 bytes, then for every particle a count and that many positions (4-byte big-endian)"""
    b = [k for k in T[G].itervalues(recursive=True) if k.name.endswith("dau.refVector_.keys_")][0]
    for x in range(lo, hi, STEP[0]):
        for d in b.array(uproot.AsJagged(uproot.AsDtype("u1")), entry_start=x, entry_stop=min(x + STEP[0], hi), library="ak"): yield ak.to_numpy(d).astype("u1")[6:].tobytes()
def work(a):
    rec, i, lo, uri, out = a; p = f"{out}/{i:04d}_{lo:07d}.npz"
    if os.path.exists(p): return i, lo, -1, 0
    for t in range(5):
        STEP[0] = max(500, 4000 >> t)
        try:
            with uproot.open(uri, timeout=90) as f:
                T = f["Events"]; hi = min(T.num_entries, lo + CH); R = []; g, j, q = {}, {}, {}
                if lo >= hi: return i, lo, 0, 0
                for k in ("fPt", "fEta", "fPhi"): j[k], nj = flat(T, J, J + P4 + k, lo, hi); q[k], nq = flat(T, GJ, GJ + P4 + k, lo, hi)
                for k in ("x", "y", "pt", "eta", "phi", "id", "st"): g[k], ng = flat(T, G, NG[k], lo, hi)
                D = children(T, lo, hi); og, oj, oq = (np.r_[0, np.cumsum(m)] for m in (ng, nj, nq)); bh = isb(g["id"])
                for e, raw in enumerate(D):
                    sel = [n for n in range(oq[e], oq[e + 1]) if 750 < q["fPt"][n] < 1500]; s = slice(og[e], og[e + 1])
                    if not sel or not bh[s].any(): continue
                    w = np.frombuffer(raw, ">u4").astype(int); at = []; o = 0
                    for _ in range(ng[e]): at.append(o); o += 1 + w[o]
                    assert o == len(w), "child list broken"
                    B = []; I = np.abs(g["id"][s]); r = np.hypot(g["x"][s], g["y"][s]); src = (g["st"][s] == 11) & (I > 100) & (r > 2.9); below = np.zeros(ng[e], bool); todo = list(np.flatnonzero(src))
                    while todo:                                                        # everything below a status 11 hadron made beyond 2.9 cm
                        o = at[todo.pop()]
                        for c in w[o + 1:o + 1 + w[o]]:
                            if not below[c]: below[c] = True; todo.append(c)
                    top = src & ~below; alike = np.isin(I, (30213, 30113, 100213, 100113, 213, 113, 30313, 30323, 20213, 10221, 325, 9010221, 9000221)) & (r > 2.9)
                    for m in np.flatnonzero(bh[s]):
                        c = w[at[m] + 1:at[m] + 1 + w[at[m]]]
                        if len(c) and not bh[s][c].any(): B.append((g["pt"][s][m], g["eta"][s][m], g["phi"][s][m], np.hypot(g["x"][s][c[0]] - g["x"][s][m], g["y"][s][c[0]] - g["y"][s][m]), len(c)))
                    for n in sel:
                        pt, et, ph = float(q["fPt"][n]), float(q["fEta"][n]), float(q["fPhi"][n]); b = [v for v in B if np.hypot(v[1] - et, dphi(v[2], ph)) < 0.2]; dr = np.hypot(j["fEta"][oj[e]:oj[e + 1]] - et, dphi(j["fPhi"][oj[e]:oj[e + 1]].astype("f8"), ph))
                        if not b or not len(dr) or dr.min() > 0.4: continue
                        h = max(b); near = np.hypot(g["eta"][s] - et, dphi(g["phi"][s].astype("f8"), ph)) < 0.4; K = (I == 311) & near; P_ = g["pt"][s]
                        R.append((lo + e, pt, et, j["fPt"][oj[e] + int(np.argmin(dr))], h[3], h[0], len(b), g["pt"][s][K & (r > 2.9)].sum() / pt, g["pt"][s][K & (r <= 2.9)].sum() / pt, P_[near & top & (I != 311)].sum() / pt, P_[K & (r > 2.9) & (top | (g["st"][s] != 11))].sum() / pt, P_[near & alike].sum() / pt))
                traffic("k5b", f.file.source.num_requested_bytes)
            np.savez(p + ".tmp.npz", r=np.array(R, "f8").reshape(-1, 12), n=hi - lo); os.replace(p + ".tmp.npz", p); return i, lo, hi - lo, len(R)
        except Exception as e: err = repr(e)[:200]; print("RETRY", i, lo, t, err, flush=True); time.sleep(4)
    return i, lo, 0, "FAILED " + err
if __name__ == "__main__":
    npr, nmax, rec = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]; t = time.time(); fl = files(rec); per = sum(s for _, s in fl) / record(rec)["distribution"]["number_events"]; out = f"{W}/coord/k5b/{rec}"; os.makedirs(out, exist_ok=True); n = 0; jobs = []; done = 0
    for i, (u, s) in enumerate(fl):
        if n >= nmax: break
        n += s / per; jobs += [(rec, i, lo, u, out) for lo in range(0, int(s / per * 1.15) + CH, CH)]
    with mp.get_context("spawn").Pool(npr, maxtasksperchild=6) as P:
        for r in P.imap_unordered(work, jobs): done += 1; print(r, f"{done}/{len(jobs)} {time.time()-t:.0f}s traffic {traffic_total():.1f} GB", flush=True)
    print("K5B_DONE", flush=True)
