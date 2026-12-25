"""A small blind test: public Herwig 7 jets against public Pythia 8 jets, with hidden changes drawn by a random generator and marks given by a program.

python -m jetscope.exam make A B OUT KEY SEED        12 pairs in OUT/pairs, one untouched pair p00, the truth in KEY (its check sum is printed)
python -m jetscope.exam program OUT                  the answers of the program without AI (jetscope.look), written to OUT/program.json
python -m jetscope.exam mark KEY ANSWERS             marks a file of answers, in the form described in benchmark/small_test/PROMPT.md

A change happens in the chain after the generator: detector, reconstruction, calibration, data handling. 3 pairs have none, 5 have one, 4 have two, and in
2 of these 4 the two cancel in the mean response. How strong a change is, is drawn too: 6 to 12 standard errors for somebody who knows exactly what to test
in the response. Every jet is used once, so nothing can be learned by matching jets between pairs. All files hold the same number of jets.
"""
import hashlib
import json
import os
import sys

import numpy as np

from .table import load

JETS, SPARE, SPREAD = 19000, 2600, 0.135
E = ("charged", "neutral", "photon", "electron", "muon")
SPECIES = {"protons": ((2212,), "charged"), "charged kaons": ((321,), "charged"), "neutrons": ((2112,), "neutral"), "K0_L": ((130,), "neutral")}
DECAYED = {"charm hadrons": (411, 421, 431, 4122), "K*": (313, 323), "rho": (113, 213)}
KINDS = ("energy", "momentum", "GeV", "species", "decayed", "smear", "lost", "repeated", "small values")
SHIFTS = KINDS[:5]
PLAN = [()] * 3 + [("any",)] * 5 + [("any", "any")] * 2 + [("shift", "cancel")] * 2
DOMAIN = {"gen_pt": (50, 300), "gen_eta": (-1.3, 1.3), "gen_phi": (-np.pi, np.pi), "row": (0, 1), "gen_isolation": (0.4, 3), "response": (0.3, 2)}


# ---- changes -----------------------------------------------------------------------------------------------------------------------------
def total(j):
    return sum(j["reco_e_" + k] for k in E)


def follow(j, new, kind=None):
    """The jets get a new momentum. The raw energies move with it: one kind takes the change (and charged what is left), or all by the same factor."""
    f, old = new / j["reco_pt"], total(j)
    if kind:
        change = (f - 1) * old
        first = np.maximum(j["reco_e_" + kind] + change, 0) - j["reco_e_" + kind]
        j["reco_e_" + kind] = j["reco_e_" + kind] + first
        j["reco_e_charged"] = np.maximum(j["reco_e_charged"] + change - first, 0)
    else:
        for k in E:
            j["reco_e_" + k] = j["reco_e_" + k] * f
    j["reco_pt"] = new


def slice_of(rng, j, columns):
    """A region of one column: mask, description"""
    c = str(rng.choice(columns))
    x = np.arange(len(j["gen_pt"])) / JETS if c == "row" else j[c]
    if c == "gen_phi":
        lo, side = rng.uniform(-3.0, 2.4), int(rng.choice([-1, 1]))
        hi = lo + rng.uniform(.35, .7)
        return (x > lo) & (x < hi) & (j["gen_eta"] * side > 0), dict(column=c, **{"from": lo, "to": hi}, eta="above 0" if side > 0 else "below 0")
    if c == "hadron_flavour":
        v = int(rng.choice([4, 5]))
        return x == v, dict(column=c, **{"from": v, "to": v})
    if c == "gen_eta":
        lo = rng.uniform(-1.3, .7)
        hi = min(lo + rng.uniform(.4, .8), 1.3)
    elif c == "row":
        lo = rng.uniform(.05, .7)
        hi = lo + rng.uniform(.1, .25)
    elif c == "gen_pt":
        lo = float(np.exp(rng.uniform(np.log(50), np.log(120))))
        hi = min(lo * rng.uniform(1.3, 1.8), 300)
    else:
        lo, hi = DOMAIN[c][0], rng.uniform(.8, 1.2)
    return (x > lo) & (x < hi), dict(column=c, **{"from": lo, "to": hi})


def share(j, p, ids, final, beyond=0.0):
    m = np.isin(p["id"], ids) & (p["final"] == final) & (final | (p["r"] >= beyond))
    return np.bincount(p["jet"][m], p["share"][m], len(j["gen_pt"]))


def draw(rng, j, p, kind, strength, cancel=None):
    """Applies one change to the jets. Returns its description, or None if the size would be implausible. cancel: mean change of the response to undo."""
    sign = float(rng.choice([-1, 1])) if cancel is None else -np.sign(cancel)

    def size(effect, limit):      # effect: change of the response per unit; the size that gives the wanted strength, or that undoes `cancel`
        s = SPREAD * strength * np.sqrt(2 / (JETS * (effect ** 2).mean())) if cancel is None else abs(cancel / effect.mean())
        got = s / SPREAD * np.sqrt(JETS * (effect ** 2).mean() / 2)
        return (sign * s, got) if s <= limit and 6 <= got <= 25 else (None, got)

    if kind == "energy":
        what = str(rng.choice(E[:3]))
        here, where = slice_of(rng, j, ("gen_phi", "gen_eta", "row"))
        s, got = size(here * j["reco_e_" + what] / total(j) * j["reco_pt"] / j["gen_pt"], .65)
        if s is None:
            return None
        old = total(j)
        j["reco_e_" + what] = j["reco_e_" + what] * np.where(here, 1 + s, 1)
        j["reco_pt"] = j["reco_pt"] * total(j) / old
        return dict(object=what + " energy", where=where, form="factor", size=1 + s, strength=got)
    if kind == "momentum":
        here, where = slice_of(rng, j, ("gen_pt", "gen_eta", "row", "gen_isolation", "hadron_flavour"))
        s, got = size(here * j["reco_pt"] / j["gen_pt"], .15)
        if s is None:
            return None
        follow(j, j["reco_pt"] * np.where(here, 1 + s, 1))
        return dict(object="jet momentum", where=where, form="factor", size=1 + s, strength=got)
    if kind == "GeV":
        s, got = size(1 / j["gen_pt"], 2.5)
        if s is None:
            return None
        follow(j, j["reco_pt"] + s)
        return dict(object="jet momentum", where=dict(column="all"), form="GeV", size=s, strength=got)
    if kind in ("species", "decayed"):
        name = str(rng.choice(list(SPECIES if kind == "species" else DECAYED)))
        beyond = float(rng.uniform(.3, 1.2)) if name == "charm hadrons" else 0.0
        x = share(j, p, SPECIES[name][0], True) if kind == "species" else share(j, p, DECAYED[name], False, beyond)
        s, got = size(x, .7)
        if s is None:
            return None
        follow(j, np.maximum(j["reco_pt"] + s * x * j["gen_pt"], 1), SPECIES[name][1] if kind == "species" else None)
        return dict(object="species", where=dict(column="species", species=name, beyond_cm=beyond), form="per share", size=s, strength=got)
    if kind == "smear":
        s, whole = rng.uniform(.07, .1), rng.random() < .5
        here, where = (np.ones(len(j["gen_pt"]), bool), dict(column="all")) if whole else slice_of(rng, j, ("gen_eta",))
        follow(j, np.maximum(j["reco_pt"] * np.where(here, rng.normal(1, s, len(here)), 1), 1))
        return dict(object="resolution", where=where, form="smear", size=s, strength=s ** 2 / SPREAD ** 2 * np.sqrt(JETS * here.mean() / 4))
    if kind == "small values":
        what, cut = str(rng.choice(["neutral", "photon"])), rng.uniform(2, 5)
        low, old = j["reco_e_" + what] / np.cosh(j["reco_eta"]) < cut, total(j)
        j["reco_e_" + what] = np.where(low, 0, j["reco_e_" + what])
        j["reco_pt"] = j["reco_pt"] * total(j) / old
        return dict(object=what + " energy", where=dict(column="small values", **{"from": 0.0, "to": cut}), form="set to zero", size=0.0, strength=None)
    if kind == "lost":
        cut, q = rng.uniform(.7, .85), rng.uniform(.35, .6)
        lost = (j["reco_pt"] / j["gen_pt"] < cut) & (rng.random(len(j["gen_pt"])) < q)
        return dict(object="missing jets", where=dict(column="response", **{"from": .3, "to": cut}), form="fraction", size=q, strength=None, keep=~lost)
    f = rng.uniform(.05, .15)
    return dict(object="repeated jets", where=dict(column="all"), form="fraction", size=f, strength=None, repeat=int(f * JETS))


def pair(rng, a, plan):
    """a: jets and particles of one side, with spare jets at the end. Returns the changed side with exactly JETS jets, and the truth"""
    for _ in range(400):
        j, p, truth = {k: v.astype("f8") if v.dtype.kind == "f" else v.copy() for k, v in a[0].items()}, a[1], []
        response = lambda: (j["reco_pt"] / j["gen_pt"])[:JETS].mean()
        for step in plan:
            before = response()
            if step == "cancel":
                kind, undo = str(rng.choice(SHIFTS)), truth[-1]["mean"]
            else:
                kind, undo = str(rng.choice(SHIFTS if step == "shift" else KINDS)), None
            t = draw(rng, j, p, kind, rng.uniform(6, 12), undo)
            if t is None or any((t["object"], t["where"]["column"]) == (u["object"], u["where"]["column"]) or {"lost", "repeated"} >= {kind, u["kind"]} for u in truth):
                break
            truth.append({**t, "kind": kind, "mean": float(response() - before)})
        if len(truth) == len(plan) and not (plan[1:] == ("cancel",) and abs(sum(t["mean"] for t in truth)) > .001):
            break
    else:
        raise SystemExit("no pair found")
    order = np.arange(len(j["gen_pt"]))
    for t in truth:
        if "keep" in t:
            order = order[t.pop("keep")[order]]
    order = order[:JETS]
    for t in truth:
        if "repeat" in t:
            m = t.pop("repeat")
            start = rng.integers(0, JETS - 2 * m)
            order = np.r_[order[:JETS - m], order[start:start + m]]
    assert len(order) == JETS
    return take(j, p, order), truth


def take(j, p, order):
    """Jets in this order (a jet may appear twice), with their particles"""
    by = np.argsort(p["jet"], kind="stable")
    first = np.searchsorted(p["jet"][by], np.arange(len(j["gen_pt"]) + 1))
    n = np.diff(first)[order]
    rows = by[np.repeat(first[order] - np.r_[0, np.cumsum(n)[:-1]], n) + np.arange(n.sum())]
    q = {k: v[rows] for k, v in p.items()}
    q["jet"] = np.repeat(np.arange(len(order)), n).astype("i4")
    return {k: v[order] for k, v in j.items()}, q


def write(folder, j, p):
    os.makedirs(folder, exist_ok=True)
    j = {k: v.astype("f4") if v.dtype.kind == "f" else v for k, v in j.items() if k not in ("file", "parton_flavour")}      # the parton label is empty in the Herwig files
    j["event"], j["parton_flavour"] = np.arange(len(j["gen_pt"])), j["hadron_flavour"]
    np.savez_compressed(os.path.join(folder, "0000_0000000.npz"), events=len(j["gen_pt"]), **{"jet." + k: v for k, v in j.items()}, **{"particle." + k: v for k, v in p.items()})


def sides(folder, rng):
    """All jets of a sample in random order: select(n) gives the next n, each jet once"""
    t = load(folder, None, (50, 300))
    order, at = rng.permutation(len(t)), [0]

    def select(n):
        rows = order[at[0]:at[0] + n]
        assert len(rows) == n, "not enough jets"
        at[0] += n
        mask = np.zeros(len(t), bool)
        mask[rows] = True
        s = t.select(mask)
        return take(s.extra, s.particle, rng.permutation(n))
    return select


def make(a, b, out, key, seed, plan=PLAN):
    rng = np.random.default_rng(int(seed, 16) if isinstance(seed, str) else seed)
    next_a, next_b, truth = sides(a, rng), sides(b, rng), {}
    write(f"{out}/pairs/p00/a", *next_a(JETS))
    write(f"{out}/pairs/p00/b", *next_b(JETS))
    for i, k in enumerate(rng.permutation(len(plan)), 1):
        name = f"q{i:02d}"
        (j, p), causes = pair(rng, next_a(JETS + SPARE if plan[k] else JETS), plan[k])
        write(f"{out}/pairs/{name}/a", j, p)
        write(f"{out}/pairs/{name}/b", *next_b(JETS))
        truth[name] = causes
    os.makedirs(os.path.dirname(os.path.abspath(key)), exist_ok=True)
    clean = lambda x: round(float(x), 4) if isinstance(x, (float, np.floating)) else {k: clean(v) for k, v in x.items()} if isinstance(x, dict) else [clean(v) for v in x] if isinstance(x, list) else x
    json.dump(clean(truth), open(key, "w"), indent=1)
    print(len(truth), "pairs written. sha256 of the truth:", hashlib.sha256(open(key, "rb").read()).hexdigest())


# ---- the program without AI --------------------------------------------------------------------------------------------------------------
def program(out):
    from . import look
    limits, answers = json.load(open(look.LIMITS)), []
    for name in sorted(q for q in os.listdir(f"{out}/pairs") if q != "p00"):
        a, b = (look.Side(load(f"{out}/pairs/{name}/{s}", None, (0, 1e9), leptons=2)) for s in "ab")
        answers.append({"pair": name, "causes": verdict(look, a, b, limits)})
        print(json.dumps(answers[-1]), flush=True)
    json.dump(answers, open(f"{out}/program.json", "w"), indent=1)


def verdict(look, a, b, limits, most=3):
    """Takes the strongest line, writes it as a cause, takes the effect out and looks again. Written by somebody who knows KINDS: every kind of change has its own line."""
    found, used = [], set()
    for _ in range(most):
        rest = [q for q in look.ranked(a, b, limits) if (q[2]["where"] != "mean" or q[1] == "jet momentum|mean") and q[1] not in used and not (used & {"width"} and q[2]["what"] == "resolution") and not (q[2]["what"] == "missing jets" and q[2]["size"] < 0) and not (q[2]["where"] == "small values" and q[2]["size"] < .9)]
        ratio, name, r, _ = rest[0]
        if ratio <= limits["alarm"]:
            break
        used.add(name)
        w, what, (left, right) = r["where"], r["what"], look.fitted(a, b)
        if what == "resolution":
            used.add("width")
            found.append(dict(object=what, where=dict(column="all") if w == "all" else dict(column=w, **{"from": r["lo"], "to": r["hi"]}), form="smear", size=abs(r["size"]), error=.01))
        elif what == "repeated jets":
            first = np.zeros(a.n, bool)
            first[np.unique(a.same, axis=0, return_index=True)[1]] = True
            a.keep &= first
            found.append(dict(object=what, where=dict(column="all"), form="fraction", size=r["size"], error=.005))
        elif what == "missing jets":
            low = b.y["jet momentum"] < r["hi"]
            b.keep &= ~(low & (np.random.default_rng(1).random(b.n) < r["size"]))
            found.append(dict(object=what, where=dict(column="response", **{"from": .3, "to": r["hi"]}), form="fraction", size=r["size"], error=r["error"]))
        elif w == "small values":
            k = what.split()[0]
            low, corr = b.raw[k] < r["hi"], b.y["jet momentum"] * b.pt / np.maximum(sum(b.raw.values()), 1)
            b.y["jet momentum"] = b.y["jet momentum"] - low * b.raw[k] * corr / b.pt
            b.y[what], b.raw[k] = np.where(low, 0, b.y[what]), np.where(low, 0, b.raw[k])
            found.append(dict(object=what, where=dict(column=w, **{"from": 0.0, "to": r["hi"]}), form="set to zero", size=0.0, error=.1))
        elif w == "mean":      # a common shift; of the two forms the one in GeV is the kind that can be told from a harmless difference of the programs
            fit = {k: (left[k][a.keep].mean() - right[k][b.keep].mean()) / (1 / a.pt[a.keep]).mean() for k in left}
            for k in fit:
                a.y[k] = a.y[k] - fit[k] / a.pt
            found.append(dict(object="jet momentum", where=dict(column="all"), form="GeV", size=fit["jet momentum"], error=r["error"] / (1 / a.pt[a.keep]).mean()))
        elif w == "species" or name.endswith("|GeV"):
            x = (a.share[("final" if "|final" in name else "decayed", r["species"], r["beyond"])], b.share[("final" if "|final" in name else "decayed", r["species"], r["beyond"])]) if w == "species" else (1 / a.pt, 1 / b.pt)
            fit = {k: look.slope(left[k][a.keep], right[k][b.keep], x[0][a.keep], x[1][b.keep]) for k in left}
            for k in fit:
                a.y[k] = a.y[k] - fit[k][1] * x[0]
            s, e = fit["jet momentum"][1:]
            found.append(dict(object="species", where=dict(column="species", species=r["species"], beyond_cm=r["beyond"]), form="per share", size=s, error=e) if w == "species" else dict(object="jet momentum", where=dict(column="all"), form="GeV", size=s, error=e))
        else:
            def inside(s):
                c = s.column[w]
                m = (c >= r["lo"]) & (c < r["hi"]) if w != "hadron_flavour" else (c >= r["lo"]) & (c < r["hi"] - .5)
                return m if r.get("side") is None else m & (s.column["gen_eta"] * r["side"] > 0)
            ia, ib, rel = inside(a), inside(b), {}
            for k in left:
                part = [(u[m & s.keep].mean(), u[m & s.keep].var() / (m & s.keep).sum()) for u, m, s in ((left[k], ia, a), (left[k], ~ia, a), (right[k], ib, b), (right[k], ~ib, b))]
                d, e = part[0][0] - part[1][0] - part[2][0] + part[3][0], np.sqrt(sum(q[1] for q in part))
                rel[k] = d / b.y[k][ib & b.keep].mean(), e / b.y[k][ib & b.keep].mean()
                a.y[k] = a.y[k] - d * ia
            f = np.array([rel[k + " energy"] for k in look.ENERGIES])
            mean = (f[:, 0] / f[:, 1] ** 2).sum() / (1 / f[:, 1] ** 2).sum()
            same = (((f[:, 0] - mean) / f[:, 1]) ** 2).sum() < 11.8      # three standard errors for two degrees of freedom
            best = "jet momentum" if same else look.ENERGIES[int(np.abs(f[:, 0] / f[:, 1]).argmax())] + " energy"
            where = dict(column=w, **{"from": r["lo"], "to": r["hi"] if w != "hadron_flavour" else r["lo"]})
            found.append(dict(object=best, where={**where, **({} if r.get("side") is None else {"eta": "above 0" if r["side"] > 0 else "below 0"})}, form="factor", size=1 + rel[best][0], error=rel[best][1]))
    return json.loads(json.dumps(found, default=float))


# ---- marks -------------------------------------------------------------------------------------------------------------------------------
def overlap(c, t, x):
    """Common part over joined part of two ranges"""
    d = DOMAIN[c]
    f = np.log if c == "gen_pt" else float
    a, b = ([f(min(max(float(d[i] if q.get(k) is None else q[k]), d[0]), d[1])) for i, k in enumerate(("from", "to"))] for q in (t, x))
    joined = max(a[1], b[1]) - min(a[0], b[0])
    common = max(0.0, min(a[1], b[1]) - max(a[0], b[0]))
    same = common / (a[1] - a[0] + b[1] - b[0] - common) if joined > 0 else 0.0
    return same if t.get("eta") == x.get("eta") else same / 2 if None in (t.get("eta"), x.get("eta")) else 0.0


def place(t, x):
    """Is the answered place x the planted place t?"""
    c = t["column"]
    if c != x.get("column"):
        return False
    if c == "species":
        return t["species"] == x.get("species")
    if c == "hadron_flavour":
        return t["from"] == x.get("from") == x.get("to")
    if c == "small values":
        return x.get("to") is not None and abs(np.log(max(float(x["to"]), .01) / t["to"])) < np.log(1.3)
    return c == "all" or overlap(c, t, x) >= .5


def mark(key, answers):
    truth = json.load(open(key))
    given = {a["pair"]: a["causes"] for a in json.load(open(answers))}
    sums = dict(pairs=0, clean=0, found=0, sized=0, partly=0, false=0)
    planted = sum(map(len, truth.values()))
    for name, causes in truth.items():
        said, left, text = list(given.get(name, [])), list(causes), []
        for x in list(said):
            hit = next((t for t in left if t["object"] == x["object"] and place(t["where"], x["where"])), None)
            if hit:
                left.remove(hit), said.remove(x)
                off = 1 if hit["form"] == "factor" else 0
                right = hit["form"] == x.get("form") and x.get("size") is not None and abs(x["size"] - hit["size"]) <= max(2 * abs(x.get("error") or 0), .25 * abs(hit["size"] - off))
                sums["found"] += 1
                sums["sized"] += right
                text.append("found" + ("" if right else ", size wrong"))
        false = 0
        for x in said:
            near = next((t for t in left if t["object"] == x["object"] or place(t["where"], x["where"])), None)
            if near:
                left.remove(near)
            sums["partly"] += near is not None
            false += near is None
            text.append("partly" if near else "FALSE CLAIM")
        sums["false"] += false
        good = len(text) == len(causes) and all(t.startswith("found") for t in text)
        sums["pairs"] += good
        sums["clean"] += good and not causes
        describe = lambda c: f"{c['object']}, " + ", ".join(f"{k} {v:.3g}" if isinstance(v, float) else f"{k} {v}" for k, v in c["where"].items()) + f", {c.get('form')} {c.get('size') if c.get('size') is None else round(c['size'], 3)}"
        print(f"{name} {'RIGHT' if good else '-----'}  planted: {'; '.join(map(describe, causes)) or 'nothing'}\n             said: {'; '.join(map(describe, given.get(name, []))) or 'nothing'}  -> {', '.join(text) or 'nothing said'}")
    print(f"pairs fully right {sums['pairs']} of {len(truth)} (pairs without a change {sums['clean']} of {sum(not c for c in truth.values())}); causes found {sums['found']} of {planted}, with the right size {sums['sized']}, partly {sums['partly']}; false claims {sums['false']}")
    return sums


if __name__ == "__main__":
    o = sys.argv[1:]
    if o[:1] == ["make"] and len(o) == 6:
        make(*o[1:])
    elif o[:1] == ["program"] and len(o) == 2:
        program(o[1])
    elif o[:1] == ["mark"] and len(o) == 3:
        mark(*o[1:])
    else:
        raise SystemExit(__doc__)
