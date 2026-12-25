"""Which pair of programs stands behind the CMS correction files of 2018? Five numbers of those files against two pairs of programs (COMPARISONS.md)

python -m jetscope.comparisons        prints the numbers and a chi-square for each pair

Known before this was calculated, so it is a calculation and not a test with a rule.
"""
import functools
import importlib.util
import math
import os

from . import causes, older
from .stored import HERE

STEPS = (("gluon", "50-100"), ("gluon", "100-200"), ("b", "50-100"), ("b", "100-200"), ("b", "200-300"))      # each minus light-quark jets, GeV
FILES_2018 = (2.50, 2.13, 0.06, 0.53, 1.11)      # percent; Summer16_07Aug2017_V15_Flavor_Herwig_MC, public JECDatabase, read in cases/18_older_programs/PREREG.md
FILES_ERROR = 0.30                               # the files have none; V10 and V15 differ by up to 0.4 in single points
HERWIGPP_B = ((-0.06, 0.06), (0.76, 0.08), (1.67, 0.17))      # Herwig++ minus Pythia 8, public top pairs of 2015, cases/18_older_programs/RESULT.md


def nanoaod():
    """verify/from_nanoaod.py as a module: it shares no code with this package and stays outside of it"""
    spec = importlib.util.spec_from_file_location("from_nanoaod", os.path.join(HERE, "verify", "from_nanoaod.py"))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


@functools.lru_cache(None)
def pairs():
    """name -> five (value, error)"""
    m, new = nanoaod(), []
    for kind, step in STEPS:
        lo, hi = map(int, step.split("-"))
        (a, ea), (b, eb) = m.new("top pairs", kind, lo, hi), m.new("top pairs", "uds", lo, hi)
        new.append((a - b, math.hypot(ea, eb)))
    plus = [(v[2, 0], e[2, 0]) for v, e in (older.result("pythia8", s) for s in older.STEP)]
    same = []
    for step in ("50-100", "100-200"):      # the same two gluon numbers in multijet events, the kind of events of the Herwig++ numbers. The label is repaired there. From the table of causes
        value, cov, _, _ = causes.result()
        n, j = len(causes.COLUMNS), causes.COLUMNS.index("total")
        a, b = (causes.index("gl", k, step) * n + j for k in (21, 1))
        same.append((value.ravel()[a] - value.ravel()[b], float(cov[a, a] + cov[b, b] - 2 * cov[a, b]) ** .5))
    return {"herwig++": plus + list(HERWIGPP_B), "herwig7": new, "herwig7multijet": same + new[2:]}


def chi2(name, error=FILES_ERROR):
    x = sum((f - v) ** 2 / (error ** 2 + e ** 2) for f, (v, e) in zip(FILES_2018, pairs()[name]))
    return x, nanoaod().probability(x, len(FILES_2018))


def main():
    print("minus light-quark jets, percent     " + "  ".join(f"{k} {s}".rjust(16) for k, s in STEPS))
    print("CMS files of 2018                   " + "  ".join(f"{v:+.2f}".rjust(16) for v in FILES_2018))
    names = ("herwig++", "Herwig++ minus Pythia 8, 2015"), ("herwig7", "Herwig 7 minus Pythia 8, 2016"), ("herwig7multijet", "the same, gluons: multijet events")
    for name, text in names:
        x, p = chi2(name)
        print(f"{text:36s}" + "  ".join(f"{v:+.2f} +- {e:.2f}".rjust(16) for v, e in pairs()[name]) + f"   chi-square against the files {x:.1f} for 5, probability {p:.2g}")
    print("\nchi-square for 5 (probability) with other assumed errors of the files")
    for error in (.1, .3, .6, 1., 1.5):
        print(f"  {error:.1f}%   " + "   ".join(f"{name} {chi2(name, error)[0]:6.1f} ({chi2(name, error)[1]:.2g})" for name, _ in names))


if __name__ == "__main__":
    main()
