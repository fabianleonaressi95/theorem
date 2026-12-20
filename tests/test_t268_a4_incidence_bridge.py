import unittest

from scripts.audits.t268_a4_incidence_bridge import audit


class T268A4IncidenceBridgeTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.result = audit()

    def test_status(self):
        self.assertEqual(self.result["status"], "PASS_A4_INCIDENCE_BRIDGE")

    def test_orbits(self):
        o = self.result["a4_orbits"]
        self.assertEqual(o["c60_vertices"]["sizes"], [12] * 5)
        self.assertEqual(o["c60_vertices"]["stabilizer_orders"], [1] * 5)
        self.assertEqual(o["heawood_14"]["sizes"], [1, 3, 4, 6])
        self.assertEqual(o["heawood_14"]["stabilizer_orders"], [12, 2, 4, 3])
        self.assertEqual(o["q6_64"]["count"], 12)
        self.assertEqual(sorted(o["q6_64"]["sizes"]),
                         [1, 1, 3, 3, 4, 4, 6, 6, 6, 6, 12, 12])

    def test_equivariant_maps_exist_and_verify(self):
        m = self.result["equivariant_maps"]
        self.assertEqual(m["c60_to_heawood_choices_per_orbit"], [14] * 5)
        self.assertEqual(m["total_c60_to_heawood_maps"], 14 ** 5)
        self.assertEqual(m["c60_to_q6_choices_per_orbit"], [64] * 5)
        self.assertEqual(len(m["explicit_verifications"]), 5)
        self.assertTrue(all(e["equivariance_verified"] for e in m["explicit_verifications"]))

    def test_adjacency_refuted(self):
        a = self.result["adjacency_preservation"]
        self.assertTrue(a["c60_has_5cycle_pentagon"])
        self.assertTrue(a["heawood_bipartite"])
        self.assertTrue(a["q6_bipartite"])
        self.assertIn("REFUTED", a["graph_homomorphism_c60_to_heawood"])
        self.assertIn("REFUTED", a["graph_homomorphism_c60_to_q6"])
        self.assertIn("OPEN", a["q6_to_heawood_homomorphism"])

    def test_edge_orbit_tables(self):
        t = self.result["orbit_edge_incidence"]
        self.assertTrue(t["c60_edge_orbit_pairs"])
        self.assertTrue(t["heawood_edge_orbit_pairs"])
        self.assertTrue(t["q6_edge_orbit_pairs"])

    def test_epistemic(self):
        ep = self.result["epistemic_status"]
        self.assertTrue(ep["equivariant_map_existence_and_verification"].startswith("EXACT"))
        self.assertTrue(ep["adjacency_preserving_maps"].startswith("REFUTED"))


if __name__ == "__main__":
    unittest.main()
