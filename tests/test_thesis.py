"""The thesis test on made-up jets: a copy of the kaons must be called the cause, a rise that has nothing to do with kaons must not"""
import unittest
from unittest import mock

import numpy as np

from jetscope import thesis


def made_up(copy, slope, n=24000):
    rng, t = np.random.default_rng(3), {}
    for name in thesis.SAMPLES:
        x = rng.uniform(0, 20, n) * rng.uniform(0, 1, n)
        k = np.where((x > 2.9) & (rng.random(n) < .4), rng.uniform(0, .5, n), 0)
        r = rng.normal(1, .06, n) - .05 * k
        if name == "herwig":
            r = r + copy * k + slope * x
        t |= {f"{name}_event": np.arange(n), f"{name}_pt": np.full(n, 800.), f"{name}_response": r, f"{name}_distance": x, f"{name}_kaons": k, f"{name}_others": 0 * k}
    return t


class Thesis(unittest.TestCase):
    def judge(self, copy, slope):
        thesis.result.cache_clear()
        with mock.patch.object(thesis, "table", lambda _: made_up(copy, slope)):
            v = thesis.verdict(*thesis.result("A", "kaons", rounds=60))
        thesis.result.cache_clear()
        return v

    def test_copy_is_the_cause(self):
        self.assertEqual(self.judge(thesis.FACTOR, 0), "EXPLAINS IT")

    def test_other_rise_is_not(self):
        self.assertEqual(self.judge(0, .005), "DOES NOT EXPLAIN IT")

    def test_half_and_half(self):
        self.assertEqual(self.judge(thesis.FACTOR / 2, .0025), "PART OF IT")

    def test_nothing_to_explain(self):
        self.assertEqual(self.judge(0, 0), "NOT REPRODUCED")


if __name__ == "__main__":
    unittest.main()
