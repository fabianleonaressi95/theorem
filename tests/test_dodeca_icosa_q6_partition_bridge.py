import unittest
import numpy as np

from audits.dodeca_icosa_q6_partition_bridge import (
    full_audit,
    flag_graph,
    shells_from_base,
    two_sheet_lift_audit,
)


class TestDodecaIcosaQ6PartitionBridge(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.audit = full_audit()

    def test_h3_flag_graph_and_shells(self):
        A, L = flag_graph()
        self.assertEqual(A.shape, (120, 120))
        self.assertTrue(np.array_equal(A.sum(axis=1), np.full(120, 3)))
        dist = shells_from_base(A)
        self.assertEqual(int(dist.max()), 15)
        self.assertEqual(
            tuple(int(np.sum(dist == k)) for k in range(16)),
            (1, 3, 5, 7, 9, 11, 12, 12, 12, 12, 11, 9, 7, 5, 3, 1),
        )
        self.assertTrue(np.allclose(L, L.T))

    def test_a5_coset_partition_is_equitable(self):
        self.assertEqual(self.audit["A5_coset_sizes"], (60, 60))
        self.assertLess(self.audit["A5_coset_residual_frobenius"], 1e-12)
        self.assertTrue(np.allclose(
            self.audit["A5_coset_quotient"], np.array([[3.0, -3.0], [-3.0, 3.0]])
        ))
        self.assertTrue(np.array_equal(
            self.audit["A5_coset_cut_matrix"], np.array([[0, 180], [180, 0]])
        ))
        self.assertTrue(self.audit["distance_parity_equals_A5_coset"])

    def test_shell_partition_residual_is_retained(self):
        shell = self.audit["shell_partition"]
        self.assertGreater(shell["residual_frobenius"], 0.0)
        self.assertEqual(sum(self.audit["shell_sizes"]), 120)
        self.assertEqual(len(self.audit["L_chain_h"]), 16)
        self.assertGreater(
            max(abs(x) for x in self.audit["L_chain_h_minus_1_over_120"]),
            1e-4,
        )
        self.assertLess(self.audit["shell_chain_detailed_balance_error"], 1e-12)

    def test_q6_antipodal_two_sector_lift(self):
        result = two_sheet_lift_audit()
        self.assertEqual(result["plaquette_count"], 240)
        self.assertEqual(result["antipodal_pair_count"], 120)
        self.assertEqual((result["dim_H_plus"], result["dim_H_minus"]), (120, 120))
        for key in (
            "tau_involution_error_inf",
            "RE_error_inf",
            "P_idempotence_error_inf",
            "E_isometry_error_inf",
            "lift_decomposition_error_inf",
            "plus_eigen_error_inf",
            "minus_eigen_error_inf",
            "reconstruction_error_inf",
        ):
            self.assertLess(result[key], 1e-12, key)
        self.assertEqual(result["flag_sheet_sizes"], (60, 60))
        self.assertFalse(result["geometric_flag_to_plaquette_map_proved"])


    def test_signed_a5_orbit_stabilizer_obstruction(self):
        from audits.dodeca_icosa_q6_partition_bridge import (
            signed_a5_antipodal_pair_orbit_audit,
        )
        result = signed_a5_antipodal_pair_orbit_audit()
        self.assertEqual(result["group_order"], 60)
        self.assertEqual(result["source_flag_orbit_sizes"], (60, 60))
        self.assertEqual(result["target_antipodal_pair_count"], 120)
        self.assertEqual(result["target_pair_orbit_sizes"], (15, 15, 30, 30, 30))
        self.assertEqual(result["target_pair_stabilizer_sizes"], (4, 4, 2, 2, 2))
        self.assertFalse(result["equivariant_bijection_exists"])


if __name__ == "__main__":
    unittest.main()
