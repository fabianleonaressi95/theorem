import unittest
from scripts.audit_q6_kun_null_root import audit, all_hexagrams, hamming

class TestKunNullRootedQ6(unittest.TestCase):
    def test_kun_is_zero_root(self):
        result = audit()
        self.assertEqual(result["kun_hexagram"], "000000")
        self.assertEqual(result["kun_integer_value"], 0)
        self.assertTrue(result["kun_is_zero_vector"])
        self.assertEqual(result["state_count_including_null_root"], 64)
        self.assertEqual(result["nonzero_state_count"], 63)
        self.assertTrue(result["nonzero_states_are_unique"])
        self.assertEqual(len(all_hexagrams()), 64)

    def test_q6_edge_counts_are_not_240(self):
        result = audit()
        self.assertEqual(result["full_q6_edge_count"], 192)
        self.assertEqual(result["q6_edges_after_removing_null_root"], 186)
        self.assertEqual(result["null_root_incident_edges_removed"], 6)
        self.assertFalse(result["reported_240_equals_q6_edges"])
        self.assertFalse(result["reported_240_equals_nonzero_induced_edges"])

    def test_240_is_number_of_square_two_faces(self):
        result = audit()
        self.assertEqual(result["q6_square_face_count"], 240)
        self.assertTrue(result["q6_square_faces_are_unique"])
        self.assertTrue(result["reported_240_equals_q6_square_faces"])

    def test_hamming_adjacency(self):
        self.assertEqual(hamming("000000", "100000"), 1)
        self.assertEqual(hamming("000000", "110000"), 2)

if __name__ == "__main__":
    unittest.main()
