import unittest

from scripts.audits.t267_heawood_c60_incidence import audit


class T267HeawoodC60Q6Test(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.result = audit()

    def test_status(self):
        self.assertEqual(self.result["status"], "PASS_HEAWOOD_C60_Q6_EQUIVARIANT_AUDIT")

    def test_heawood_invariants(self):
        h = self.result["heawood_fano"]
        self.assertEqual((h["vertices"], h["edges"]), (14, 21))
        self.assertEqual(h["degrees"], [3] * 14)
        self.assertTrue(h["bipartite"])
        self.assertEqual(h["girth"], 6)
        self.assertTrue(h["fano_axioms_verified"])
        self.assertEqual(h["collineations_PGL32_order"], 168)
        self.assertEqual(h["full_aut_order"], 336)
        self.assertEqual(h["vertex_orbits_under_collineations"], [7, 7])
        self.assertEqual(h["point_stabilizer_order"], 24)

    def test_group_obstructions(self):
        c = self.result["common_subgroups"]
        self.assertIn("REFUTED", c["a5_in_aut_heawood_336"])
        self.assertIn("REFUTED", c["a5_in_psl27_168"])
        self.assertEqual(c["maximal_common_subgroup"], "A4 order 12")
        self.assertTrue(c["a4_order_verified"])
        self.assertEqual(sorted(c["a4_element_orders_c60"]),
                         [1] + [2] * 3 + [3] * 8)

    def test_equivariant_maps_refuted(self):
        m = self.result["equivariant_maps_c60_to_heawood"]
        self.assertEqual(m["equivariant_maps"], "only_constant")
        self.assertIn("REFUTED", m["conclusion"])

    def test_triangulation(self):
        t = self.result["c60_triangulation"]
        self.assertEqual(t["triangles"], 116)
        self.assertEqual(t["diagonals"], 84)
        self.assertEqual(t["edges_total"], 174)
        self.assertEqual(t["euler"], 2)
        self.assertTrue(t["diagonals_disjoint_from_edges"])
        self.assertFalse(t["i_invariant"])
        self.assertLess(t["mean_diagonal_preservation"], 0.5)
        self.assertEqual(t["i_invariant_triangulation_exists"], "OPEN")

    def test_q6_hypercube_action(self):
        q = self.result["q6_hypercube"]
        self.assertTrue(q["embedding_is_hypercube_automorphisms"])
        self.assertEqual(q["a5_orbits_on_64"], [1, 1, 6, 6, 10, 10, 15, 15])
        self.assertEqual(sorted(q["a5_fixed_vertices"]), [0, 63])
        self.assertFalse(q["orbit_of_size_60_exists"])
        self.assertFalse(q["hypothesis_60_orbit_plus_4_fixed"])
        self.assertIn("REFUTED", q["conclusion"])

    def test_a4_orbits(self):
        a = self.result["a4_orbits"]
        self.assertEqual(a["on_c60_vertices_60"], [12, 12, 12, 12, 12])
        self.assertEqual(a["on_6_axes"], [6])
        self.assertEqual(a["on_heawood_14"], [1, 3, 4, 6])
        self.assertIsNotNone(a["on_q6_64"])

    def test_epistemic_labels(self):
        ep = self.result["epistemic_status"]
        self.assertEqual(ep["a5_obstruction_to_heawood_and_psl27"].split(" ")[0], "PROVED")
        self.assertTrue(ep["equivariant_c60_to_heawood_maps"].startswith("REFUTED"))
        self.assertTrue(ep["60_plus_4_q6_hypothesis"].startswith("REFUTED"))
        self.assertEqual(ep["fano_plane_inside_c60_triangulation"], "OPEN")
        self.assertEqual(ep["q6_canonical_fano_identification"], "OPEN")


if __name__ == "__main__":
    unittest.main()
