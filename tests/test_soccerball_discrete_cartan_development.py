import unittest
import numpy as np

from src.soccerball_discrete_cartan_development import (
    discrete_cartan_development_report,
)


class TestDiscreteCartanDevelopment(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.report = discrete_cartan_development_report()

    def test_mesh_and_dual_connection(self):
        mesh = self.report["mesh"]
        self.assertEqual(mesh["vertices"], 92)
        self.assertEqual(mesh["triangles"], 180)
        self.assertEqual(mesh["dual_links"], 270)
        connection = self.report["connection"]
        self.assertLess(connection["max_link_orthogonality_error"], 1e-10)
        self.assertLess(connection["max_link_hinge_axis_error"], 1e-10)
        self.assertLess(connection["max_link_determinant_error"], 1e-10)

    def test_regge_holonomy_matches_angle_defect(self):
        holonomy = self.report["vertex_loop_holonomy"]
        self.assertEqual(holonomy["loop_count"], 92)
        self.assertLess(holonomy["max_holonomy_orthogonality_error"], 1e-9)
        self.assertLess(
            holonomy["max_holonomy_vs_regge_defect_error_up_to_orientation"],
            1e-7,
        )

    def test_developed_translation_is_reported_separately(self):
        development = self.report["cartan_development"]
        self.assertGreaterEqual(development["min_loop_translation_norm"], 0.0)
        self.assertGreaterEqual(development["max_loop_translation_norm"],
                                development["min_loop_translation_norm"])
        for loop in self.report["vertex_loop_holonomy"]["loops"]:
            self.assertTrue(loop["translation_is_not_labelled_torsion"])


if __name__ == "__main__":
    unittest.main()
