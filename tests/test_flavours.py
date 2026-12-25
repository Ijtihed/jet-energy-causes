"""Known answers for flavours.parts, the function behind the main tables, and for the slope of the reference in scan.split."""
import os
import sys
import unittest

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from jetscope import flavours as f
from jetscope.scan import Sums, split
from test_split import jets


def products(rng, n, kaon, far_slope, shift=0.0):
    """Sums of products as in tables/flavours_*.npz. Truth: response = level of the cell - 0.3 * first term + far_slope * far kaons + shift."""
    x = np.zeros((n, f.Y + 1))
    cell = rng.integers(0, 8, n)
    x[np.arange(n), cell] = 1
    x[:, 10:20] = rng.exponential(0.05, (n, 10))
    x[:, 10] = rng.exponential(kaon, n)
    x[:, f.KAON] = np.where(rng.random(n) < 0.1, 0.3 * rng.random(n), 0)
    x[:, f.Y] = 1 - 0.01 * cell - 0.3 * x[:, 10] + far_slope * x[:, f.KAON] + shift
    return x.T @ x, x[:, f.KAON].mean()


class Parts(unittest.TestCase):
    def test_every_part_has_its_known_size(self):
        rng = np.random.default_rng(3)
        w = np.where(np.arange(f.C) < 8, 1 / 8, 0)
        h, far = products(rng, 40000, 0.12, 0.9, 0.004)
        p, _ = products(rng, 40000, 0.08, 0.2)
        total, content, fault, rest = f.parts(h, p, f.TERMS["ten"], [f.KAON], w)
        self.assertAlmostEqual(content, -0.3 * 0.04, delta=0.0012)
        self.assertAlmostEqual(fault, (0.9 - 0.2) * far, delta=0.0006)
        self.assertAlmostEqual(rest, 0.004, delta=0.0002)
        self.assertAlmostEqual(total, content + fault + rest, places=12)

    def test_other_copies(self):
        n = np.zeros((f.C, 2))
        n[2], n[3] = (100, 1.0), (300, 6.0)            # mean shares 1% and 2%
        w = np.zeros(f.C)
        w[2:4] = 0.25, 0.75
        self.assertAlmostEqual(f.copy_part(n, w), f.COPY * 0.0175, places=12)
        self.assertEqual(f.other_copies("gl", 21).sum(), 0)

    def test_only_the_difference_of_the_slopes_is_a_fault(self):
        rng = np.random.default_rng(4)
        A, B = (Sums(*jets(rng, 60000, kaon=0.08, far=1, copy=c)) for c in (0.9, 0.4))
        fault = split(A, B, [0], [1])[2]
        self.assertAlmostEqual(fault.value, 0.5 * 0.015, delta=0.0015)


if __name__ == "__main__":
    unittest.main()
