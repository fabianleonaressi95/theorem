import unittest
from scripts.audits.t212_exact_torus_lefschetz import audit, bareiss_det

class TestT212ExactTorusLefschetz(unittest.TestCase):
    def test_exact_hard_lefschetz_maps(self):
        result=audit()
        self.assertEqual(result["cohomology_betti"],[1,6,15,20,15,6,1])
        self.assertFalse(result["floating_point_used"])
        self.assertEqual(
            [result["hard_lefschetz_maps"][str(k)]["source_dimension"] for k in range(4)],
            [1,6,15,20],
        )
        self.assertEqual(
            [result["hard_lefschetz_maps"][str(k)]["target_dimension"] for k in range(4)],
            [1,6,15,20],
        )
        self.assertTrue(all(result["hard_lefschetz_maps"][str(k)]["isomorphism_exact"] for k in range(4)))

    def test_bareiss_determinant(self):
        self.assertEqual(bareiss_det([[2,1],[3,4]]),5)
        self.assertEqual(bareiss_det([[1,2],[2,4]]),0)
        self.assertEqual(bareiss_det([[1,2,3],[0,4,5],[1,0,6]]),22)

if __name__=="__main__":
    unittest.main()
