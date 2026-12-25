"""The table of causes: parts add up, a planted cause lands in its own column, the errors are not those of a matrix with a mistake, and the check command notices wrong numbers"""
import os
import subprocess
import sys
import tempfile
import unittest

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from jetscope import __main__ as cli
from jetscope import causes as c
from jetscope import evidence
from jetscope import flavours as f
from jetscope import worth
from jetscope.stored import HERE


class Table(unittest.TestCase):
    def test_parts_add_up(self):
        value, cov, (r, _), _ = c.result()
        np.testing.assert_allclose(value[:, :6].sum(1), value[:, 6], atol=1e-9)
        np.testing.assert_allclose(value[:, 6] - value[:, 4], value[:, 7], atol=1e-9)
        self.assertAlmostEqual(r[:6].sum(), r[6], places=9)

    def test_covariance_belongs_to_the_sums(self):
        """The error of a total must be the error of the sum of its parts, for every row"""
        value, cov, _, _ = c.result()
        n = len(c.COLUMNS)
        self.assertGreater(np.linalg.eigvalsh(cov).min(), -1e-9)
        for i in range(len(c.ROWS)):
            use = i * n + np.arange(6)
            self.assertAlmostEqual(np.sqrt(cov[np.ix_(use, use)].sum()), np.sqrt(cov[i * n + 6, i * n + 6]), delta=0.02 * np.sqrt(cov[i * n + 6, i * n + 6]) + 0.002)

    def test_a_second_program_gives_the_same(self):
        """Directly against causes.py. verify/second_implementation.py itself compares with the stored CSV file"""
        sys.path.insert(0, os.path.join(HERE, "verify"))
        import second_implementation
        second = second_implementation.calculate()
        for i, (_, s, k, m) in enumerate(c.ROWS):
            np.testing.assert_allclose(second(s, k, m), c.result()[0][i], atol=1e-6)

    def test_a_planted_cause_lands_in_its_column(self):
        """Pythia against itself, with a changed content or an extra response to far particles in one copy"""
        data = c.load()
        p = tuple(x.sum(0) for x in data["pythia", "hi", 5])
        zero = np.zeros_like(data["herwig", "hi", 5][3].sum(0))
        w = c.spectrum(p[0], f.MOMENTUM["300-500"])

        def against_itself(g):
            same_curve = np.column_stack([p[2][:, :2], p[2][:, 0], 0 * p[2][:, 0]])
            return c.own((g, p[1], p[2][:, :2], zero, p[1]), (p[0], p[1], same_curve), w)[0]
        same = against_itself(p[0])
        np.testing.assert_allclose(same[:9], 0, atol=1e-6)
        g = p[0].copy()                                       # response of every jet raised by 0.9 times its share of far kaons
        g[f.Y, :] += .9 * p[0][f.KAON, :]
        g[:, f.Y] += .9 * p[0][:, f.KAON]
        g[f.Y, f.Y] += .81 * p[0][f.KAON, f.KAON]
        v = against_itself(g)
        share = 100 * w @ (p[0][:f.C, f.KAON] / np.maximum(np.diag(p[0])[:f.C], 1e-9))
        self.assertAlmostEqual(v[4], .9 * share, places=6)
        self.assertAlmostEqual(v[6], .9 * share, places=6)
        self.assertLess(np.abs(v[[0, 1, 2, 5]]).max(), 1e-6)


class Worth(unittest.TestCase):
    """The error of a measured rate, translated into jet energy"""
    def test_by_hand(self):
        change, _, w = worth.rows()["b_baryons"]
        self.assertAlmostEqual(w, .011 * max(abs(x) for x in worth.b_baryon_jets()), places=9)
        self.assertGreater(abs(change), 10 * w)

    def test_it_follows_the_error_of_the_rate(self):
        self.assertEqual(worth.in_gluon_jets("kaons", error=lambda jet, x: 0), 0)
        self.assertAlmostEqual(worth.in_gluon_jets("kaons", error=lambda jet, x: .1), 2 * worth.in_gluon_jets("kaons", error=lambda jet, x: .05), places=9)
        share, size = worth.fractions(), [worth.all_of_them(s, k, "100-200", "kaons") for s, k in c.MIXTURE]
        gluon_only = worth.in_gluon_jets("kaons", error=lambda jet, x: .1 * (jet == "g"))
        self.assertAlmostEqual(gluon_only, .1 * abs((1 - share[0]) * size[0]), places=9)


class Check(unittest.TestCase):
    def test_exit_status(self):
        r = subprocess.run([sys.executable, "-m", "jetscope", "check"], cwd=HERE, capture_output=True, text=True, encoding="utf8")
        self.assertEqual(r.returncode, 1 if " BAD " in r.stdout else 0)
        self.assertEqual(r.stderr, "")

    def test_a_wrong_number_in_a_text_is_noticed(self):
        with tempfile.TemporaryDirectory() as d:
            path = os.path.join(d, "text.md")
            for text, unknown in (("b jets +2.80 ± 0.38%", 0), ("b jets +2.85 ± 0.38%", 1), ("b jets \u22122.80 ± 0.38%", 1), ("without \u22120.21 ± 0.35%", 0), ("without +0.21 ± 0.35%", 1)):
                open(path, "w", encoding="utf8").write(text)
                self.assertEqual(len(cli.check_text(path, cli.known_pairs())[1]), unknown)


class Evidence(unittest.TestCase):
    """The list behind the proposal notices a wrong sign, a wrong digit and a sentence without evidence"""
    def test_numbers(self):
        claim = {"value": -0.2079, "error": 0.3516}
        for text, right in (("\u22120.21 ± 0.35%", True), ("+0.21 ± 0.35%", False), ("\u22120.22 ± 0.35%", False), ("\u22120.21 ± 0.34%", False), ("0.21", True), ("\u22120.2%", True)):
            self.assertEqual(evidence.agrees(text, claim), right, text)

    def test_the_list(self):
        self.assertEqual(evidence.check()[0], [])


if __name__ == "__main__":
    unittest.main()
