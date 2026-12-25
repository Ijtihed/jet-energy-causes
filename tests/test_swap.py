"""The swap test on made-up jets with a known answer"""
import unittest

import numpy as np

from jetscope import swap


class Swap(unittest.TestCase):
    def setUp(self):
        g = np.random.default_rng(3)
        self.event = np.repeat(np.arange(400), 2)
        self.p = .3 * g.beta(1, 6, 800)
        self.noise = g.normal(0, .1, 800)

    def test_known_factor_comes_back(self):
        for truth in (0, 1, 1.5):
            a, e = swap.factor(self.p, truth * self.p + self.noise, self.event)
            self.assertLess(abs(a - truth), 3 * e)
        a, _ = swap.factor(self.p, 1.5 * self.p, self.event)
        self.assertAlmostEqual(a, 1.5)

    def test_error_has_the_right_size(self):
        g = np.random.default_rng(5)
        values, errors = np.array([swap.factor(self.p, self.p + g.normal(0, .1, 800), self.event, 200) for _ in range(200)]).T
        self.assertAlmostEqual(values.std() / errors.mean(), 1, delta=.2)

    def test_rule(self):
        self.assertEqual(swap.verdict(.9, .1), "CONFIRMED")
        self.assertEqual(swap.verdict(.6, .1), "WRONG SIZE")
        self.assertEqual(swap.verdict(.75, .1), "UNCLEAR")
        self.assertEqual(swap.verdict(.9, .3), "UNCLEAR")

    def test_prediction_is_the_table(self):
        np.testing.assert_allclose(swap.predicted(), [.337, .264, .377, .242])
        np.testing.assert_allclose(swap.predicted(jets="quark"), [.292, .236, .337, .219])

    def test_free_line_is_the_textbook_one(self):
        for s in swap.SWAPS:
            for jets in swap.PARTON:
                p, d, _ = swap.columns(s, jets=jets)
                slope, zero = np.polyfit(p, d, 1)
                self.assertAlmostEqual(swap.free(s, jets)[0][0], slope)
                self.assertAlmostEqual(swap.free(s, jets)[1][0], 100 * zero)

    def test_both_kinds_of_jets_together(self):
        for s in swap.SWAPS:
            (a, ea), (b, eb), (m, e, c) = swap.result(s), swap.result(s, jets="quark"), swap.both(s)
            x = np.linalg.lstsq(np.array([[1 / ea], [1 / eb]]), np.array([a / ea, b / eb]), rcond=None)[0][0]
            self.assertAlmostEqual(m, x)
            self.assertAlmostEqual(c, ((a - m) / ea) ** 2 + ((b - m) / eb) ** 2)
            self.assertLess(e, min(ea, eb))


if __name__ == "__main__":
    unittest.main()
