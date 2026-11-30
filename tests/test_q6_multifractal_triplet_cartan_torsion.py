"""Regression tests for the Q6 multifractal log-scale / anisotropic-triplet Cartan model."""
import math
import unittest

import numpy as np

from scripts import psu_q6_fuller_multifractal as model


class TestQ6MultifractalTripletCartanTorsion(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.p = model.base_vectors()
        cls.edges = model.build_edges(cls.p)
        cls.lookup = model.edge_lookup(cls.edges)

    def test_two_anisotropic_triplets_are_kept_distinct(self):
        base = [e for e in self.edges if e[3] == "base"]
        fibre = [e for e in self.edges if e[3] == "fibre"]
        self.assertEqual({e[4] for e in base}, {0, 1, 2})
        self.assertEqual({e[4] for e in fibre}, {0, 1, 2})
        self.assertTrue(all(e[5] == e[4] for e in base))
        self.assertTrue(all(e[5] == e[4] + 3 for e in fibre))
        base_triplet = tuple(sorted({round(e[2], 12) for e in base}))
        self.assertEqual(len(base_triplet), 3)
        # Fibre lengths depend on the base state: this is the anisotropic
        # state-dependent triplet, not a single isotropic copy of the base.
        fibre_triplets = {
            b: tuple(
                round(next(e[2] for e in fibre
                           if e[0] // 8 == b and e[4] == j), 12)
                for j in range(3)
            )
            for b in range(8)
        }
        self.assertTrue(all(len(v) == 3 for v in fibre_triplets.values()))
        self.assertGreater(len(set(fibre_triplets.values())), 1)

    def test_logarithmic_scale_connection_and_reverse_link(self):
        for e in self.edges:
            v, w, length, _family, _j, axis, sign = e
            r = length / model.PARENT_DIAMETER
            theta = model.KAPPA * math.log(r) * sign
            K = model.cross_matrix(model.M[axis])
            expected = (np.eye(3) + math.sin(theta) * K
                        + (1.0 - math.cos(theta)) * (K @ K))
            np.testing.assert_allclose(
                model.connection((v, w), self.lookup), expected,
                atol=2e-14, rtol=2e-14)
            np.testing.assert_allclose(
                model.connection((w, v), self.lookup),
                expected.T, atol=2e-14, rtol=2e-14)

    def test_cartan_torsion_is_nonzero_on_all_240_squares(self):
        curvature, torsion = model.cartan_face_audit(self.edges)
        self.assertEqual(curvature.shape, (240,))
        self.assertEqual(torsion.shape, (240,))
        self.assertTrue(np.all(curvature > 1e-8))
        self.assertTrue(np.all(torsion > 1e-8))

    def test_multifractal_scale_ratios_are_contractions(self):
        ratios = np.array([e[2] / model.PARENT_DIAMETER
                           for e in self.edges])
        self.assertTrue(np.all(ratios > 0.0))
        self.assertLess(float(ratios.max()), 1.0)
        self.assertTrue(np.all(np.log(ratios) < 0.0))


if __name__ == "__main__":
    unittest.main()
