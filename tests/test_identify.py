"""The theorems of formal/JetFormal/Split.lean, checked on the real tables, and the hand-over model against real CMSSW"""
import unittest

import numpy as np

from jetscope import causes_v1 as causes, handover, identify as d
from jetscope import flavours as f
from jetscope.stored import table


class Shift(unittest.TestCase):
    def setUp(self):
        self.h, self.p = (table("flavours_gl")[f"{s}_21"].sum(0) for s in ("herwig", "pythia"))
        self.cells = f.MOMENTUM["100-200"]

    def parts(self, zero=d.PIONS, add=0.0):
        return d.content(self.h, self.p, self.h, self.cells, zero, add)

    def test_sum_does_not_depend_on_the_zero_point(self):            # total_invariant, baseline_total
        total = self.parts().sum()
        for zero in range(9):
            self.assertAlmostEqual(self.parts(zero).sum(), total, places=9)
            self.assertAlmostEqual(self.parts(zero)[zero], 0, places=12)

    def test_a_single_part_can_be_anything(self):                    # part_arbitrary
        x = d.shares(self.h, self.cells, self.h)[0] - d.shares(self.p, self.cells, self.h)[0]
        for s in range(9):
            add = (7.0 - self.parts()[s]) / (100 * x[s])
            v = self.parts(add=add)
            self.assertAlmostEqual(v[s], 7.0, places=6)
            self.assertAlmostEqual(v.sum(), self.parts().sum(), places=6)

    def test_smallest_movement_is_at_a_species(self):                # movement_min_at_baseline, total_le_movement
        size = lambda v: np.abs(v[:9]).sum()
        best = min(size(self.parts(zero)) for zero in range(9))
        for add in np.linspace(-0.6, 0.6, 241):
            self.assertGreaterEqual(size(self.parts(add=add)), best - 1e-9)
        self.assertGreaterEqual(best, abs(self.parts()[:9].sum()))

    def test_same_as_the_first_table_of_causes(self):
        for sample, kind, m in (("gl", 21, "100-200"), ("tt", 5, "100-200")):
            v, r = d.grouped(d.relative(sample, kind, m)[0]), causes.row(sample, kind, m)[0]
            self.assertAlmostEqual(v[0], r[0], places=9)
            self.assertAlmostEqual(v[1], r[1], places=9)
            self.assertAlmostEqual(v[2:].sum(), r[2], places=9)


class HandOver(unittest.TestCase):
    def test_model_transcription_and_cmssw_agree(self):
        self.assertEqual(handover.check(depth=2), 0)

    def test_a_wrong_model_is_noticed(self):
        """Without the marks the transcription hands every daughter of a far decay over twice"""
        tree = (2, True, [(2, False, [20]), 11, 13])
        self.assertEqual(handover.transcription(tree), 44)
        self.assertEqual(handover.transcription((2, True, [(11, False, [20]), 11, 13])), 64)
        self.assertEqual(handover.transcription((2, True, [(11, False, [20]), 11, 13]), True), 44)


if __name__ == "__main__":
    unittest.main()
