"""Made-up jets with known answers. python -m unittest discover tests      (about 10 seconds)"""
import os
import sys
import unittest

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from jetscope import stored
from jetscope.scan import BLOCKS, Sums, find_breaking, split
from jetscope.table import Jets


def jets(rng, n, kaon, far, copy=0.0, shift=0.0):
    """Response falls by 0.3 per unit of kaon share; `copy` adds the momentum of far kaons a second time."""
    x = rng.exponential(kaon, n).clip(0, 0.8)
    f = np.where(rng.random(n) < 0.1, rng.random(n) * 0.3, 0) * far
    noise = rng.random(n) < 0.05
    y = 1 - 0.3 * x + copy * f + shift + rng.normal(0, 0.1, n)
    t = Jets(rng.uniform(50, 300, n), y, np.full(n, 5), rng.integers(0, BLOCKS, n), x[:, None], {})
    return t, np.column_stack([x, f, noise * rng.random(n)])


class Split(unittest.TestCase):
    def setUp(self):
        self.rng = np.random.default_rng(11)

    def pair(self, a, b, n=60000):
        return tuple(Sums(*jets(self.rng, n, **k)) for k in (a, b))

    def test_content_only(self):
        A, B = self.pair({"kaon": 0.10, "far": 1}, {"kaon": 0.08, "far": 1})
        total, content, rest = split(A, B, [0])
        self.assertLess(abs(content.value + 0.3 * 0.02), 4 * content.error + 3e-4)
        self.assertLess(abs(rest.pull), 4)
        self.assertEqual(find_breaking(A, B, [0], [1, 2], 4.5), [])

    def test_fault_is_found_and_cancels(self):
        A, B = self.pair({"kaon": 0.12, "far": 1, "copy": 0.9}, {"kaon": 0.08, "far": 1})
        hit = find_breaking(A, B, [0], [1, 2], 4.5)
        self.assertEqual([h[0] for h in hit], [1])
        self.assertLess(abs(hit[0][1].value - 0.9), 4 * hit[0][1].error)
        total, content, fault, rest = split(A, B, [0], [1])
        self.assertLess(abs(content.value + 0.012), 0.002)
        self.assertLess(abs(fault.value - 0.9 * 0.015), 0.002)
        self.assertLess(abs(rest.pull), 4)

    def test_unknown_shift_stays_unexplained(self):
        A, B = self.pair({"kaon": 0.08, "far": 1, "shift": 0.01}, {"kaon": 0.08, "far": 1})
        self.assertEqual(find_breaking(A, B, [0], [1, 2], 4.5), [])
        self.assertLess(abs(split(A, B, [0])[-1].value - 0.01), 0.003)


class Tables(unittest.TestCase):
    def test_parts_add_up(self):
        for part in ("tt5", "tt4", "tt0", "mj5", "mj4", "mj0"):
            p = stored.budget(part)
            self.assertAlmostEqual(p["total"][0], sum(v[0] for k, v in p.items() if k != "total"), places=9)


if __name__ == "__main__":
    unittest.main()
