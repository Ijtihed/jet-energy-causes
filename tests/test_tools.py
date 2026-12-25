"""The commands for your own samples (load, every_column, compare): a planted fault is named, an untouched pair stays silent"""
import contextlib
import io
import os
import sys
import tempfile
import unittest

import numpy as np

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [HERE, os.path.join(HERE, "try_it")]
import plant  # noqa: E402
from jetscope import compare, every_column  # noqa: E402
from jetscope.table import load  # noqa: E402


class Tools(unittest.TestCase):
    def pair(self, folder, fault=None):
        """Two random halves of public b jets, written as the reader writes them, with a fault in a"""
        plant.rng = np.random.default_rng(11)
        paths = []
        for name, (j, p) in zip("ab", plant.halves()):
            if name == "a" and fault:
                fault(j, p)
            paths.append(os.path.join(folder, name))
            os.makedirs(paths[-1])
            np.savez(os.path.join(paths[-1], "0000_0000000.npz"), events=len(j["gen_pt"]), **{"jet." + k: v for k, v in j.items()}, **{"particle." + k: v for k, v in p.items()})
        return paths

    def look(self, fault=None):
        with tempfile.TemporaryDirectory() as folder:
            a, b = self.pair(folder, fault)
            out = io.StringIO()
            with contextlib.redirect_stdout(out):
                every_column.main(a, b)
            first = out.getvalue().split("least even first")[1].splitlines()[1]
            return first, compare.analyse(load(a, [5], (50, 300)), load(b, [5], (50, 300)))

    def test_untouched(self):
        first, r = self.look()
        self.assertLess(float(first.split()[0]), 6.5)
        self.assertEqual(r["found"], [])
        self.assertLess(abs(r["split"][0][0]), 4 * r["split"][0][1])

    def test_particles_counted_twice(self):
        """90% of the momentum of kaons made beyond 2.9 cm arrives once more, as in the public Herwig samples"""
        _, r = self.look(lambda j, p: plant.move(j, j["reco_pt"] + .9 * plant.share(j, p, (311,), 2.9) * j["gen_pt"], "neutral"))
        self.assertEqual([f["species"] for f in r["found"]][:1], [311])
        self.assertTrue(2 < r["found"][0]["beyond_cm"] < 4, r["found"])
        value, error = r["found"][0]["slope_difference"]
        self.assertLess(abs(value - .9), 4 * error)

    def test_dead_photon_slice(self):
        first, _ = self.look(lambda j, p: plant.energy(j, "photon", np.where((j["gen_phi"] > 1) & (j["gen_phi"] < 1.5), .3, 1.)))
        self.assertIn("generated phi", first)
        self.assertGreater(float(first.split()[0]), 20)


if __name__ == "__main__":
    unittest.main()
