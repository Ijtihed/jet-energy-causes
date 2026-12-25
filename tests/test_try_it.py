"""Every hidden fault of the kit runs, changes sample a only as it says, and leaves the reference alone."""
import os
import sys
import unittest

import numpy as np

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(HERE, "try_it"))
import plant  # noqa: E402


class Kit(unittest.TestCase):
    def test_faults(self):
        for fault in (plant.region, plant.offset, plant.stretch, plant.far_decays, plant.species, plant.smear, plant.nothing, plant.mine):
            (a, p), (b, _) = plant.halves()
            before = a["reco_pt"].copy()
            raw = sum(a["reco_e_" + k] for k in plant.E)
            ratio = before / raw
            text = fault(a, p)
            r = a["reco_pt"] / a["gen_pt"]
            self.assertTrue(np.isfinite(r).all(), text)
            self.assertEqual(fault is plant.nothing, np.array_equal(before, a["reco_pt"]), text)
            self.assertLess(abs(r.mean() - (before / a["gen_pt"]).mean()), 0.05, text)
            self.assertEqual(p["jet"].max() + 1, len(before))
            after = a["reco_pt"] / sum(a["reco_e_" + k] for k in plant.E)
            self.assertGreater(np.isclose(after, ratio, rtol=1e-3).mean(), 0.99, "the momentum no longer fits the energies: " + text)


if __name__ == "__main__":
    unittest.main()
