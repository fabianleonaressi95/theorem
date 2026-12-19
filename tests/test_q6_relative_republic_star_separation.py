import unittest

from scripts.audits.q6_relative_republic_star_separation import build_report


class TestQ6RelativeRepublicStarSeparation(unittest.TestCase):
    def test_exact_relative_stellar_schedule_preserves_republic_order(self):
        report = build_report()
        self.assertEqual(
            report["status"],
            "EXACT_CERTIFICATE_RELATIVE_STELLAR_STAR_SEPARATION",
        )
        self.assertEqual(report["equatorial_facets"], 23040)
        self.assertEqual(report["external_original_vertices"], 232)
        self.assertEqual(report["nonadjacent_republic_vertex_pairs"], 44904)
        self.assertGreater(report["new_vertex_gamma_neighbour_pair_checks"], 0)
        self.assertEqual(report["republic"]["vertices"], 304)
        self.assertEqual(report["republic"]["edges"], 1152)
        self.assertEqual(report["republic"]["triangles"], 960)
        self.assertEqual(len(report["original_order_sha256"]), 64)
        self.assertIn("same stellar schedule", report["ambient_extension"])
        subdivision = report["relative_subdivision"]
        self.assertTrue(subdivision["tabula_vertices_preserved"])
        self.assertTrue(subdivision["tabula_order_preserved"])
        self.assertGreater(subdivision["cross_edges_subdivided"], 0)
        self.assertGreater(subdivision["new_barycentre_vertices"], 0)

    def test_every_new_vertex_sees_a_face_of_the_republic(self):
        report = build_report()
        self.assertTrue(
            report["all_new_vertex_gamma_neighbour_sets_are_faces_of_Gamma"]
        )
        self.assertTrue(report["all_old_external_vertices_have_no_Gamma_neighbours"])
        self.assertIn("st(v) intersect st(w)", report["star_separation"])


if __name__ == "__main__":
    unittest.main()
