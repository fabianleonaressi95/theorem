"""Regression tests for the Q6 two-sector spectral mirror audit."""
import unittest

from scripts.audit_q6_two_sector_spectral_mirror import (
    check_feec_bipartite, check_frame_fine_transport,
    check_frame_whitney_prolongation, check_intertwiner_basis,
    check_intertwiners, check_joint_decomposition,
    check_lorentzian_curvature, check_mirror_algebra,
    check_moving_tetrad_field, check_ordered_holonomy_curvature,
    check_refinement_convergence, check_spectral_mirror,
    check_spin_link_whitney_lift, check_stokes_antipode,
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
        self.assertLess(self.r["boost_det_residual"], 1e-12)

    def test_links_in_sl2c(self):
        self.assertLess(self.r["max_link_det_residual"], 1e-12)
        self.assertLess(self.r["max_su2_unitarity_residual"], 1e-12)


class TestStokesAntipode(unittest.TestCase):
    def test_flip(self):
        r = check_stokes_antipode()
        self.assertAlmostEqual(r["max_stokes_flip_residual"], 0.0,
                               places=9)


class TestMirrorAlgebra(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.r = check_mirror_algebra()

    def test_involutions(self):
        self.assertAlmostEqual(self.r["gamma_sq"], 0.0, places=9)
        self.assertAlmostEqual(self.r["theta6_sq"], 0.0, places=9)
        self.assertAlmostEqual(self.r["R_sq"], 0.0, places=9)

    def test_commutation_and_L_symmetry(self):
        self.assertAlmostEqual(self.r["commute"], 0.0, places=9)
        self.assertAlmostEqual(self.r["R_preserves_L"], 0.0, places=9)


class TestJointDecomposition(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.r = check_joint_decomposition()

    def test_gamma_E6_split(self):
        self.assertEqual(self.r["gamma_E6_eigs"], [(-1.0, 10), (1.0, 10)])

    def test_real_structures(self):
        self.assertLess(
            self.r["R_preserves_each_eigenspace_residual"], 1e-10)

    def test_sector_dimensions(self):
        self.assertEqual(self.r["E6_pm_dims"], (10, 10))
        self.assertEqual(self.r["total_check"], 64)


class TestIntertwinerBasis(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.r = check_intertwiner_basis()

    def test_basis_size_and_equation(self):
        self.assertEqual(self.r["basis_size"], 924)
        self.assertLess(self.r["intertwining_residual"], 1e-9)
        self.assertLess(self.r["commutant_residual"], 1e-9)


class TestTetradRefined(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.r = check_tetrad_two_forms()

    def test_su11_signature_nondegenerate(self):
        self.assertTrue(self.r["boost_su11_signature_ok"])

    def test_boost_positive_hermitian(self):
        self.assertTrue(self.r["boost_hermitian_positive"])


class TestFeecBipartite(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.r = check_feec_bipartite()

    def test_hodge_identification(self):
        self.assertTrue(self.r["L_equals_Hodge_L0"])
        self.assertEqual(self.r["counts_VEF"], (64, 192, 240))

    def test_bipartite_and_parity(self):
        self.assertTrue(self.r["bipartite"])
        self.assertTrue(self.r["gamma_is_parity_operator"])
        self.assertTrue(self.r["spectrum_symmetric_about_n"])


class TestLorentzianCurvature(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.r = check_lorentzian_curvature()

    def test_curved_connection(self):
        self.assertEqual(self.r["n_faces"], 240)
        self.assertGreater(self.r["curvature_mean"], 1.0)
        self.assertGreater(self.r["curvature_max"], 10.0)
        self.assertLess(self.r["spin_holonomy_max_residual"], 1e-10)


class TestWhitneySpinLinkLift(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.r = check_spin_link_whitney_lift(2)

    def test_cochain_consistency(self):
        self.assertLess(self.r["cochain_curvature_residual"], 1e-10)

    def test_decimation_exact(self):
        self.assertLess(self.r["decimation_max_residual"], 1e-10)
        self.assertLess(self.r["additive_max_residual"], 1e-10)

    def test_holonomy_scaling(self):
        # fine plaquette curvature ~ coarse/n^2 on average
        self.assertIsNotNone(self.r["holonomy_scaling_mean_ratio"])
        self.assertGreater(self.r["holonomy_scaling_mean_ratio"], 0.5)
        self.assertLess(self.r["holonomy_scaling_mean_ratio"], 1.5)


class TestMovingTetradField(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.r = check_moving_tetrad_field()

    def test_links_are_lorentz(self):
        self.assertLess(self.r["link_lorentz_residual"], 1e-10)
        self.assertLess(self.r["link_det_residual"], 1e-10)

    def test_field_everywhere_lorentzian(self):
        self.assertEqual(self.r["vertices_reached"], 64)
        self.assertLess(self.r["max_frame_lorentz_defect"], 1e-10)

    def test_curved_field(self):
        # chord (non-tree) defects are large: genuinely curved
        self.assertEqual(self.r["n_chord_edges"], 129)
        self.assertGreater(self.r["chord_defect_mean"], 1.0)


class TestOrderedHolonomyCurvature(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.r = check_ordered_holonomy_curvature(2)

    def test_computed_on_all_faces(self):
        self.assertEqual(self.r["n_coarse_faces"], 240)
        self.assertGreater(self.r["nonabelian_stokes_mean_residual"], 0.0)


class TestFrameProlongation(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.entrywise = check_frame_whitney_prolongation(2)
        cls.transport = check_frame_fine_transport(2)

    def test_entrywise_breaks_lorentz(self):
        # honest negative: P0 entrywise prolongation is NOT
        # metric-compatible
        self.assertGreater(self.entrywise["metric_defect_mean"], 0.1)
        self.assertLess(self.entrywise["lorentzian_fraction"], 0.5)

    def test_transport_is_lorentzian(self):
        self.assertEqual(self.transport["fine_vertices"], 496)
        self.assertLess(
            self.transport["max_frame_lorentz_defect"], 1e-10)
        self.assertGreater(self.transport["n_fine_chords"], 0)


class TestRefinementConvergence(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.r = check_refinement_convergence()

    def test_metric_isometries(self):
        self.assertLess(self.r["mass_isometry_deg0"], 1e-12)
        self.assertLess(self.r["mass_isometry_deg1"], 1e-12)
        self.assertLess(self.r["commuting_deg0"], 1e-12)
        self.assertLess(self.r["commuting_deg1"], 1e-12)

    def test_connection_lift(self):
        self.assertLess(self.r["lift_cochain_residual"], 1e-10)
        self.assertLess(self.r["lift_decimation_max"], 1e-10)


if __name__ == "__main__":
    unittest.main()
