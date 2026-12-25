"""Checks of the gluon module with made-up counts and with sums that must agree."""
import os
import sys
import unittest

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from jetscope import gluons


class Gluons(unittest.TestCase):
    def test_parts_add_up(self):
        for v, _ in (gluons.content(), gluons.pure()):
            self.assertAlmostEqual(v[:3].sum(), v[3], places=9)

    def test_every_cause_is_in_one_group(self):
        self.assertEqual(sorted(i for g in gluons.GROUPS.values() for i in g), list(range(10)))

    def test_lep_gives_back_a_known_excess(self):
        """Counts made from the DELPHI numbers with 30% more kaons in gluon jets only."""
        d, n = gluons.DELPHI, 1000
        g = np.array([d["g"]["all"][0], 0, 1.3 * d["g"]["K"][0], d["g"]["p"][0]])
        q = np.array([d["q"]["all"][0], 0, d["q"]["K"][0], d["q"]["p"][0]])
        block = np.array([np.r_[2 * n, n * (g + q)], np.r_[n, n * g]])
        original = gluons.table
        gluons.table = lambda name: {"made up": np.repeat(block[None], 40, 0)}
        try:
            r = gluons.lep("made up")
        finally:
            gluons.table = original
        for key, true in ((("g", "K"), 1.3), (("g", "p"), 1), (("q", "K"), 1), (("q", "p"), 1)):
            self.assertAlmostEqual(r[key][0], true, places=9)


class KaonRatio(unittest.TestCase):
    """The ratio that LHC data could decide, against a calculation by hand"""
    def test_by_hand(self):
        from jetscope import settings as s
        from jetscope.stored import table
        t, w, share = table("settings"), gluons.weights((4, 5, 6)), []
        for kind in "GU":
            x = t["pure_P" + kind].sum(0)
            share.append(sum(w[c] * (x[c, 1] + x[c, 2]) / x[c, 0] for c in (4, 5, 6)))
        self.assertAlmostEqual(s.kaons_gluon_over_quark("P")[0], share[0] / share[1], places=9)


if __name__ == "__main__":
    unittest.main()
