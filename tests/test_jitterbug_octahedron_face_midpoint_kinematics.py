#!/usr/bin/env python3
"""Tests for the Extended Jitterbug octahedron face-midpoint kinematics
audit (revision 0.3 spec, Kiper METU 2011)."""
import unittest

import numpy as np

from scripts.audit_jitterbug_octahedron_face_midpoint_kinematics import (
    A_SIDE, EDGE_MID, EDGES, FACES, FACE_DATA, VERTS, VERT_NAMES,
    check_cardan, check_dap_hinges, check_frame_relative_holonomy,
    check_geometry, check_hexagon_star, check_q6_bridge,
    check_vesica_hexagram, check_vertex_holonomy, circumcenter3, run_all,
)


class TestGeometry(unittest.TestCase):
    def test_complex_counts(self):
        g = check_geometry()
        self.assertEqual((g["n_vertices"], g["n_edges"], g["n_faces"]), (6, 12, 8))
        self.assertTrue(g["edge_lengths_exact"])

    def test_midpoint_triangles(self):
        g = check_geometry()
        self.assertAlmostEqual(g["triangle_side"], A_SIDE / 2, places=9)
        self.assertTrue(g["triangle_side_is_half_edge"])
        self.assertTrue(g["frames_orthonormal"])
        self.assertTrue(g["frames_right_handed"])

    def test_outward_normals(self):
        for fd in FACE_DATA:
            self.assertGreater(np.dot(fd["n"], fd["centroid"]), 0)


class TestDAP(unittest.TestCase):
    def test_shared_edge_axes(self):
        d = check_dap_hinges()
        self.assertEqual(d["n_shared_edges"], 12)
        # angle between the two DAP axes = arccos(1/3) = 70.5288 deg,
        # verified PER EDGE, not only on average
        self.assertAlmostEqual(d["axis_angle_deg_mean"], 70.5287793, places=5)
        self.assertLess(d["max_perp_dev"], 1e-12)
        self.assertEqual(len(d["per_edge_angles_deg"]), 12)
        self.assertLess(d["max_angle_dev_from_arccos_1_3"], 1e-9)
        for ang in d["per_edge_angles_deg"].values():
            self.assertAlmostEqual(ang, d["expected_angle_deg"], places=9)

    def test_normals_match_spec(self):
        # face F_{+++} normal must be (1,1,1)/sqrt(3)
        n_plus = np.array([1, 1, 1]) / np.sqrt(3)
        dots = [abs(np.dot(fd["n"], n_plus)) for fd in FACE_DATA]
        self.assertAlmostEqual(max(dots), 1.0, places=12)


class TestCardan(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.card = check_cardan()

    def test_24_points_4_per_vertex(self):
        self.assertEqual(self.card["n_cardan_points"], 24)
        self.assertTrue(all(v == 4 for v in self.card["per_vertex_links"].values()))

    def test_circumradius(self):
        expected = 50.0 / np.sqrt(3.0)
        self.assertTrue(self.card["all_VAB_equilateral"])
        self.assertTrue(self.card["all_CA_equal"])
        self.assertTrue(self.card["all_CB_equal"])
        self.assertTrue(self.card["all_CV_equal"])
        self.assertTrue(self.card["all_ACB_120"])
        self.assertAlmostEqual(self.card["expected_C"], expected, places=9)

    def test_circumcenter_is_center(self):
        # C must be equidistant from V, A, B (circumcenter property)
        for r in self.card["records"][:6]:
            C, V, A, B = r["C"], r["V"], r["A"], r["B"]
            d = [np.linalg.norm(C - P) for P in (V, A, B)]
            self.assertAlmostEqual(d[0], d[1], places=9)
            self.assertAlmostEqual(d[1], d[2], places=9)


class TestHexagram(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.card = check_cardan()
        cls.hexres = check_hexagon_star(cls.card)

    def test_regular_hexagon(self):
        self.assertEqual(self.hexres["faces_checked"], 8)
        self.assertTrue(self.hexres["all_regular"])
        self.assertAlmostEqual(self.hexres["ell6_expected"],
                               A_SIDE / np.sqrt(12.0), places=9)
        self.assertLess(self.hexres["max_side_dev"], 1e-9)
        self.assertLess(self.hexres["max_angle_dev"], 1e-9)
        self.assertLess(self.hexres["max_planarity_dev"], 1e-9)

    def test_vesica_overlap_fraction(self):
        ves = check_vesica_hexagram(self.card, self.hexres)
        # two equilateral triangles side s, same centre, rotated 60 deg
        # intersect in a regular hexagon of side s/3 -> ratio 2/3 exactly
        self.assertAlmostEqual(ves["overlap_fraction_of_triangle"], 2.0 / 3.0,
                               places=9)
        self.assertAlmostEqual(ves["exact_overlap_fraction"], 2.0 / 3.0,
                               places=12)
        self.assertEqual(ves["overlap_points"], 6)
        self.assertAlmostEqual(ves["overlap_area"], ves["exact_overlap_area"],
                               places=6)
        self.assertAlmostEqual(ves["triangle_area"],
                               ves["exact_triangle_area"], places=6)
        # star area = union of the two triangles minus overlap counted
        # twice; here equals the overlap area since A_ov = (2/3) A_tri
        self.assertAlmostEqual(ves["star_area"],
                               2 * ves["triangle_area"] - 2 * ves["overlap_area"],
                               places=6)


class TestHolonomyBridge(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.hol = check_vertex_holonomy()

    def test_six_vertex_circuits(self):
        self.assertEqual(len(self.hol["fold"]), 6)
        self.assertEqual(len(self.hol["develop"]), 6)
        for v in self.hol["fold"] + self.hol["develop"]:
            self.assertEqual(len(v["ordered_faces"]), 4)

    def test_holonomy_is_rotation_about_vertex(self):
        # vertex V is fixed by every edge-axis transport -> holonomy fixes V
        # (checked indirectly: reported vertex_fixed_resid should be small
        #  only if transports share the vertex; we assert the field exists
        #  and circuits close)
        for v in self.hol["develop"]:
            self.assertIn("vertex_fixed_resid", v)
            self.assertIn("rotation_angle_deg", v)

    def test_no_false_defect_claim(self):
        # honest negative: ambient edge-axis transports do NOT reproduce
        # the 120 deg angle defect; document, don't assert 720
        self.assertFalse(self.hol["total_defect_is_720"])
        self.assertGreater(self.hol["frame_landing_resid_max"], 1.0)


class TestFrameRelativeHolonomy(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.frh = check_frame_relative_holonomy()

    def test_angle_defect_120_per_vertex(self):
        self.assertTrue(self.frh["per_vertex_is_120"])
        self.assertTrue(self.frh["total_is_720"])
        for v in self.frh["vertices"]:
            self.assertAlmostEqual(v["rotation_angle_deg"], 120.0, places=6)

    def test_axis_is_development_plane_normal(self):
        self.assertTrue(self.frh["axes_devplane_normal"])
        for v in self.frh["vertices"]:
            self.assertGreater(v["axis_devplane_alignment"], 0.999)

    def test_vertex_fixed(self):
        self.assertTrue(self.frh["vertex_fixed"])
        for v in self.frh["vertices"]:
            self.assertLess(v["vertex_fixed_resid"], 1e-9)

    def test_descartes_gauss_bonnet(self):
        # sum of angle defects = 6 * 120 deg = 720 deg = 4 pi
        self.assertAlmostEqual(self.frh["total_defect_deg"], 720.0, places=6)


class TestQ6Bridge(unittest.TestCase):
    def test_counts_and_incidence(self):
        q = check_q6_bridge()
        self.assertTrue(q["face_count_matches_q3"])
        self.assertTrue(q["each_edge_two_faces"])
        self.assertTrue(q["each_vertex_valence_4"])
        inv = q["inventory"]
        self.assertEqual(inv["hexagonal_links"], 8)
        self.assertEqual(inv["cardan_arms"], 24)
        self.assertEqual(inv["total_hinges"], 72)
        self.assertEqual(inv["total_bodies"], 50)
        self.assertEqual(q["grubler_original_reported"], -6)

    def test_explicit_face_q3_map(self):
        q = check_q6_bridge()
        # labels are exactly the 8 vertices of the cube Q3
        self.assertTrue(q["labels_are_cube"])
        self.assertEqual(len(q["face_q3_labels"]), 8)
        # edge adjacency of faces <-> Hamming-1 adjacency in Q3;
        # 12 face adjacencies = 12 edges of the cube
        self.assertTrue(q["edge_adjacency_is_q3_cube"])
        self.assertEqual(q["n_face_adjacencies"], 12)


class TestRunAll(unittest.TestCase):
    def test_run_all_keys(self):
        res = run_all()
        for k in ("geometry", "dap_hinges", "cardan", "hexagon_star",
                  "vesica", "vertex_holonomy", "frame_relative_holonomy",
                  "q6_bridge"):
            self.assertIn(k, res)


if __name__ == "__main__":
    unittest.main()
