import unittest

from audits.t295_shape_power_fano_dirichlet import (
    audit,
    convergence_operator_audit,
    fano_incidence,
    matmul,
    q6_edges,
    q6_states,
    wedge_dirichlet_energy,
)


class T295ShapePowerAuditTests(unittest.TestCase):
    def test_fano_incidence_and_gram_identity(self):
        n = fano_incidence()
        self.assertEqual([sum(row) for row in n], [3] * 7)
        nt = [list(col) for col in zip(*n)]
        self.assertEqual([sum(nt[i]) for i in range(7)], [3] * 7)
        gram = matmul(n, nt)
        expected = [[2 + int(i == j) for j in range(7)] for i in range(7)]
        self.assertEqual(gram, expected)

    def test_heawood_counts(self):
        n = fano_incidence()
        self.assertEqual(len(n) * 2, 14)
        self.assertEqual(sum(map(sum, n)), 21)

    def test_q6_cube_counts_and_partition(self):
        states = q6_states()
        self.assertEqual(len(states), 64)
        self.assertEqual(len(q6_edges(states)), 192)
        left = sum(1 for a, b in states if a != 0 and b == 0)
        right = sum(1 for a, b in states if a == 0 and b != 0)
        mixed = sum(1 for a, b in states if a != 0 and b != 0)
        origin = sum(1 for a, b in states if a == 0 and b == 0)
        self.assertEqual([origin, left, right, mixed], [1, 7, 7, 49])

    def test_wedge_energy_angle_scaling(self):
        e1 = wedge_dirichlet_energy(2.0, 3.0, 0.5, 0.1, 1.0)
        e2 = wedge_dirichlet_energy(2.0, 3.0, 1.0, 0.1, 1.0)
        self.assertAlmostEqual(e1, 2.0 * e2)
        self.assertGreater(e1, 0.0)

    def test_wedge_domain_validation(self):
        with self.assertRaises(ValueError):
            wedge_dirichlet_energy(1.0, 1.0, 0.0, 0.1, 1.0)
        with self.assertRaises(ValueError):
            wedge_dirichlet_energy(1.0, 1.0, 1.0, 1.0, 0.5)

    def test_fano_q6_coupling_respects_exchange_symmetry(self):
        result = convergence_operator_audit()
        self.assertEqual(result["overlay_edges"], 21)
        self.assertEqual(result["trace_L_Q6"], 384.0)
        self.assertEqual(result["trace_L_Fano_overlay"], 42.0)
        self.assertTrue(result["Q6_laplacian_swap_invariant"])
        self.assertTrue(result["Fano_overlay_swap_invariant"])
        self.assertTrue(result["combined_operator_swap_invariant"])
        self.assertEqual(result["swap_even_dimension"], 36)
        self.assertEqual(result["swap_odd_dimension"], 28)

    def test_integrated_audit_labels_open_claims(self):
        result = audit()
        self.assertTrue(result["fano"]["NNt_equals_2I_plus_J"])
        self.assertTrue(result["q6"]["left_right_exchange_is_involution"])
        self.assertIn("any ether/vortex interpretation", result["epistemic_status"]["OPEN"])
        self.assertIn("gamma=gamma0/theta", " ".join(result["epistemic_status"]["MODEL_DEPENDENT"]))


if __name__ == "__main__":
    unittest.main()
