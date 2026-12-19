import unittest
import numpy as np

from src.c60_cell_complex import build_c60_complex
from src.c60_sheaf_connection import C60SheafConnection


class TestC60SheafConnection(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.complex = build_c60_complex()

    def test_identity_connection_is_flat(self):
        sheaf = C60SheafConnection.identity(self.complex, rank=2)
        d0 = sheaf.coboundary()
        lap = sheaf.hodge_0_laplacian()
        self.assertEqual(d0.shape, (180, 120))
        self.assertEqual(lap.shape, (120, 120))
        self.assertTrue(np.allclose(lap, lap.T, atol=1e-12))
        self.assertGreaterEqual(np.linalg.eigvalsh(lap).min(), -1e-10)
        self.assertTrue(np.allclose(sheaf.face_holonomies(), np.eye(2)[None], atol=1e-12))
        self.assertTrue(np.allclose(sheaf.curvature_residuals(), 0.0, atol=1e-12))

    def test_reverse_transport_is_inverse(self):
        angles = np.linspace(-0.3, 0.4, len(self.complex.edges))
        sheaf = C60SheafConnection.from_so2_angles(self.complex, angles)
        for u, v in self.complex.edges:
            forward = sheaf.transport(u, v)
            backward = sheaf.transport(v, u)
            self.assertTrue(np.allclose(backward @ forward, np.eye(2), atol=1e-12))

    def test_nonflat_connection_reports_face_curvature(self):
        angles = np.zeros(len(self.complex.edges))
        angles[0] = 0.2
        sheaf = C60SheafConnection.from_so2_angles(self.complex, angles)
        residuals = sheaf.curvature_residuals()
        self.assertEqual(residuals.shape, (32,))
        self.assertGreater(float(residuals.max()), 1e-6)

    def test_diagnostics_shapes(self):
        diagnostics = C60SheafConnection.identity(self.complex).diagnostics()
        self.assertEqual(diagnostics.coboundary_shape, (180, 120))
        self.assertEqual(diagnostics.laplacian_shape, (120, 120))
        self.assertLess(diagnostics.laplacian_symmetry_residual, 1e-10)


if __name__ == "__main__":
    unittest.main()
