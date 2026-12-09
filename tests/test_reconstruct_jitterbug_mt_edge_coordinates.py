from fractions import Fraction
import importlib.util
from pathlib import Path
import unittest


SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "reconstruct_jitterbug_mt_edge_coordinates.py"
SPEC = importlib.util.spec_from_file_location("reconstruct_jitterbug_mt_edge_coordinates", SCRIPT)
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


class TestJitterbugMTCoordinateReconstruction(unittest.TestCase):
    def test_exact_truncated_tetrahedron_vertex_geometry(self):
        report = MODULE.reconstruct(Fraction(1, 3))
        self.assertEqual(report["panel_count"], 8)
        self.assertEqual(report["unique_panel_vertex_count"], 12)
        self.assertEqual(report["tetrahedron_edge_count"], 6)
        self.assertEqual(report["edge_point_counts"], (2, 2, 2, 2, 2, 2))
        self.assertTrue(report["truncated_tetrahedron_vertex_geometry"])

    def test_eight_unit_shape_equilateral_panels_before_global_scaling(self):
        report = MODULE.reconstruct(Fraction(1, 3))
        # The chosen tetrahedron has edge length sqrt(8).  At t=1/3,
        # each inscribed panel edge has squared length 8/3, hence all
        # panels become unit equilateral triangles after one common scale.
        self.assertEqual(report["panel_side_squared_values"], (Fraction(8, 3),))
        self.assertTrue(report["all_panels_equilateral"])
        self.assertEqual(report["panels_per_tetrahedron_face"], (2, 2, 2, 2))

    def test_each_of_the_twelve_points_is_a_two_panel_joint(self):
        report = MODULE.reconstruct(Fraction(1, 3))
        self.assertEqual(report["panel_vertex_incidence_counts"], ((2, 12),))
        self.assertTrue(report["all_12_vertices_are_two_panel_joints"])

    def test_complementary_triangles_are_equilateral_at_multiple_parameters(self):
        for t in (Fraction(1, 5), Fraction(1, 4), Fraction(1, 3), Fraction(2, 5)):
            report = MODULE.reconstruct(t)
            self.assertEqual(report["panel_count"], 8)
            self.assertTrue(report["all_panels_equilateral"])
            self.assertEqual(len(report["panel_side_squared_values"]), 1)

    def test_no_full_kinematic_jacobian_is_claimed(self):
        report = MODULE.reconstruct(Fraction(1, 3))
        self.assertEqual(report["rigid_body_pose_curve"], "NOT_RECONSTRUCTED")
        self.assertEqual(report["full_20_body_24_revolute_screw_jacobian"], "OPEN")


if __name__ == "__main__":
    unittest.main()
