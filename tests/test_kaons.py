"""The rehearsal of the kaon measurement and the program that reads NanoAOD, on made-up sums with known answers"""
import unittest

import numpy as np

from jetscope import comparisons, kaons


class Kaons(unittest.TestCase):
    def sums(self, share, eff, jets=1000.0):
        """one block-summed table: four kinds with the same share, three cells"""
        cells = np.array([.5, .3, .2])
        x = np.r_[jets, share * jets, 0, share * jets, share * jets * cells * eff]
        return np.stack([x] * 5)

    def test_efficiency_comes_back(self):
        eff = np.array([.1, .2, .05])
        count = np.r_[100 * eff, 100, 100, 100]
        g, q = self.sums(.04, eff), self.sums(.03, eff)
        a, b = kaons.true(g, q), kaons.found(g, q, count)
        np.testing.assert_allclose(a, b)
        np.testing.assert_allclose(a, [4, 3, 4 / 3])

    def test_wrong_efficiency_moves_amounts_and_not_the_ratio(self):
        eff = np.array([.1, .2, .05])
        count = np.r_[100 * eff, 100, 100, 100]
        x = kaons.found(self.sums(.04, .8 * eff), self.sums(.03, .8 * eff), count)
        np.testing.assert_allclose(x, [3.2, 2.4, 4 / 3])

    def test_cell_without_kaons_counts_nothing(self):
        self.assertEqual((1 / kaons.efficiency(np.array([0., 5, 10, 10])))[0], 0)

    def test_expected_ratio_is_the_measured_one_where_there_is_one(self):
        r = kaons.rehearsal("hard")
        self.assertAlmostEqual(kaons.expected("P"), r["pythia_ratio"][0])
        self.assertAlmostEqual(kaons.expected("T"), r["herwig_ratio"][0])
        self.assertAlmostEqual(kaons.expected("S") / kaons.expected("T"), kaons.from_pure("S") / kaons.from_pure("T"))

    def test_an_untested_method_never_decides(self):
        r = kaons.rehearsal("hard")          # the error seen in the rehearsal is in the total, however many jets there are
        self.assertGreater(r["total_ratio"][0], r["rehearsal_ratio"][0])
        self.assertLess(r["errors_ratio"][0], 1)


class OldAndNew(unittest.TestCase):
    def test_chi_square_falls_with_the_assumed_error_of_the_files(self):
        for name in comparisons.pairs():
            self.assertGreater(comparisons.chi2(name, .1)[0], comparisons.chi2(name, .3)[0])
            self.assertGreater(comparisons.chi2(name, .3)[0], comparisons.chi2(name, 1.)[0])


class NanoAOD(unittest.TestCase):
    def test_difference_at_the_spectrum_of_the_first(self):
        m = comparisons.nanoaod()
        n = np.array([3., 1.])
        a, b = np.stack([n, n * [1.0, 1.1]], 1), np.stack([n[::-1], n[::-1] * [.99, 1.08]], 1)
        v, e = m.difference(np.stack([a] * 40), np.stack([b] * 40))
        self.assertAlmostEqual(v, 100 * (.75 * .01 + .25 * .02))
        self.assertAlmostEqual(e, 0)

    def test_probability(self):
        m = comparisons.nanoaod()
        for x, n in ((19.675, 11), (11.070, 5), (7.815, 3), (3.841, 1)):
            self.assertAlmostEqual(m.probability(x, n), .05, places=4)
        with self.assertRaises(ValueError):
            m.probability(1, 4)
