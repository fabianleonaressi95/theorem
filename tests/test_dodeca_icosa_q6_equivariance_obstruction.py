import unittest
import numpy as np

from audits.dodeca_icosa_q6_equivariance_obstruction import (
    full_audit,
    q6_square_faces,
    square_incidence_graph,
)


class TestDodecaIcosaQ6EquivarianceObstruction(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.result = full_audit()

    def test_exact_q6_square_and_antipodal_counts(self):
        self.assertEqual(len(q6_square_faces()), 240)
        self.assertEqual(self.result["q6_antipodal_pair_count"], 120)

    def test_signed_axis_group_is_exact_over_Z_phi(self):
        from audits.dodeca_icosa_q6_count_bridge import icosahedral_signed_axis_group
        group = icosahedral_signed_axis_group()
        self.assertEqual(len(group), 60)
        identity = (tuple(range(6)), (1, 1, 1, 1, 1, 1))
        self.assertIn(identity, group)
        # Exact closure under composition of signed permutations.
        for p, s in group:
            for q, t in group:
                composed = (
                    tuple(p[q[i]] for i in range(6)),
                    tuple(s[q[i]] * t[i] for i in range(6)),
                )
                self.assertIn(composed, group)

    def test_signed_a5_orbit_stabilizers_obstruct_two_sheet_bijection(self):
        self.assertEqual(self.result["a5_order"], 60)
        self.assertEqual(self.result["flag_a5_orbits"], (60, 60))
        self.assertEqual(
            self.result["two_sheet_source_a5_orbits"], (60, 60, 60, 60)
        )
        self.assertEqual(
            self.result["q6_square_a5_orbits"], (30, 30, 60, 60, 60)
        )
        self.assertEqual(
            self.result["square_orbit_stabilizer_orders"], (2, 2, 1, 1, 1)
        )
        self.assertFalse(
            self.result["two_sheet_equivariant_bijection_possible"]
        )

    def test_flag_to_antipodal_pair_bijection_is_not_equivariant(self):
        self.assertEqual(
            self.result["q6_antipodal_pair_a5_orbits"], (15, 15, 30, 30, 30)
        )
        self.assertEqual(
            self.result["pair_orbit_stabilizer_orders"], (4, 4, 2, 2, 2)
        )
        self.assertEqual(sum(self.result["q6_antipodal_pair_a5_orbits"]), 120)
        self.assertFalse(
            self.result["flag_to_antipodal_pair_equivariant_bijection_possible"]
        )

    def test_square_incidence_graph_and_residual_are_explicit(self):
        faces = q6_square_faces()
        adjacency = square_incidence_graph(faces)
        self.assertEqual(adjacency.shape, (240, 240))
        self.assertTrue(np.array_equal(adjacency, adjacency.T))
        self.assertEqual(set(adjacency.sum(axis=1)), {16})
        self.assertEqual(sum(self.result["square_shell_sizes"]), 240)
        self.assertLess(self.result["partition_RE_error_inf"], 1e-12)
        self.assertLess(self.result["projection_idempotence_error_inf"], 1e-12)
        self.assertGreater(self.result["residual_Q_frobenius"], 1e-8)
        self.assertFalse(self.result["quadratic_curvature_derived"])


if __name__ == "__main__":
    unittest.main()
