"""D1: python d1_result.py COLLIDE GOLDEN (dry | judge)     rules in PREREG.md. dry: Pythia only, no data and no Herwig yield is printed."""
import glob
import json
import sys

import numpy as np
from scipy.stats import chi2

BINS = np.array([70, 100, 150, 200, 300])
WINDOW = {"K": (0.4976, 0.015), "L": (1.1157, 0.006)}
BLOCKS = 40
SETS = {"data": [("30508", 1.0)], "pythia": [("63139", 6425.0), ("63078", 1117.0), ("63094", 108.3)], "herwig": [("63137", 5.895), ("63076", 1.017), ("63092", 0.08203)]}     # cross sections of the records; only the ratio inside a program matters


def dphi(a, b):
    return (a - b + np.pi) % (2 * np.pi) - np.pi


def certified(golden, run, lumi):
    ok = np.zeros(len(run), bool)
    for r in np.unique(run):
        m = run == r
        for lo, hi in golden.get(str(r), []):
            ok |= m & (lumi >= lo) & (lumi <= hi)
    return ok


class Sample:
    """Probe jets and visible candidates; every event has a weight and a block."""

    def __init__(self, folder, name, golden, half=None):
        self.jets, self.v0, self.read = [], {"K": [], "L": []}, 0
        first = 0
        for record, xs in SETS[name]:
            paths = sorted(glob.glob(f"{folder}/{record}/c_*.npz"))
            total = sum(int(np.load(p)["events"]) for p in paths)
            for i, p in enumerate(paths):
                self.one(dict(np.load(p)), xs / total * 1e4, first + i, golden if name == "data" else None, half)
            first += len(paths)
            self.read += total
        cat = lambda rows: {k: np.concatenate([r[k] for r in rows]) for k in rows[0]}
        self.jets, self.v0 = cat(self.jets), {t: cat(v) for t, v in self.v0.items()}
        if name == "data":
            self.jets["w"][:] = 1
            for v in self.v0.values():
                v["w"][:] = 1

    def one(self, d, weight, number, golden, half):
        n = len(d["event.run"])
        if n == 0:
            return
        event = np.arange(n)
        good = np.ones(n, bool) if golden is None else certified(golden, d["event.run"], d["event.lumi"])
        if half is not None:
            good &= event % 2 == half
        block = (number * 7 + event // 3) % BLOCKS
        j = {k[4:]: v for k, v in d.items() if k.startswith("jet.")}
        e = j["event"]
        lead = np.zeros(n) - 1
        np.maximum.at(lead, e, j["pt"])
        starts = np.searchsorted(e, np.arange(n + 1))
        near = np.zeros(len(e), bool)
        for a, b in zip(starts[:-1], starts[1:]):
            r = np.hypot(j["eta"][a:b, None] - j["eta"][None, a:b], dphi(j["phi"][a:b, None], j["phi"][None, a:b]))
            np.fill_diagonal(r, 9)
            near[a:b] = ((r < 0.8) & (j["pt"][None, a:b] > 30)).any(1)
        total = np.maximum(sum(j[k] for k in ("e_charged", "e_neutral", "e_photon", "e_electron", "e_muon")), 1e-6)
        ident = (j["e_neutral"] / total < 0.9) & (j["e_photon"] / total < 0.9) & (j["e_charged"] / total > 0)
        ok = good[e] & (j["pt"] < lead[e]) & (j["pt"] > BINS[0]) & (j["pt"] < BINS[-1]) & (np.abs(j["eta"]) < 1.3) & ident & ~near
        index = np.flatnonzero(ok)
        ev = e[index]
        self.jets.append({"pt": j["pt"][index], "block": block[ev], "w": np.full(len(ev), weight), "vertices": d["event.vertices"][ev], "file": np.full(len(ev), number)})
        by_event = {}
        for row, k in enumerate(ev):
            by_event.setdefault(int(k), []).append(row)
        for t in "KL":
            v = {k[2:]: x for k, x in d.items() if k.startswith(t + ".")}
            i = v["event"]
            x, y = v["x"] - d["event.vx"][i], v["y"] - d["event.vy"][i]
            radius = np.hypot(x, y)
            back = v["z"] - radius * np.sinh(v["eta"]) - d["event.vz"][i]
            use = np.flatnonzero((v["pt"] > 1) & (v["pt"] < 10) & (radius > 0.5) & (radius < 20) & (np.abs(back) < 0.5))
            rows = []
            for c in use:
                for row in by_event.get(int(i[c]), ()):
                    q = index[row]
                    if np.hypot(j["eta"][q] - v["eta"][c], dphi(j["phi"][q], v["phi"][c])) < 0.4:
                        rows.append((c, row))
            r = np.array(rows, int).reshape(-1, 2)
            c, row = r[:, 0], r[:, 1]
            q = index[row]
            self.v0[t].append({"jetpt": j["pt"][q], "block": block[ev[row]], "w": np.full(len(c), weight), "vertices": d["event.vertices"][ev[row]], "file": np.full(len(c), number), "pt": v["pt"][c], "mass": v["mass"][c], "radius": radius[c], "life": v["mass"][c] * radius[c] / v["pt"][c]})


def yields(s, t, pick_v=None, pick_j=None):
    """[blocks, momentum bins]: weighted candidates after sideband subtraction, and weighted jets."""
    v, j = s.v0[t], s.jets
    mass, width = WINDOW[t]
    off = np.abs(v["mass"] - mass)
    w = np.where(off < width, 1.0, np.where((off > 1.5 * width) & (off < 2.5 * width), -1.0, 0.0)) * v["w"]
    if pick_v is not None:
        w = w * pick_v(v)
    if pick_j is not None:
        w = w * pick_j(v)
    a, b = np.zeros((BLOCKS, len(BINS) - 1)), np.zeros((BLOCKS, len(BINS) - 1))
    np.add.at(a, (v["block"], np.digitize(v["jetpt"], BINS[1:-1])), w)
    np.add.at(b, (j["block"], np.digitize(j["pt"], BINS[1:-1])), j["w"] if pick_j is None else j["w"] * pick_j(j))
    return a, b


def ratio(top, bottom, t="K", shape=None, pick_v=None, pick_j=None, pick_top=None):
    """Yield per jet, top over bottom, both weighted to the momentum spectrum `shape`. Jackknife error."""
    (ta, tb), (ba, bb) = yields(top, t, pick_v, pick_top or pick_j), yields(bottom, t, pick_v, pick_j)
    f = shape / shape.sum()
    Y = lambda a, b: float((a.sum(0) / b.sum(0)) @ f)
    y1, y0 = Y(ta, tb), Y(ba, bb)
    left1 = np.array([Y(np.delete(ta, k, 0), np.delete(tb, k, 0)) for k in range(BLOCKS)]) / y0
    left0 = y1 / np.array([Y(np.delete(ba, k, 0), np.delete(bb, k, 0)) for k in range(BLOCKS)])
    err = np.sqrt(sum((BLOCKS - 1) / BLOCKS * ((x - x.mean()) ** 2).sum() for x in (left1, left0)))
    return y1 / y0, err, y1, y0


def peak(s, t="K"):
    v = s.v0[t]
    m, w = v["mass"], v["w"]
    lo, width = WINDOW[t]
    c = np.histogram(m, bins=41, range=(lo - 2.5 * width, lo + 2.5 * width), weights=w)
    x, y = (c[1][1:] + c[1][:-1]) / 2, c[0]
    y = y - np.median(np.r_[y[:7], y[-7:]])
    core = np.abs(x - lo) < width
    mean = (x[core] * y[core]).sum() / y[core].sum()
    return 1000 * mean, 1000 * np.sqrt(max(((x[core] - mean) ** 2 * y[core]).sum() / y[core].sum(), 0))


SHORT = lambda v: (v["radius"] < 4) * 1.0
LIFE = {"K": [0.1, 0.5, 1.0, 1.8, 4.0], "L": [0.2, 0.8, 1.6, 3.0, 8.0]}


def main():
    folder, golden, mode = sys.argv[1], json.load(open(sys.argv[2])), sys.argv[3]
    py = Sample(folder, "pythia", golden)
    print(f"pythia: {py.read} events read, {len(py.jets['pt'])} probe jets, {len(py.v0['K']['pt'])} and {len(py.v0['L']['pt'])} candidates in jets; peak {peak(py)[0]:.2f}, width {peak(py)[1]:.2f} MeV")
    flat = yields(py, "K")[1].sum(0)
    a, b = Sample(folder, "pythia", golden, 0), Sample(folder, "pythia", golden, 1)
    for t in "KL":
        r, e, y1, y0 = ratio(a, b, t, flat, SHORT)
        print(f"null, Pythia halves, {t}: {r:.3f} +- {e:.3f}   ({y0:.4f} per jet)")
    if mode != "judge":
        return
    da, he = Sample(folder, "data", golden), Sample(folder, "herwig", golden)
    shape = yields(da, "K")[1].sum(0)
    for name, s in (("data", da), ("herwig", he)):
        print(f"{name}: {s.read} events read, {len(s.jets['pt'])} probe jets, {len(s.v0['K']['pt'])} and {len(s.v0['L']['pt'])} candidates; peak {peak(s)[0]:.2f}, width {peak(s)[1]:.2f} MeV; mean vertices {np.average(s.jets['vertices'], weights=s.jets['w']):.1f}")
    print(f"mean vertices in Pythia {np.average(py.jets['vertices'], weights=py.jets['w']):.1f}")
    out = {}
    for t in "KL":
        for name, s in (("data", da), ("herwig", he)):
            r, e, y1, y0 = ratio(s, py, t, shape, SHORT)
            out[t, name] = (r, e)
            print(f"{t} {name}/pythia: {r:.3f} +- {e:.3f}   ({y1:.4f} and {y0:.4f} per jet)")
            r, e, *_ = ratio(s, py, t, shape, lambda v: (v["radius"] >= 4) * 1.0)
            print(f"   radius 4 to 20 cm: {r:.3f} +- {e:.3f}")
            row = [ratio(s, py, t, shape, lambda v, lo=lo, hi=hi: ((v["life"] > lo) & (v["life"] <= hi)) * 1.0)[:2] for lo, hi in zip(LIFE[t][:-1], LIFE[t][1:])]
            w = np.array([1 / x[1] ** 2 for x in row])
            m = sum(x[0] * k for x, k in zip(row, w)) / w.sum()
            c = sum((x[0] - m) ** 2 * k for x, k in zip(row, w))
            print("   by proper decay length " + ", ".join(f"{x[0]:.2f} +- {x[1]:.2f}" for x in row) + f"; chi2 {c:.1f} for {len(row) - 1}, probability {chi2.sf(c, len(row) - 1):.3f}")
    cut = np.median(da.jets["vertices"])
    for label, f in (("few vertices", lambda x: (x["vertices"] <= cut) * 1.0), ("many vertices", lambda x: (x["vertices"] > cut) * 1.0)):
        r, e, *_ = ratio(da, py, "K", shape, SHORT, f)
        print(f"K data/pythia, {label} (cut {cut:.0f}): {r:.3f} +- {e:.3f}")
    mid = np.median(da.jets["file"])
    for label, f in (("early files", lambda x: (x["file"] <= mid) * 1.0), ("late files", lambda x: (x["file"] > mid) * 1.0)):
        r, e, *_ = ratio(da, py, "K", shape, SHORT, None, f)
        print(f"K data/pythia, {label}: {r:.3f} +- {e:.3f}")
    (rd, ed), (rh, eh) = out["K", "data"], out["K", "herwig"]
    pull = lambda r, e: abs(rd - r) / np.hypot(np.hypot(ed, 0.10 * rd), e)
    from_p, from_h = pull(1, 0), pull(rh, eh)
    verdict = {(False, True): "DATA PREFER PYTHIA", (True, False): "DATA PREFER HERWIG", (True, True): "NEITHER", (False, False): "OPEN"}[(from_p > 2, from_h > 2)]
    print(f"position between Pythia (0) and Herwig (1): {(rd - 1) / (rh - 1):+.2f}; distance {from_p:.1f} errors from Pythia, {from_h:.1f} from Herwig")
    print("VERDICT", verdict)


if __name__ == "__main__":
    main()
