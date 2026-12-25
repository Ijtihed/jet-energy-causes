"""e2_partons.py RECORD PROCESSES    for the pieces in scope/RECORD: quarks of the W decays and the extra parton of the hard event, matched to the stored jets.
scope_e2/RECORD/PIECE.npz: per jet w_id, w_dr (nearest W quark), x_id, x_dr (extra parton); per piece: events, W bosons that decay to quarks (by pair), W bosons, events with an extra parton"""
import glob, json, multiprocessing as mp, os, sys, time
os.environ["XRD_NETWORKSTACK"] = "IPv4"
sys.path.insert(0, "demo")
import awkward as ak, numpy as np, uproot
from jetscope import read as R
PIECE, ID, ST = 4000, "obj.m_state.pdgId_", "obj.m_state.status_"


def event_partons(i, s, x, y, z, pt):
    """indices of: the W quarks (pairs whose momenta add up to a W, first pair per sign), the extra parton; and the number of W signs seen"""
    a, quarks, seen = np.abs(i), [], 0
    top = np.flatnonzero(a == 6); extra = -1
    if len(top) and top[0] + 2 < len(i):
        k = top[0] + 2                      # the extra parton directly follows the two tops of the hard process
        if a[k - 1] == 6 and (a[k] <= 5 or a[k] == 21) and s[k] in (11, 23) and pt[k] > 20: extra = k
    for sign in (24, -24):
        w = np.flatnonzero(i == sign)
        if not len(w): continue
        seen += 1; q, r = np.flatnonzero((i > 0) & (a <= 5) & (pt > 1)), np.flatnonzero((i < 0) & (a <= 5) & (pt > 1))
        if not (len(q) and len(r)): continue
        d = np.max([np.abs(c[q][:, None, None] + c[r][None, :, None] - c[w][None, None, :]) for c in (x, y, z)], axis=0).min(2); d[(a[q][:, None] + a[r][None, :]) % 2 == 0] = 99
        j, k = np.nonzero(d < 1)
        if len(j): m = np.argmin(np.maximum(q[j], r[k])); quarks += [q[j[m]], r[k[m]]]
    return quarks, extra, seen


def partons(tree, lo, hi):
    """per event: (id, eta, phi) of the W quarks and of the extra parton"""
    q = R.four(tree, R.PRUNED, lo, hi); q["id"], q["status"] = R.read(tree, R.PRUNED, ID, lo, hi), R.read(tree, R.PRUNED, ST, lo, hi)
    n = ak.to_numpy(ak.num(q["id"])); end = np.cumsum(n); f = {k: ak.to_numpy(ak.flatten(v)) for k, v in q.items()}; f["eta"] = np.clip(f["eta"].astype("f8"), -30, 30); f["pt"] = f["pt"].astype("f8"); f["id"] = f["id"].astype(int)
    x, y, z = f["pt"] * np.cos(f["phi"]), f["pt"] * np.sin(f["phi"]), f["pt"] * np.sinh(f["eta"]); out, seen = [], 0
    for a, b in zip(end - n, end):
        w, e, s = event_partons(f["id"][a:b], f["status"][a:b], x[a:b], y[a:b], z[a:b], f["pt"][a:b]); seen += s
        out.append(([(abs(f["id"][a + k]), f["eta"][a + k], f["phi"][a + k]) for k in w], [(abs(f["id"][a + e]), f["eta"][a + e], f["phi"][a + e])] if e >= 0 else []))
    return out, seen


def nearest(jet, event, lists):
    i, d = np.zeros(len(event), "i2"), np.full(len(event), 99.0, "f4")
    for k, (e, eta, phi) in enumerate(zip(event, jet["eta"], jet["phi"])):
        for q in lists[e]:
            r = np.hypot(eta - q[1], R.dphi(phi, q[2]))
            if r < d[k]: i[k], d[k] = q[0], r
    return i, d


def work(job):
    path, url, out = job; lo0 = int(os.path.basename(path)[5:12])
    if os.path.exists(out): return out, "there"
    with np.load(path) as z: jet = {"eta": z["jet.gen_eta"], "phi": z["jet.gen_phi"]}; event, n = z["jet.event"], int(z["events"])
    for attempt in range(5):
        try:
            with uproot.open(url, timeout=90) as f:
                t, rows, count, step = f["Events"], [], np.zeros(4), PIECE >> attempt
                for lo in range(lo0, lo0 + n, step):
                    hi = min(lo + step, lo0 + n); p, seen = partons(t, lo, hi); m = (event >= lo) & (event < hi); j = {k: v[m] for k, v in jet.items()}
                    rows.append(nearest(j, event[m] - lo, [a for a, _ in p]) + nearest(j, event[m] - lo, [a for _, a in p])); count += [hi - lo, sum(len(a) for a, _ in p) // 2, seen, sum(len(a) for _, a in p)]
            a = [np.concatenate(v) for v in zip(*rows)]; np.savez_compressed(out + ".tmp.npz", w_id=a[0], w_dr=a[1], x_id=a[2], x_dr=a[3], count=count); os.replace(out + ".tmp.npz", out); return out, count.tolist()
        except Exception as e: print("retry", out, attempt, repr(e)[:200], flush=True); time.sleep(3 * (attempt + 1))
    return out, "FAILED"


if __name__ == "__main__":
    r, n = sys.argv[1], int(sys.argv[2]); os.makedirs(f"scope_e2/{r}", exist_ok=True); files = json.load(open(f"scope/{r}/source.json"))["files"]; import urllib.request
    m = json.load(urllib.request.urlopen(f"https://opendata.cern.ch/api/records/{r}", timeout=120))["metadata"]; order = [f["uri"] for i in m["_file_indices"] for f in i["files"]]
    jobs = [(p, order[int(os.path.basename(p)[:4])], f"scope_e2/{r}/{os.path.basename(p)}") for p in sorted(glob.glob(f"scope/{r}/[0-9]*.npz")) if ".tmp" not in p]; assert all(j[1] in files for j in jobs); s = time.time()
    if len(sys.argv) > 3: jobs = jobs[:int(sys.argv[3])]
    with mp.get_context("spawn").Pool(n, maxtasksperchild=4) as pool:
        for k, (p, c) in enumerate(pool.imap_unordered(work, jobs), 1): print(f"{k}/{len(jobs)} {os.path.basename(p)} {c} {time.time() - s:.0f}s", flush=True)
    print("E2_DONE", flush=True)
