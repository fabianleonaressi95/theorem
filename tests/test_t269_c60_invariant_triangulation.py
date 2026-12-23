import unittest

from scripts.audits.t269_c60_invariant_triangulation import audit


class T269InvariantTriangulationTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.result = audit()

    def test_status(self):
        self.assertEqual(self.result["status"], "PASS_INVARIANT_TRIANGULATION_AUDIT")

    def test_pentagon_obstruction(self):
        o = self.result["pentagon_obstruction"]
        self.assertEqual(o["pentagon_stabilizer_order"], 5)
        self.assertTrue(o["stabilizer_is_C5"])
        self.assertEqual(o["pentagon_diagonals"], 5)
        self.assertEqual(o["diagonal_orbits_under_stabilizer"], 1)
        self.assertTrue(o["transitive_on_5_diagonals"])
        self.assertEqual(o["invariant_diagonal_subsets"], ["empty", "all_5"])
        self.assertEqual(o["required_diagonals_per_pentagon"], 2)
        self.assertIn("REFUTED", o["conclusion"])

    def test_barycentric_subdivision(self):
        b = self.result["barycentric_subdivision"]
        self.assertEqual((b["vertices"], b["edges"], b["triangles"]), (182, 540, 360))
        self.assertEqual(b["euler"], 2)
        self.assertTrue(b["i_invariant_verified_on_all_60_ops"])
        self.assertEqual(b["counts_check"], {"original": 60, "edge_midpoints": 90, "face_centroids": 32})

    def test_epistemic(self):
        ep = self.result["epistemic_status"]
        self.assertEqual(ep["pentagon_c5_obstruction"], "PROVED")
        self.assertTrue(ep["no_invariant_triangulation_original_vertices"].startswith("PROVED"))
        self.assertEqual(ep["barycentric_i_invariance"], "NUMERIC_CERTIFICATE")


if __name__ == "__main__":
    unittest.main()
