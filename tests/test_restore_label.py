import os
import sys
import unittest

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from jetscope import restore_label as r


class Restore(unittest.TestCase):
    def test_damaged_jobs_are_restored(self):
        n, used, wrong, before = np.array([r.trial(s) for s in (1, 2, 3)]).sum(0)
        self.assertGreater(used / n, 0.2)
        self.assertLess(wrong / used, 0.05)
        self.assertLess(before / 3, 0.02)

    def test_unrelated_partons_are_not_restored(self):
        rng = np.random.default_rng(5)
        partons, jets = r.made_up(rng, 300)[0], r.made_up(rng, 300)[1]
        _, sure = r.restore(partons, jets, r.learn(*r.made_up(rng, 1000)), 3.3)
        self.assertLess((sure > 0.9).mean(), 0.03)


if __name__ == "__main__":
    unittest.main()
