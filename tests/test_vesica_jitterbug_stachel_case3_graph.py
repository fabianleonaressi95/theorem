import unittest

import numpy as np

from scripts.audit_vesica_jitterbug_stachel_case3_graph import (
    COS_BAR,
    GRAPH_EDGES,
    audit,
    configuration,
    quotient_graph,
)


class StachelCase3SphericalGraphTests(unittest.TestCase):
    def test_exact_cube_quotient_has_six_vertices_and_seven_bars(self):
        graph = quotient_graph()
        self.assertEqual(len(graph["nodes"]), 6)
        self.assertEqual(len(graph["edges"]), 7)

    def test_case3_face_identifications(self):
        graph = quotient_graph()
        self.assertEqual(graph["face_edge_sets"]["Q1"].__len__(), 2)
        self.assertEqual(graph["face_edge_sets"]["Q6"].__len__(), 2)
        self.assertEqual(graph["face_edge_sets"]["Q2"], graph["face_edge_sets"]["Q4"])
        self.assertEqual(graph["face_edge_sets"]["Q3"], graph["face_edge_sets"]["Q5"])

    def test_explicit_configuration_satisfies_all_seven_equal_bar_constraints(self):
        points = configuration()
        self.assertEqual(points.shape, (6, 3))
        np.testing.assert_allclose(np.sum(points * points, axis=1), 1.0, atol=1e-12)
        for i, j in GRAPH_EDGES:
            self.assertAlmostEqual(float(points[i] @ points[j]), COS_BAR, places=12)

    def test_spherical_jacobian_has_two_internal_directions(self):
        report = audit()
        self.assertEqual(report["status"], "PASS")
        result = report["numerical_framework"]
        self.assertEqual(result["jacobian_shape"], [7, 12])
        self.assertEqual(result["jacobian_rank"], 7)
        self.assertEqual(result["tangent_space_dimension_before_quotient_by_SO3"], 5)
        self.assertEqual(result["global_rotation_mode_rank"], 3)
        self.assertEqual(result["internal_dimension_after_SO3_quotient"], 2)

    def test_two_parameter_tangents_are_independent_and_in_kernel(self):
        result = audit()["numerical_framework"]["explicit_two_parameter_family"]
        self.assertEqual(result["parameter_tangent_rank"], 2)
        self.assertLess(result["parameter_tangent_kernel_residual"], 1e-8)

    def test_no_rigid_mechanism_mobility_is_inferred(self):
        result = audit()["mechanical_lift"]
        self.assertEqual(result["status"], "NOT_ESTABLISHED")
        self.assertEqual(result["full_20_body_24_revolute_jacobian"], "NOT_COMPUTED")


if __name__ == "__main__":
    unittest.main()
