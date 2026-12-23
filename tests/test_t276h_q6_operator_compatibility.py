#!/usr/bin/env python3
import unittest
from scripts.audits.t276h_q6_operator_compatibility import audit


class TestT276HQ6OperatorCompatibility(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = audit()

    def test_exact_status_and_orbit(self):
        self.assertEqual(self.data["status"], "PASS_T276H_EXACT_OPERATOR_OBSTRUCTION")
        q = self.data["Q6"]
        self.assertEqual(q["A4_orbit_size"], 12)
        self.assertEqual(q["internal_hamming_edges"], 0)
        self.assertEqual(q["directed_hamming_cut_edges"], 72)

    def test_complement_support_is_disjoint(self):
        q = self.data["Q6"]
        self.assertEqual(q["complement_intersection_size"], 0)
        self.assertEqual(len(q["complement_orbit"]), 12)

    def test_diagonal_a4_action_is_not_cube_automorphic(self):
        a = self.data["A4_action"]
        self.assertGreater(a["elements_failing_hamming_adjacency_preservation"], 0)
        self.assertIsNotNone(a["first_counterexample"])

    def test_all_five_maps_fail_laplacian_and_complement_intertwining(self):
        o = self.data["intertwiner_obstructions"]
        self.assertEqual(o["maps_checked"], 5)
        for item in o["per_map"]:
            self.assertEqual(item["LQ_times_M_off_support_nonzeros"], 72)
            self.assertTrue(item["complement_support_disjoint_from_M"])
            self.assertTrue(item["no_intertwiner_with_any_source_60x60_operator"])

    def test_scope_is_limited_to_current_maps(self):
        e = self.data["epistemic"]
        self.assertEqual(e["alternative_A4_embedding_in_B6_or_larger_support_intertwiner"], "OPEN")


if __name__ == "__main__":
    unittest.main()
