"""The flavour differences once more, from NanoAOD files and without any code of jetscope (cases/20_from_other_files)

python verify/from_nanoaod.py read OUT RECORD EVENTS [PROCESSES]     sums per block from the last files of a public record (network, uproot, awkward)
python verify/from_nanoaod.py pack OUT                               the sums of all records into tables/nanoaod.npz
python verify/from_nanoaod.py                                        Herwig 7 minus Pythia 8 from tables/nanoaod.npz, against the tables of jetscope (numpy only)
"""
import json
import math
import multiprocessing as mp
import os
import sys
import time
import urllib.request

import numpy as np

os.environ.setdefault("XRD_NETWORKSTACK", "IPv4")
EDGES = np.array([50, 60, 70, 85, 100, 125, 150, 200, 300, 400, 500, 650, 1000.])
KINDS, BLOCKS, STEP = ("uds", "gluon", "c", "b"), 40, 50000
JETS = ["GenJet_pt", "GenJet_eta", "GenJet_phi", "GenJet_hadronFlavour", "Jet_pt", "Jet_eta", "Jet_phi", "GenDressedLepton_pt", "GenDressedLepton_eta", "GenDressedLepton_phi"]
PARTONS = ["LHEPart_pt", "LHEPart_eta", "LHEPart_phi", "LHEPart_pdgId"]      # the hard event, written by POWHEG for both programs: 2 incoming, extra parton, b, anti-b, 4 from the W bosons
WEB = ("root://eospublic.cern.ch//eos", "http://opendata.cern.ch/eos")


def distance(ak, a, b):
    """[event][a][b]"""
    p = ak.cartesian({"a": a, "b": b}, nested=True)
    return np.hypot(p.a.eta - p.b.eta, (p.a.phi - p.b.phi + np.pi) % (2 * np.pi) - np.pi)


def closest(ak, a, b, value):
    """Distance from each a to its closest b, and value of that b"""
    d = distance(ak, a, b)
    i = ak.argmin(d, axis=2, keepdims=True)
    v = ak.cartesian({"a": a.pt * 0, "v": value}, nested=True).v
    return ak.fill_none(ak.firsts(d[i], axis=2), 99.0), ak.fill_none(ak.firsts(v[i], axis=2), 0)


def one(job):
    url, lo, hi, top = job
    import awkward as ak
    import uproot
    for attempt in range(5):
        try:
            with uproot.open(url.replace(*WEB) if attempt % 2 == 0 else url, timeout=120) as f:
                t = f["Events"].arrays(JETS + (PARTONS if top else []), entry_start=lo, entry_stop=hi)
            break
        except Exception as e:
            print("retry", repr(e)[:120], flush=True)
            time.sleep(5 * (attempt + 1))
    else:
        return None
    n = len(t)
    pick = lambda name, *k: ak.zip({x: t[f"{name}_{x}"] for x in ("pt", "eta", "phi") + k})
    g = pick("GenJet")
    g["hadron"], g["number"] = t.GenJet_hadronFlavour, ak.local_index(t.GenJet_pt)
    g = g[(abs(g.eta) < 1.3) & (g.pt > EDGES[0]) & (g.pt < EDGES[-1])]
    lepton = pick("GenDressedLepton")
    d = distance(ak, g, lepton)
    heavy = ak.any((d < 0.4) & (ak.cartesian({"a": g.pt, "b": lepton.pt}, nested=True).b > 0.5 * g.pt), axis=2)
    g = g[~ak.fill_none(heavy, False)]
    r = pick("Jet")
    dr, pt = closest(ak, g, r, r.pt)
    y = pt / g.pt
    kind = ak.where(g.hadron == 5, 3, ak.where(g.hadron == 4, 2, -1))
    if top:
        h = pick("LHEPart", "pdgId")
        place, many = ak.local_index(h.pt), ak.num(h.pt)
        q = h[(place >= many - 4) & (abs(h.pdgId) <= 4)]
        x = h[(place == 2) & (many == 9) & (h.pt > 20)]
        (dq, iq), (dx, ix) = closest(ak, g, q, abs(q.pdgId)), closest(ak, g, x, abs(x.pdgId))
        light = kind < 0
        kind = ak.where(light & (dq < 0.25) & (iq >= 1) & (iq <= 3), 0, kind)
        kind = ak.where(light & (dq > 0.4) & (dx < 0.25) & (ix == 21), 1, kind)
    good = (dr < 0.2) & (y > 0.3) & (y < 2) & (kind >= 0)
    event = np.repeat(np.arange(lo, hi), ak.to_numpy(ak.num(g[good].pt)))
    flat = lambda a: ak.to_numpy(ak.flatten(a[good]))
    k, c, v = flat(kind).astype(int), np.digitize(flat(g.pt), EDGES[1:-1]), flat(y).astype(float)
    out = np.zeros((BLOCKS, len(KINDS), len(EDGES) - 1, 2))
    np.add.at(out[..., 0], (event // 50 % BLOCKS, k, c), 1)
    np.add.at(out[..., 1], (event // 50 % BLOCKS, k, c), v)
    return n, out


def read(folder, number, events, processes=3):
    import uproot
    meta = json.load(urllib.request.urlopen(f"https://opendata.cern.ch/api/records/{number}", timeout=120))["metadata"]
    urls = [f["uri"] for i in meta["_file_indices"] for f in i["files"]][::-1]
    jobs, left, used = [], events, []
    for u in urls:
        if left <= 0:
            break
        with uproot.open(u.replace(*WEB), timeout=120) as f:
            n = f["Events"].num_entries
        used.append(u)
        for lo in range(0, min(n, left), STEP):
            jobs.append((u, lo, min(lo + STEP, n), meta["title"].startswith("/TT")))
        left -= n
    total, seen, start = 0, 0, time.time()
    with mp.get_context("spawn").Pool(processes, maxtasksperchild=4) as pool:
        for i, x in enumerate(pool.imap_unordered(one, jobs), 1):
            if x is None:
                print("LOST A PIECE", flush=True)
                continue
            seen, total = seen + x[0], total + x[1]
            print(f"{number} {i}/{len(jobs)} {time.time() - start:.0f} s", flush=True)
    np.savez_compressed(os.path.join(folder, f"{number}.npz"), sums=total, events=seen, files=used)
    print("READ_DONE", number, seen, "events", total[..., 0].sum((0, 2)).astype(int).tolist(), "jets", KINDS, flush=True)


HERE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tables")
WAYS = {"67841": .457, "67993": .438, "67801": .105}      # Pythia top pairs come apart by the decay of the W bosons: share of each
COMPARED = [("top pairs", kind, lo, hi) for kind in ("b", "uds", "gluon") for lo, hi in ((50, 100), (100, 200), (200, 300))] + [("multijet", "b", 300, 500), ("multijet", "b", 500, 1000)]


def pack(folder):
    raw = {}
    for n in ("68047", "63077", "63079", *WAYS):
        with np.load(os.path.join(folder, n + ".npz")) as f:
            raw[n] = f["sums"], int(f["events"])
    whole = sum(raw[n][1] for n in WAYS)
    pythia = sum(raw[n][0] * share * whole / raw[n][1] for n, share in WAYS.items())
    np.savez_compressed(os.path.join(HERE, "nanoaod.npz"), herwig_tt=raw["68047"][0], pythia_tt=pythia, herwig_mj=raw["63077"][0], pythia_mj=raw["63079"][0])
    print({n: v[1] for n, v in raw.items()}, "events")


def difference(herwig, pythia):
    """[block, momentum step, (jets, response sum)] of both programs: difference of the mean response in percent at the momentum spectrum of Herwig, and its error"""
    def value(h, p):
        w = h[:, 0] / h[:, 0].sum()
        return 100 * (w @ (h[:, 1] / h[:, 0]) - w @ (p[:, 1] / p[:, 0]))
    h, p, var = herwig.sum(0), pythia.sum(0), 0
    for left in ([value(h - x, p) for x in herwig], [value(h, p - x) for x in pythia]):
        var += (len(left) - 1) / len(left) * ((np.array(left) - np.mean(left)) ** 2).sum()
    return value(h, p), math.sqrt(var)


def new(sample, kind, lo, hi):
    with np.load(os.path.join(HERE, "nanoaod.npz")) as f:
        s = "tt" if sample == "top pairs" else "mj"
        cells = (EDGES[:-1] >= lo) & (EDGES[1:] <= hi)
        return difference(*(f[f"{p}_{s}"][:, KINDS.index(kind)][:, cells] for p in ("herwig", "pythia")))


def old(sample, kind, lo, hi):
    """The same number from the tables made from MiniAOD (columns 0 to 9: momentum step, 67: response)"""
    edges = np.array([50, 60, 70, 85, 100, 125, 150, 200, 300, 500, 1000])
    name, label = ("hi", 5) if sample == "multijet" else {"b": ("tt", 5), "uds": ("tl", 1), "gluon": ("tl", 21)}[kind]
    cells = np.flatnonzero((edges[:-1] >= lo) & (edges[1:] <= hi))
    with np.load(os.path.join(HERE, f"flavours_{name}.npz")) as f:
        return difference(*(np.stack([f[f"{p}_{label}"][:, cells, cells], f[f"{p}_{label}"][:, cells, 67]], 2) for p in ("herwig", "pythia")))


def probability(x, n):
    """Chance that a chi-square with n (odd) degrees of freedom is larger than x"""
    if n % 2 == 0:
        raise ValueError("odd numbers only")
    q, term = math.erfc(math.sqrt(x / 2)), math.sqrt(2 * x / math.pi) * math.exp(-x / 2)
    for k in range(3, n + 1, 2):
        q, term = q + term, term * x / k
    return q


def result(show=True):
    rows, chi, say = [], 0, print if show else (lambda *x: None)
    say("Herwig 7 minus Pythia 8, percent of the response    MiniAOD, jetscope    NanoAOD, this file    difference in errors")
    for c in COMPARED:
        (a, da), (b, db) = old(*c), new(*c)
        pull = (b - a) / math.hypot(da, db)
        chi += pull ** 2
        rows.append((a, da, b, db, pull))
        say(f"{c[1]:5s} jets, {c[0]:9s} {c[2]:4d} to {c[3]:4d} GeV        {a:+.2f} +- {da:.2f}        {b:+.2f} +- {db:.2f}        {pull:+.1f}")
    p, worst = probability(chi, len(rows)), max(abs(r[4]) for r in rows)
    say(f"chi-square {chi:.1f} for {len(rows)} numbers, probability {p:.2f}, largest difference {worst:.1f} errors:", "AGREES" if p > .05 and worst < 3 else "DISAGREES")
    return rows, chi, p, worst


if __name__ == "__main__":
    if len(sys.argv) == 1:
        result()
    elif sys.argv[1] == "pack":
        pack(sys.argv[2])
    else:
        os.makedirs(sys.argv[2], exist_ok=True)
        read(sys.argv[2], sys.argv[3], int(sys.argv[4]), *map(int, sys.argv[5:]))
