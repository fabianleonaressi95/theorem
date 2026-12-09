import unittest

from scripts.audits.q6_face_centre_discrete_morse import verify


class Q6FaceCentreDiscreteMorseTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.report = verify()

    def test_perfect_edge_triangle_matching(self):
        r = self.report
        self.assertEqual(r["spanning_tree_edges"], 303)
        self.assertEqual(r["matched_non_tree_edges"], 849)
        self.assertEqual(r["matched_triangles"], 849)
        self.assertEqual(r["critical_triangles"], 111)

    def test_morse_vector_and_euler_characteristic(self):
        r = self.report
        self.assertEqual(r["morse_vector"], [1, 0, 111])
        self.assertEqual(r["euler_characteristic"], 112)
        self.assertEqual(r["homotopy_type"], "wedge of 111 copies of S^2")


if __name__ == "__main__":
    unittest.main()
