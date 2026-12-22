import math
import unittest

from scripts.audits.t265_incidence_defect_transport import audit


class T265IncidenceDefectTransportTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.result = audit()

    def test_status(self):
        self.assertEqual(self.result["status"], "PASS_INCIDENCE_TRANSPORT_CERTIFICATES")

    def test_rectification_incidence_bijective(self):
        r = self.result["rectification_incidence"]
        self.assertTrue(r["bijective"])
        self.assertLess(r["max_direction_residual"], 1e-9)
        self.assertEqual(len(r["octahedron_vertices_to_co_squares"]), 6)
        self.assertEqual(len(r["octahedron_edges_to_co_vertices"]), 12)
        self.assertEqual(len(r["octahedron_faces_to_co_triangles"]), 8)

    def test_three_way_sign_triple(self):
        t = self.result["three_way_sign_triple_incidence"]
        self.assertTrue(t["bijective"])
        self.assertEqual(t["count"], 8)
        for e in t["entries"].values():
            self.assertIn("stachel_panel_label", e)
            self.assertIn("octahedron_face", e)
            self.assertIn("cuboctahedron_triangle_face", e)

    def test_co_to_i_direction_obstruction(self):
        d = self.result["co_to_i_vertex_directions"]
        self.assertFalse(d["pairwise_distance_spectra_identical"])
        self.assertIn("kinematic", d["conclusion"])

    def test_frank_charges_gauss_bonnet(self):
        f = self.result["frank_charges"]
        self.assertTrue(f["gauss_bonnet_all_4pi"])
        for name in ("octahedron", "cuboctahedron", "icosahedron"):
            self.assertAlmostEqual(f[name]["total"], 4.0 * math.pi, places=9)
        self.assertTrue(all(abs(d - 2*math.pi/3) < 1e-9 for d in f["octahedron"]["per_vertex"]))
        self.assertTrue(all(abs(d - math.pi/3) < 1e-9 for d in f["cuboctahedron"]["per_vertex"]))

    def test_open_items(self):
        ep = self.result["epistemic_status"]
        for k in ("charge_transport_rule", "burgers_dislocation",
                  "kinematic_maps_all_legs", "jessen_branch",
                  "six_sector_eight_panel"):
            self.assertEqual(ep[k], "OPEN")
        self.assertEqual(self.result["source_stachel_status"], "PASS")


if __name__ == "__main__":
    unittest.main()
