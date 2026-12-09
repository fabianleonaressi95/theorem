import unittest

import numpy as np

from audits.q6_discrete_areal_surfaces_cartan_multipoles import (
    build_areal_surface_report, triangle_area, weighted_angular_multipoles,
)


class Q6DiscreteArealSurfaceTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.report = build_areal_surface_report()

    def test_triangle_area_and_areal_radius_definition(self):
        self.assertAlmostEqual(triangle_area(np.array([0., 0., 0.]),
                                             np.array([1., 0., 0.]),
                                             np.array([0., 1., 0.])), 0.5)
        for surface in self.report["surfaces"]:
            expected = np.sqrt(surface["area_spatial_coframe_units_squared"] / (4*np.pi))
            self.assertAlmostEqual(surface["areal_radius_spatial_coframe_units"], expected)

    def test_four_closed_shell_surfaces(self):
        self.assertEqual(len(self.report["surfaces"]), 4)
        for surface in self.report["surfaces"]:
            self.assertEqual(surface["euler_characteristic"], 2)
            self.assertGreater(surface["triangle_count"], 0)
            self.assertGreater(surface["area_spatial_coframe_units_squared"], 0)

    def test_nesting_is_reported_and_area_ordering_is_checked(self):
        # Do not impose concentric nesting: the finite projected hulls need not nest.
        nesting = self.report["surface_nesting"]
        self.assertEqual(len(nesting), 3)
        self.assertTrue(any(not item["inner_vertices_inside_outer_hull"] for item in nesting))
        self.assertTrue(self.report["checks"]["strictly_increasing_areas"])

    def test_cartan_multipoles_and_gauge_invariance(self):
        self.assertEqual(len(self.report["cartan_face_multipoles"]), 4)
        gauge = self.report["gauge_invariance"]
        self.assertLess(gauge["face_holonomy_trace_defect_max_residual"], 1e-8)
        self.assertLess(gauge["face_torsion_minkowski_square_max_residual"], 1e-8)


    def test_outermost_cartan_face_bin_is_explicitly_empty(self):
        bins = self.report["cartan_face_multipoles"]
        self.assertEqual([item["associated_face_count"] for item in bins], [90, 60, 90, 0])
        self.assertFalse(bins[-1]["holonomy_trace_defect_multipoles"]["defined"])
        self.assertFalse(bins[-1]["torsion_minkowski_square_multipoles"]["defined"])

    def test_weighted_multipoles_are_trace_free(self):
        directions = np.eye(3)
        values = np.array([1., 2., 3.])
        result = weighted_angular_multipoles(directions, values)
        self.assertTrue(result["defined"])
        self.assertAlmostEqual(np.trace(result["quadrupole_l2_stf"]), 0.0, places=14)
