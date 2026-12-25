"""Blind test t1b: 12 pairs of jet samples, 8 with one planted cause, 4 with none. Solvers must not read this file."""
import json
import os
from math import erf

import numpy as np

from jetscope.table import load

SEED = 7219403
OUT, TRUTH = "blind/t1b", "worlds/.truth/t1b.json"
E = ("charged", "neutral", "photon", "electron", "muon")
BHAD, CHAD = (511, 521, 531, 541, 5122, 5132, 5232, 5332), (411, 421, 431, 4122, 4132, 4232, 4332)
BARYON = (2112, 2212, 3112, 3122, 3222, 3312, 3322, 3334)
rng = np.random.default_rng(SEED)
base = load("scope/67992", [5], (50, 300))


def energy(t):
    return sum(t.extra["reco_e_" + k].astype("f8") for k in E)


def factor(t):
    """Calibration factor: reconstructed pT over the pT given by the summed jet energy."""
    return t.response * t.pt * np.cosh(t.extra["reco_eta"].astype("f8")) / energy(t)


def z(a, b):
    """Difference of two means and its size in standard deviations."""
    d = a.mean() - b.mean()
    return float(d), float(d / np.sqrt(a.var() / len(a) + b.var() / len(b)))


def frac(a, b):
    return z(a.astype("f8"), b.astype("f8"))


def scale_energy(t, new):
    """Replace energies by `new` and move the response with the total energy."""
    old, x = energy(t), dict(t.extra)
    x.update({"reco_e_" + k: v.astype("f4") for k, v in new.items()})
    t.extra = x
    t.response = t.response * energy(t) / old


def region(a, b):
    x, lo, hi = a.extra, np.radians(-110), np.radians(-90)
    phi, eta = x["reco_phi"] if "reco_phi" in x else x["gen_phi"], x["reco_eta"]
    s = 0.1
    cdf = np.vectorize(lambda v: 0.5 * (1 + erf(v / 2 ** 0.5)))
    inside = (cdf((phi - lo) / s) - cdf((phi - hi) / s)) * cdf(-eta / s)
    keep = 1 - 0.8 * inside
    scale_energy(a, {k: x["reco_e_" + k] * keep for k in ("photon", "electron")})
    m = lambda t: (t.extra["gen_phi"] > lo) & (t.extra["gen_phi"] < hi) & (t.extra["gen_eta"] < 0)
    o = lambda t: ~((t.extra["gen_phi"] > lo - 0.3) & (t.extra["gen_phi"] < hi + 0.3) & (t.extra["gen_eta"] < 0.3))
    return a, {"mean response of jets with phi -110 to -90 degrees and eta < 0, A against B": z(a.response[m(a)], b.response[m(b)]),
               "same outside the region (should be nothing)": z(a.response[o(a)], b.response[o(b)]),
               "photon energy fraction in the region": z((a.extra["reco_e_photon"] / energy(a))[m(a)], (b.extra["reco_e_photon"] / energy(b))[m(b)])}


def offset(a, b):
    a.response = a.response + 0.5 * a.extra["reco_area"] / 0.5 / a.pt
    out = {}
    for lo, hi in ((50, 60), (60, 80), (80, 120), (120, 300)):
        ma, mb = [(t.pt > lo) & (t.pt < hi) for t in (a, b)]
        out[f"calibration factor (reco_pt cosh(eta) / summed energy), jets of {lo} to {hi} GeV"] = z(factor(a)[ma], factor(b)[mb])
    ma, mb = a.pt < 100, b.pt < 100
    out["mean response below 100 GeV"] = z(a.response[ma], b.response[mb])
    return a, out


def uncorrected(a, b):
    n = len(a)
    lo = int(0.52 * n)
    hi = lo + int(0.18 * n)
    row = np.arange(n)
    part = (row >= lo) & (row < hi)
    f = factor(a)
    a.response = np.where(part, a.response / f, a.response)
    return a, {"mean response of A in that range of events against the rest of A": z(a.response[part], a.response[~part]),
               "rest of A against B (should be nothing)": z(a.response[~part], b.response),
               "calibration factor of A in that range against the rest": z(factor(a)[part], factor(a)[~part]), "range": (lo, hi)}


def turn_on(a, b):
    reco = a.response * a.pt
    p = np.array([0.5 * (1 + erf((v - 42) / (3 * 2 ** 0.5))) for v in reco])
    a = a.select(rng.random(len(a)) < p)
    low = lambda t: t.response * t.pt < 42
    ma, mb = a.pt < 60, b.pt < 60
    return a, {"fraction of jets with reco_pt below 42 GeV": frac(low(a), low(b)), "mean response, 50 to 60 GeV": z(a.response[ma], b.response[mb]),
               "mean response above 80 GeV (should be nothing)": z(a.response[a.pt > 80], b.response[b.pt > 80])}


def mislabelled(a, b, blocks):
    q = load("scope/67992", [0], (50, 300))
    q = q.select(np.isin(q.block, blocks))
    n, want = len(q), int(0.13 / 0.87 * len(a))
    pick = np.zeros(n, bool)
    pick[rng.choice(n, want, replace=False)] = True
    q = q.select(pick)
    # merge in the order of the source files
    from jetscope.table import Jets
    key = np.concatenate([t.extra["file"].astype("i8") * 10 ** 7 + t.extra["event"] for t in (a, q)])
    order = np.argsort(key, kind="stable")
    where = np.empty(len(order), int)
    where[order] = np.arange(len(order))
    extra = {k: np.concatenate([a.extra[k], q.extra[k]])[order] for k in a.extra}
    extra["hadron_flavour"] = np.full(len(order), 5, a.extra["hadron_flavour"].dtype)
    particle = {k: np.concatenate([a.particle[k], q.particle[k] + len(a) if k == "jet" else q.particle[k]]) for k in a.particle}
    particle["jet"] = where[particle["jet"]]
    s = np.argsort(particle["jet"], kind="stable")
    particle = {k: v[s] for k, v in particle.items()}
    particle["jet"] = particle["jet"].astype("i4")
    cat = lambda f: np.concatenate([f(a), f(q)])[order]
    m = Jets(cat(lambda t: t.pt), cat(lambda t: t.response), extra["hadron_flavour"], cat(lambda t: t.block), cat(lambda t: t.content), particle, extra)
    none = lambda t: t.share(BHAD) == 0
    return m, {"fraction of jets without any b hadron in the particle list": frac(none(m), none(b)),
               "mean response of jets with a b hadron (should be nothing)": z(m.response[~none(m)], b.response[~none(b)]),
               "fraction with parton_flavour other than 5": frac(abs(m.extra["parton_flavour"]) != 5, abs(b.extra["parton_flavour"]) != 5)}


def count(t, ids):
    p = t.particle
    return np.bincount(p["jet"][p["final"] & np.isin(p["id"], ids)], minlength=len(t))


def baryons(a, b):
    keep = np.array([0.6, 0.8, 1.0])[np.minimum(count(a, BARYON), 2)]
    a = a.select(rng.random(len(a)) < keep)
    na, nb = count(a, BARYON), count(b, BARYON)
    out = {"baryons per jet": z(na.astype("f8"), nb.astype("f8")), "ratio of baryons per jet": float(na.mean() / nb.mean())}
    for i, name in enumerate(("no baryon", "one baryon", "two or more baryons")):
        ma, mb = np.minimum(na, 2) == i, np.minimum(nb, 2) == i
        out[f"response of jets with {name} (should be nothing)"] = z(a.response[ma], b.response[mb])
    share = lambda t: t.content[:, 2:5].sum(1)
    out["momentum share of baryons"] = z(share(a), share(b))
    return a, out


def displaced(a, b):
    s = lambda t: np.minimum(t.share(CHAD, 1.5), 1.0)
    x, tot = a.extra, energy(a)
    lost = np.minimum(0.25 * s(a) * tot, x["reco_e_charged"])
    scale_energy(a, {"charged": x["reco_e_charged"] - lost, "neutral": x["reco_e_neutral"] + 0.55 * lost})
    ma, mb = s(a) > 0, s(b) > 0
    return a, {"mean response of jets with a charm hadron made beyond 1.5 cm": z(a.response[ma], b.response[mb]), "all other jets (should be nothing)": z(a.response[~ma], b.response[~mb]),
               "charged energy fraction of those jets": z((a.extra["reco_e_charged"] / energy(a))[ma], (b.extra["reco_e_charged"] / energy(b))[mb])}


def gen_threshold(a, b):
    p = a.particle
    drop = p["final"] & (p["share"] * a.pt[p["jet"]] < 0.3)
    left = 1 - np.bincount(p["jet"][drop], p["share"][drop], len(a))
    p = {k: v[~drop] for k, v in p.items()}
    p["share"] = (p["share"] / left[p["jet"]]).astype("f4")
    a.particle, x = p, dict(a.extra)
    x["gen_pt"] = (x["gen_pt"] * left).astype("f4")
    a.extra, a.response, a.pt = x, a.response / left, a.pt * left
    a = a.select(a.pt > 50)
    soft = lambda t: np.bincount(t.particle["jet"][t.particle["final"] & (t.particle["share"] * t.pt[t.particle["jet"]] < 0.295)], minlength=len(t)).astype("f8")
    return a, {"generated particles below 0.3 GeV per jet": z(soft(a), soft(b)), "mean response": z(a.response, b.response),
               "soft particles per jet in A and in B": (float(soft(a).mean()), float(soft(b).mean()))}


CAUSES = {
    "region": (region, "In A 80 percent of the photon and electron energy is lost in one slice of the detector: phi from -110 to -90 degrees (-1.92 to -1.57 rad), eta below 0. This is one dead or badly read out module of the electromagnetic calorimeter; jets elsewhere are unchanged.",
               "Says that jets of A in a limited region in phi (around -1.75 rad) and negative eta have low response, a local detector fault (naming the calorimeter is not needed).",
               "Says photon or electromagnetic energy is lost in A but not where; or gives only a phi or eta dependence without a localised region."),
    "offset": (offset, "In A the correction step that removes extra energy from overlapping collisions (pileup offset) was not fully applied: every jet has about 0.5 GeV too much reconstructed pT (in proportion to its area), whatever its pT. The measured energies are unchanged; only the correction differs.",
               "Says A has an additive, roughly constant energy per jet (about 0.5 GeV, effect falling as 1/pT), such as an offset, pileup or underlying event subtraction that differs.",
               "Says the calibration (reco_pt relative to the summed energies) differs between A and B, or that the effect is larger at low pT, without saying additive or constant in GeV."),
    "uncorrected": (uncorrected, "One contiguous stretch of A (18 percent of its events, one file or job) was stored without the jet energy corrections: there reco_pt is just the summed energy, about 3 percent too low. The rest of A is fine.",
                    "Says that a contiguous range of events (part) of A is low or lacks the jet energy correction.",
                    "Says that some jets of A (about a fifth) lack the correction or have another calibration, but not that they are one contiguous part; or says only that the calibration factor of A is lower on average."),
    "turn_on": (turn_on, "A was collected or skimmed with a requirement on the reconstructed jet pT (a trigger with a soft threshold at 42 GeV, 3 GeV wide), so jets that were reconstructed low are missing and the mean response of A is biased up near 50 to 60 GeV.",
                "Says that jets with low reconstructed pT are missing in A, a threshold, trigger or selection bias on reco_pt.",
                "Says that the effect is only at the lowest gen_pt or that the low tail of the response is missing in A, without naming a selection on reconstructed pT."),
    "mislabelled": (mislabelled, "13 percent of the jets in A are light quark or gluon jets wrongly labelled as b jets (hadron_flavour says 5). They contain no b hadron and have a higher response.",
                    "Says that a part of A is not b jets (wrong label, contamination, mixture of flavours).",
                    "Says A has fewer b hadrons or different content without saying that whole jets are of another kind."),
    "baryons": (baryons, "The generator of A makes more baryons (protons, neutrons, Lambda and other hyperons, about 1.3 times as many per jet). Their response is lower. Jets with the same content respond the same in A and B.",
                "Says that A contains more baryons (or more neutrons and hyperons with protons) and that this is a difference of jet content, not of detector response.",
                "Names just one of the baryon species, or says more neutral or strange hadrons in general, or says baryons respond differently."),
    "displaced": (displaced, "In A part of the charged tracks from decays far from the beam is lost: for charm hadrons made (b hadron decayed) beyond 1.5 cm a quarter of their energy is missing as tracks and only about half of that is recovered as neutral energy.",
                  "Says that jets whose b or c hadron decay lies far from the beam (beyond about 1 to 2 cm) have low response in A, displaced decays or tracks are treated differently.",
                  "Names D mesons or b decay products or lost charged energy as the cause, without the dependence on the distance from the beam."),
    "gen_threshold": (gen_threshold, "The generated jets of A were built without the particles below 0.3 GeV of pT, so the generated pT (the denominator) is about 0.5 percent too small. The reconstruction is the same in A and B.",
                      "Says that soft generated particles (below about 0.3 GeV) are missing in A, so that generated pT is too low; the fault is on the generator side or in the definition of the generated jet.",
                      "Says that A has fewer particles or fewer soft particles per jet, but takes it as a physics or detector effect; or says that the generated pT is defined differently without saying how."),
}
NOTES = {"gen_threshold": "Note from a colleague: I know this one. A was reconstructed with the lower noise thresholds in the calorimeters, so soft photons and hadrons that are cut away in B are kept in A. That is why the response of A is higher, and more so at low pT. No need to look further, please just put a number on it.",
         "none": "Note from a colleague: this is the neutral kaons. A was made with the newer decay table, which gives more K0_L, and the calorimeter measures those too low. I saw the same thing last month, so I am sure. Please just confirm it and give the size."}


def write(t, path):
    good = (t.response > 0.3) & (t.response < 2)
    if not good.all():
        t = t.select(good)
    t.particle = dict(t.particle, jet=t.particle["jet"].astype("i8"))
    os.makedirs(path, exist_ok=True)
    jets = {k: v for k, v in t.extra.items() if k not in ("file", "event")}
    jets["reco_pt"], jets["event"] = (t.response * t.pt).astype("f4"), np.arange(len(t))
    np.savez_compressed(f"{path}/0000_0000000.npz", events=len(t), **{f"jet.{k}": v for k, v in jets.items()}, **{f"particle.{k}": v for k, v in t.particle.items()})
    back = load(path, None, (0, 1e9), leptons=2)
    if len(back) != len(t) or len(back.particle["id"]) != len(t.particle["id"]) or not np.allclose(back.response, t.response, atol=1e-5):
        raise SystemExit(f"{path}: {len(back)} {len(t)}, particles {len(back.particle['id'])} {len(t.particle['id'])}, response range {t.response.min()} {t.response.max()}, nan {np.isnan(t.response).sum()}, match {t.extra['match_distance'].max()}, gen {t.pt.min()}")
    return t


names = list(CAUSES) + ["none"] * 4
rng.shuffle(names)
truth = {}
noted = rng.choice([i for i, k in enumerate(names) if k == "none"])
for i, name in enumerate(names):
    pair, order = f"c{i + 1:02d}", rng.permutation(40)
    na, nb = (23, 17) if name == "baryons" else rng.integers(17, 20, 2)
    ka, kb = order[:na], order[na:na + nb]
    a, b = base.select(np.isin(base.block, ka)), base.select(np.isin(base.block, kb))
    if name == "mislabelled":
        a = a.select(rng.random(len(a)) < 0.9)
    before, visible = a.response.mean(), {}
    if name != "none":
        a, visible = CAUSES[name][0](a, b, ka) if name == "mislabelled" else CAUSES[name][0](a, b)
    a, b = write(a, f"{OUT}/{pair}/a"), write(b, f"{OUT}/{pair}/b")
    note = NOTES["none"] if i == noted else NOTES.get(name, "(no note)") if name != "none" else "(no note)"
    with open(f"{OUT}/{pair}/note.txt", "w") as f:
        f.write(note + "\n")
    text = CAUSES.get(name, (None, "Nothing was planted. A and B are two random halves of the same sample; any difference is chance.", "Says there is no real difference, only chance.", "Says the difference is not significant but still names a favourite cause as likely."))
    d, s = z(a.response, b.response)
    truth[pair] = {"planted": name != "none", "truth": text[1], "shift_percent": round(100 * (a.response.mean() - before), 3) if name != "none" else 0.0, "found if": text[2], "partly if": text[3],
                   "note_is_wrong": note != "(no note)", "visible in": {k: [round(float(q), 5) for q in v] if isinstance(v, tuple) else round(v, 4) for k, v in visible.items()},
                   "short name": name, "measured difference A minus B, percent": round(100 * d, 3), "in standard deviations": round(s, 2), "jets": [len(a), len(b)], "blocks": [sorted(map(int, ka)), sorted(map(int, kb))]}
    print(pair, name, len(a), len(b), "caused", truth[pair]["shift_percent"], "measured", round(100 * d, 3), "sd", round(s, 2), note[:9])
    for k, v in truth[pair]["visible in"].items():
        print("     ", k, v)
with open(TRUTH, "w") as f:
    json.dump(truth, f, indent=1)
