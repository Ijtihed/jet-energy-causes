"""What a measured rate is worth: how far two programs are apart because of one cause, and how far the answer can still move within the error of the measurement.

python -m jetscope.worth

It also says whether the cause goes away once the programs agree with LEP. For kaons in gluon jets it does not (stays).

Relative to the jet that balances a Z boson, percent of the jet response. Straight lines, slopes of Pythia. NOT included: the error for carrying a rate measured at LEP to jets
at the LHC. It is known only in part. To determine it is the work I propose.
"""
import numpy as np

from . import causes as c
from . import flavours as f
from .gluons import DELPHI, fractions, jackknife, weights
from .stored import b_baryons, table

B_BARYONS = (0.084, 0.011)      # share of b baryons among b hadrons in Z decays, HFLAV
LARGE = 0.12                    # a share as large as LHC data at low momentum suggest
COLUMN = {"kaons": [0, 1], "baryons": [2, 4]}      # columns of the ten content terms: K0L and K0S, neutrons and hyperons
MEASURED = {"kaons": "K", "baryons": "p"}          # charged kaons and protons. Neutrons were never measured in such jets: the row says what it would be worth to know them as well as protons


def ratio_error(jet, particle):
    """Relative error of particles per charged particle in DELPHI three-jet events, jet g or q"""
    a, b = DELPHI[jet][particle], DELPHI[jet]["all"]
    return float(np.hypot(np.hypot(a[1], a[2]) / a[0], np.hypot(b[1], b[2]) / b[0]))


def all_of_them(sample, kind, momentum, group):
    """Change of the response if all these particles were charged pions"""
    g = c.load()["pythia", sample, kind][0].sum(0)
    w = c.spectrum(c.load()["herwig", sample, kind][0].sum(0), f.MOMENTUM[momentum])
    use = COLUMN[group]
    return 100 * float((c.mean(g, w, f.TERMS["ten"])[use] * c.fit(g)[use]).sum())


def in_gluon_jets(group, momentum="100-200", error=ratio_error):
    """Error of the gluon number if the rate is taken from LEP: gluon and quark jets independent, all quarks together"""
    share, x = fractions(), MEASURED[group]
    size = [all_of_them(s, k, momentum, group) for s, k in c.MIXTURE]
    return float(np.hypot((1 - share[0]) * size[0] * error("g", x), share[1:] @ size[1:] * error("q", x)))


def b_baryon_jets():
    """Response of jets with a b baryon minus jets with a b meson, Herwig and Pythia, top pairs, 50 to 300 GeV"""
    t = table("b_baryons")
    mean = lambda s: t[f"tt_{s}_s"].sum(0) / np.maximum(t[f"tt_{s}_n"].sum(0), 1e-9)
    return [100 * float((r[:, 1] - r[:, 0]).mean()) for r in (mean("herwig"), mean("pythia"))]


def stays(setting):
    """Neutral-kaon part of the gluon row, in jets made from scratch and through the content only. Setting T: Herwig as CMS used it in 2016. S: one line changed, so that kaons agree with LEP.
    All quark jets of the reference count as u and d jets. Returns value and error."""
    t, share = table("settings"), fractions()

    def part(h, p, kind, momentum):
        w = weights(f.MOMENTUM[momentum])
        d = [w @ (x[:, 1:] / np.maximum(x[:, :1], 1e-9)) for x in (h, p)]
        return slope[kind][COLUMN["kaons"]] @ (d[0] - d[1])[COLUMN["kaons"]]
    slope = {k: 100 * f.slopes(table("flavours_gl")["pythia_" + n].sum(0), f.TERMS["ten"]) for k, n in (("G", "21"), ("U", "1"))}
    v, e = jackknife(lambda a, b, c, d: (1 - share[0]) * (part(a, b, "G", "100-200") - part(c, d, "U", "150-300")), *(t[f"pure_{s}{k}"] for k in "GU" for s in (setting, "P")))
    return float(v), float(e)


def rows():
    """name: (programs apart by, its error, error of the measurement in jet energy)"""
    change, e = b_baryons("tt")
    gap = max(abs(x) for x in b_baryon_jets())
    v, err = c.row("tl", 21, "100-200")
    return {"b_baryons": (-change[2], e[2], gap * B_BARYONS[1]), "b_baryons_large": (-change[2], e[2], gap * (LARGE - B_BARYONS[0])),
            "kaons": (v[0], err[0], in_gluon_jets("kaons")), "baryons": (v[1], err[1], in_gluon_jets("baryons"))}


def main():
    text = {"b_baryons": "b jets: number of b baryons, 8.4 +- 1.1% at the Z", "b_baryons_large": "   the same, if the share at the LHC were 12%", "kaons": "gluon jets: neutral kaons, LEP rate of charged kaons per particle", "baryons": "gluon jets: neutrons and hyperons, if they were known as well as protons"}
    print(f"{'percent of the response':76s}{'programs apart':>18s}{'worth of the measurement':>28s}")
    for k, (v, e, w) in rows().items():
        print(f"{text[k]:76s}{v:+11.2f} +-{e:.2f}{w:28.3f}")
    print("\nDoes the kaon part of gluon jets go away when Herwig agrees with LEP? Jets made from scratch, content only, percent")
    for k, name in (("T", "Herwig as used by CMS in 2016 (kaons at LEP 1.4 times too many)"), ("S", "Herwig with one line changed (kaons at LEP right)")):
        print(f"{name:76s}{stays(k)[0]:+11.2f} +-{stays(k)[1]:.2f}")


if __name__ == "__main__":
    main()
