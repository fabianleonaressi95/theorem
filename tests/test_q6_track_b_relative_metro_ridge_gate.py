import unittest
import numpy as np

from scripts.audits.q6_track_b_relative_metro_ridge_gate import audit_ridge_incidence


class RelativeMetroRidgeGateTests(unittest.TestCase):
    def test_two_incident_top_simplices_are_not_an_obstruction(self):
        facets = np.array([
            [0, 1, 2, 3, 4, 5, 6],
            [0, 1, 2, 3, 4, 5, 7],
        ], dtype=np.int32)
        result = audit_ridge_incidence(facets, np.array([0, 1]), 3)
        self.assertEqual(result["status"], "EXACT_NO_OVERINCIDENCE")
        self.assertIsNone(result["first_obstruction"])

    def test_third_incidence_appears_at_third_birth_plus_one(self):
        facets = np.array([
            [0, 1, 2, 3, 4, 5, 6],
            [0, 1, 2, 3, 4, 5, 7],
            [0, 1, 2, 3, 4, 5, 8],
        ], dtype=np.int32)
        result = audit_ridge_incidence(facets, np.array([0, 2, 1]), 4)
        self.assertEqual(result["status"], "EXACT_PSEUDOMANIFOLD_OBSTRUCTION")
        self.assertEqual(result["first_obstruction"]["prefix_r"], 3)
        self.assertEqual(result["first_obstruction"]["ridge"], [0, 1, 2, 3, 4, 5])


if __name__ == "__main__":
    unittest.main()
