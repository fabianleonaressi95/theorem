import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from q6_swap_w36 import audit


class Q6SwapW36Tests(unittest.TestCase):
    def test_unique_invertible_swap_twist_intertwiner(self):
        result = audit()
        self.assertEqual(result["hom_dimension"], 1)
        self.assertEqual(result["intertwiner_rank"], 36)

    def test_candidate_exchange_is_an_involution(self):
        self.assertTrue(audit()["square_is_identity"])

    def test_candidate_is_tensor_flip_in_archived_tensor_coordinates(self):
        result = audit()
        self.assertEqual(result["archived_P_rank"], 36)
        self.assertTrue(result["transported_tensor_flip_identity"])
        self.assertEqual(result["tensor_flip_minus_identity_rank"], 15)


if __name__ == "__main__":
    unittest.main()
