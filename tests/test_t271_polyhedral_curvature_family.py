import unittest

from scripts.audits.t271_polyhedral_curvature_family import audit


class T271CurvatureFamilyTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.result = audit()

    def test_status(self):
        self.assertEqual(self.result["status"], "PASS_CURVATURE_FAMILY_AUDIT")

    def test_vertex_deficits(self):
        s = self.result["solids"]
        expected = {
            "octahedron": (6, 120.0),
            "icosahedron": (12, 60.0),
            "cuboctahedron": (12, 60.0),
            "rhombicuboctahedron": (24, 30.0),
            "snub_cube": (24, 30.0),
            "c60": (60, 12.0),
        }
        for name, (nv, deg) in expected.items():
            self.assertEqual(s[name]["V"], nv, name)
            self.assertEqual(s[name]["deficit_per_vertex_deg"], [deg], name)
            self.assertAlmostEqual(s[name]["deficit_total_deg"], 720.0, places=6)
            self.assertLess(s[name]["gauss_bonnet_residual"], 1e-8)

    def test_vertex_configurations(self):
        s = self.result["solids"]
        self.assertEqual(s["cuboctahedron"]["vertex_configurations"], {"3,3,4,4": 12})
        self.assertEqual(s["rhombicuboctahedron"]["vertex_configurations"], {"3,4,4,4": 24})
        self.assertEqual(s["snub_cube"]["vertex_configurations"], {"3,3,3,3,4": 24})
        self.assertEqual(s["c60"]["vertex_configurations"], {"5,6,6": 60})

    def test_redistribution_identity(self):
        r = self.result["curvature_redistribution"]
        self.assertTrue(r["identity_verified"])
        for row in r["table"]:
            self.assertAlmostEqual(row["product_deg"], 720.0, places=6)

    def test_barycentric_curvature_conservation(self):
        b = self.result["c60_barycentric_curvature"]
        self.assertAlmostEqual(b["total_deficit_deg"], 720.0, places=6)
        self.assertLess(b["original_vertices"]["max_abs_err_deg"], 1e-6)
        self.assertLess(b["edge_midpoints"]["max_abs_deficit_deg"], 1e-6)
        self.assertLess(b["face_centroids"]["max_abs_deficit_deg"], 1e-6)

    def test_jessen_open(self):
        self.assertEqual(self.result["solids"]["jessen_icosahedron"]["status"], "OPEN")

    def test_euler(self):
        for name in ("octahedron", "icosahedron", "cuboctahedron",
                     "rhombicuboctahedron", "snub_cube", "c60"):
            self.assertEqual(self.result["solids"][name]["euler"], 2, name)


if __name__ == "__main__":
    unittest.main()
