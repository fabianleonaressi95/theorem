import sys
from pathlib import Path
import unittest
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts" / "audits"))
import geom_naressi_06ae_holonomy_spectral_decomposition as audit


class HolonomySpectralDecompositionTests(unittest.TestCase):
    def test_integral_cycle_basis(self):
        B, C = audit.dual_graph_data()
        self.assertEqual(B.shape, (21, 14))
        self.assertEqual(C.shape, (8, 21))
        self.assertTrue(np.array_equal(C @ B, np.zeros((8, 14), dtype=int)))
        self.assertEqual(np.linalg.matrix_rank(B), 13)
        self.assertEqual(np.linalg.matrix_rank(C), 8)

    def test_hodge_projectors(self):
        B, C = audit.dual_graph_data()
        d = np.linspace(-0.7, 0.9, 21)
        h = audit.hodge_decompose(d)
        Pg, Ph = h["P_cut"], h["P_hol"]
        self.assertLess(np.linalg.norm(Pg @ Pg - Pg), 1e-10)
        self.assertLess(np.linalg.norm(Ph @ Ph - Ph), 1e-10)
        self.assertLess(np.linalg.norm(Pg @ Ph), 1e-10)
        self.assertLess(np.linalg.norm(h["alpha_gauge"] + h["alpha_hol"] - d), 1e-10)
        self.assertLess(np.linalg.norm(C @ h["alpha_gauge"]), 1e-10)
        self.assertLess(np.linalg.norm(C @ h["alpha_hol"] - C @ d), 1e-10)

    def test_exact_coboundary_has_zero_cycle_periods(self):
        B, C = audit.dual_graph_data()
        chi = np.arange(14, dtype=float) / 7.0
        alpha = B @ chi
        h = audit.hodge_decompose(alpha)
        self.assertLess(np.linalg.norm(C @ alpha), 1e-10)
        self.assertLess(np.linalg.norm(h["alpha_hol"]), 1e-10)


if __name__ == "__main__":
    unittest.main()
