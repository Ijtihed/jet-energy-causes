"""Jets of one sample as columns: response, momentum cell, event block, content features, provenance features.

content     what reaches the detector: momentum shares by species of the final particles, number of particles, hardness
provenance  where it came from: momentum shares of decayed particles, by species and by distance of their origin from the beam line
"""
import glob
import re
from dataclasses import dataclass, field

import numpy as np

BLOCKS = 40
RADII = (0.4, 1, 2, 4, 8, 16)              # cm, about a factor of two apart; no special value is built in
CONTENT = {"K0_L": (130,), "K0_S": (310,), "n": (2112,), "p": (2212,), "hyperons": (3122, 3112, 3222, 3312, 3322, 3334), "K+-": (321,), "photon": (22,), "e, mu": (11, 13)}
NAMES = {311: "K0", 313: "K*0", 323: "K*+", 113: "rho0", 213: "rho+", 223: "omega", 221: "eta", 331: "eta'", 333: "phi", 111: "pi0", 411: "D+", 421: "D0", 431: "Ds", 413: "D*+", 423: "D*0", 433: "Ds*",
         511: "B0", 521: "B+", 531: "Bs", 513: "B*0", 523: "B*+", 533: "Bs*", 5122: "Lambda_b", 4122: "Lambda_c", 3122: "Lambda", 3212: "Sigma0", 443: "J/psi", 15: "tau", 310: "K0_S", 2224: "Delta++", 4222: "Sigma_c++", 4112: "Sigma_c0"}


@dataclass
class Jets:
    pt: np.ndarray
    response: np.ndarray
    flavour: np.ndarray
    block: np.ndarray
    content: np.ndarray                    # [jets, len(CONTENT) + 2]
    particle: dict                         # flat particle table: jet, id, final, share, distance, status, r
    extra: dict = field(default_factory=dict)      # other jet columns (reconstructed energy fractions, isolation, ...)
    content_names = tuple(CONTENT) + ("number", "hardest")

    def __len__(self):
        return len(self.pt)

    def select(self, mask):
        new = np.cumsum(mask) - 1
        keep = mask[self.particle["jet"]]
        particle = {k: v[keep] for k, v in self.particle.items()}
        particle["jet"] = new[particle["jet"]]
        return Jets(self.pt[mask], self.response[mask], self.flavour[mask], self.block[mask], self.content[mask], particle, {k: v[mask] for k, v in self.extra.items()})

    def share(self, ids, lo=0.0, hi=np.inf, final=False, status=None):
        """Momentum share per jet of the given species, made between lo and hi cm (decayed particles only have a radius)."""
        p = self.particle
        m = (p["final"] == final) & np.isin(p["id"], ids)
        if not final:
            m &= (p["r"] >= lo) & (p["r"] < hi)
        if status is not None:
            m &= np.isin(p["status"], status)
        return np.bincount(p["jet"][m], p["share"][m], len(self))


def content_columns(jet, p, pt):
    """Momentum share per species of CONTENT, number of particles above 0.5 GeV in units of 20, share of the hardest particle."""
    n, final = len(pt), p["final"]
    columns = [np.bincount(jet[m], p["share"][m], n) for m in (final & np.isin(p["id"], ids) for ids in CONTENT.values())]
    leading = np.zeros(n)
    np.maximum.at(leading, jet[final], p["share"][final])
    hard = final & (p["share"] * pt[jet] > 0.5)
    return np.column_stack(columns + [np.bincount(jet[hard], minlength=n) / 20.0, leading])


def load(folder, flavour=None, pt=(50, 1000), max_pieces=None, leptons=0.5, only=None):
    """Reads the pieces written by read.py. Keeps jets matched within 0.2, response 0.3 to 2, less than `leptons` of the momentum in e and mu.

    only: keep just these final species in the particle table (saves memory); [] keeps none. The content columns always use all particles.
    """
    jets, particles, offset, block, content = {}, {}, 0, [], []
    for path in sorted(glob.glob(f"{folder}/[0-9]*.npz"))[:max_pieces]:
        with np.load(path) as f:
            j = {k[4:]: f[k] for k in f.files if k.startswith("jet.")}
            p = {k[9:]: f[k] for k in f.files if k.startswith("particle.")}
        number = int(re.search(r"(\d+)_\d+\.npz", path).group(1))
        j["file"] = np.full(len(j["event"]), number, "i4")
        response = j["reco_pt"] / j["gen_pt"]
        good = (j["match_distance"] < 0.2) & (response > 0.3) & (response < 2) & (j["gen_pt"] > pt[0]) & (j["gen_pt"] < pt[1])
        lepton = p["final"] & np.isin(p["id"], (11, 13))
        good &= np.bincount(p["jet"][lepton], p["share"][lepton], len(good)) < leptons
        if flavour is not None:
            good &= np.isin(j["hadron_flavour"], flavour)
        keep, row = good[p["jet"]], np.cumsum(good) - 1
        p = {k: v[keep] for k, v in p.items()}
        p["jet"] = row[p["jet"]]
        content.append(content_columns(p["jet"], p, j["gen_pt"][good]))
        if only is not None:
            keep = p["final"] & np.isin(p["id"], only)
            p = {k: v[keep] for k, v in p.items()}
        p["jet"] = (p["jet"] + offset).astype("i4")
        offset += int(good.sum())
        block.append((j["event"][good] + 7919 * number) % BLOCKS)
        for k, v in j.items():
            jets.setdefault(k, []).append(v[good])
        for k, v in p.items():
            particles.setdefault(k, []).append(v)
    jets, particles = {k: np.concatenate(v) for k, v in jets.items()}, {k: np.concatenate(v) for k, v in particles.items()}
    return Jets(jets["gen_pt"].astype("f8"), (jets["reco_pt"] / jets["gen_pt"]).astype("f8"), jets["hadron_flavour"], np.concatenate(block).astype(int), np.concatenate(content), particles, jets)


def provenance(a, b, minimum=150):
    """All (species, radius bin) features with at least `minimum` jets in both samples: names, and one matrix per sample."""
    edges = (0.0,) + RADII + (np.inf,)
    columns, names = ([], []), []
    for pid in np.union1d(a.particle["id"][~a.particle["final"]], b.particle["id"][~b.particle["final"]]):
        for lo, hi in zip(edges[:-1], edges[1:]):
            x = [t.share((pid,), lo, hi) for t in (a, b)]
            if min((v > 0).sum() for v in x) >= minimum:
                names.append((int(pid), lo, hi))
                [c.append(v) for c, v in zip(columns, x)]
    return names, [np.column_stack(c) for c in columns]


def label(name):
    pid, lo, hi = name
    return f"{NAMES.get(pid, pid)} made at {lo:g} to {hi:g} cm" if np.isfinite(hi) else f"{NAMES.get(pid, pid)} made beyond {lo:g} cm"
