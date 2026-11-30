import unittest

from audits.dodeca_icosa_q6_chain_homology import run_audit


class TestDodecaIcosaQ6ChainHomology(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.result = run_audit()

    def test_chain_complexes_and_c3_actions(self):
        r = self.result
        self.assertEqual(r.betti_h3, (1, 0, 1))
        self.assertEqual(r.betti_q6, (1, 0, 111))
        self.assertLess(r.err_d1d2_h3, 1e-12)
        self.assertLess(r.err_d1d2_q6, 1e-12)
        self.assertLess(r.err_order3_h3, 1e-10)
        self.assertLess(r.err_order3_q6, 1e-10)
        self.assertLess(r.err_boundary_comm_h3, 1e-10)
        self.assertLess(r.err_boundary_comm_q6, 1e-10)
        self.assertTrue(all(d > 0 for d in r.c3_inv_dims_h3))
        self.assertTrue(all(d > 0 for d in r.c3_inv_dims_q6))

    def test_c3_equivariant_chain_map_and_h2_lift(self):
        r = self.result
        self.assertLess(r.err_chain_d1, 1e-9)
        self.assertLess(r.err_chain_d2, 1e-9)
        self.assertLess(r.err_equiv_c3, 1e-10)
        self.assertAlmostEqual(r.deg_h0, 1.0, places=10)
        self.assertLess(r.norm_h2_min_norm, 1e-8)
        self.assertGreater(r.ker2_q6_c3_inv_dim, 0)
        self.assertGreater(r.norm_h2_cycle_lifted, 1e-8)
        self.assertLess(r.err_cycle_closure, 1e-9)
        self.assertLess(r.err_c3_on_h2_cycle, 1e-9)

    def test_full_q6_three_cell_filling_of_invariant_two_cycles(self):
        r = self.result
        # The full cubical Q6 complex has no H2: every 2-cycle is a 3-cell boundary.
        # The C3-invariant boundary image must match the 39-dimensional invariant
        # kernel found in the truncated 2-skeleton.
        self.assertLess(r.err_d2d3_q6, 1e-12)
        self.assertLess(r.err_order3_q6_3, 1e-10)
        self.assertLess(r.err_boundary_comm_q6_3, 1e-10)
        self.assertEqual(r.rank_d3_q6, 111)
        self.assertEqual(r.c3_inv_image_d3_dim, r.ker2_q6_c3_inv_dim)
        self.assertEqual(r.c3_inv_image_d3_dim, 39)

    def test_modular_rank_certificate_for_full_and_invariant_chain_complexes(self):
        r = self.result
        self.assertEqual(r.modular_prime, 1000003)
        self.assertEqual(r.c3_orbit_basis_dims_q6, (24, 64, 80, 536))
        self.assertEqual(r.modular_rank_d1_q6, 63)
        self.assertEqual(r.modular_rank_d2_q6, 129)
        self.assertEqual(r.modular_rank_d3_q6, 111)
        self.assertEqual(r.modular_rank_d1_q6_c3_inv, 23)
        self.assertEqual(r.modular_rank_d2_q6_c3_inv, 41)
        self.assertEqual(r.modular_rank_d3_q6_c3_inv_image, 39)
        self.assertEqual(r.c3_inv_image_d3_dim, r.ker2_q6_c3_inv_dim)

    def test_laplacian_intertwining_is_reported_as_numerical(self):
        r = self.result
        self.assertEqual(r.numerical_rank_tol, 1e-8)
        self.assertGreaterEqual(r.numerical_intertwiner_null_dim, 0)
        self.assertEqual(set(r.common_eigenvalues_by_deg), {0, 1, 2})
        self.assertGreaterEqual(r.rel_intertwine_l0, 0)
        self.assertGreaterEqual(r.rel_intertwine_l1, 0)
        self.assertGreaterEqual(r.rel_intertwine_l2, 0)


if __name__ == "__main__":
    unittest.main()
