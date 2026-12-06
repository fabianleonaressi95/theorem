"""Regression tests for the Q6 two-sector spectral mirror audit."""
import unittest

from scripts.audit_q6_two_sector_spectral_mirror import (
    check_intertwiners, check_spectral_mirror, check_stokes_antipode,
    check_tetrad_two_forms,
)


class TestSpectralMirror(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.r = check_spectral_mirror()

    def test_spectrum(self):
        self.assertTrue(self.r["spectrum_ok"])
        self.assertEqual(
            self.r["spectrum"],
            [(0.0, 1), (2.0, 6), (4.0, 15), (6.0, 20),
             (8.0, 15), (10.0, 6), (12.0, 1)])

    def test_unitary_mirror(self):
        self.assertAlmostEqual(self.r["gamma_sq_residual"], 0.0, places=9)
        self.assertAlmostEqual(
            self.r["gamma_mirror_residual"], 0.0, places=9)
        self.assertEqual(self.r["gamma_eigs"], [-1.0, 1.0])

    def test_antunitary_mirror(self):
        self.assertAlmostEqual(
            self.r["theta6_sq_residual"], 0.0, places=9)
        self.assertAlmostEqual(
            self.r["theta6_mirror_residual"], 0.0, places=9)
        self.assertAlmostEqual(
            self.r["mirrors_commute_residual"], 0.0, places=9)

    def test_eigenspace_pairing(self):
        self.assertLess(
            self.r["max_eigenspace_pairing_residual"], 1e-10)
        self.assertEqual(self.r["middle_dim"], 20)
        self.assertLess(
            self.r["middle_invariance_residual"], 1e-10)
        self.assertLess(
            self.r["middle_involution_residual"], 1e-10)


class TestIntertwiners(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.r = check_intertwiners()

    def test_dimensions(self):
        self.assertEqual(self.r["commutant_L_complex_dim"], 924)
        self.assertEqual(self.r["mirror_intertwiner_complex_dim"], 924)
        self.assertEqual(self.r["middle_commutant_real_dim"], 400)
        self.assertEqual(self.r["eigenspace_dims"], [1, 6, 15, 20, 15, 6, 1])

    def test_mirror_types(self):
        self.assertTrue(self.r["gamma_is_unitary"])
        self.assertTrue(self.r["theta6_matrix_unitary"])


class TestTetradTwoForms(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.r = check_tetrad_two_forms()

    def test_boost_preserves_form(self):
        self.assertLess(self.r["max_boost_form_residual"], 1e-12)
        self.assertLess(self.r["boost_det_residual"], 1e-12)

    def test_links_in_sl2c(self):
        self.assertLess(self.r["max_link_det_residual"], 1e-12)
        self.assertLess(self.r["max_su2_unitarity_residual"], 1e-12)


class TestStokesAntipode(unittest.TestCase):
    def test_flip(self):
        r = check_stokes_antipode()
        self.assertAlmostEqual(r["max_stokes_flip_residual"], 0.0,
                               places=9)


if __name__ == "__main__":
    unittest.main()
