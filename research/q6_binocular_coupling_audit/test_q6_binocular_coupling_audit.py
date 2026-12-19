import unittest
import numpy as np
from q6_binocular_coupling_audit import (
    hamming_laplacian, swap_permutation, DIAGONAL, N
)


class Q6CouplingAuditTests(unittest.TestCase):
    def test_partition(self):
        classes = {
            "reference": [(0, 0)],
            "left": [(l, 0) for l in range(1, 8)],
            "right": [(0, r) for r in range(1, 8)],
            "mixed": [(l, r) for l in range(1, 8) for r in range(1, 8)],
        }
        self.assertEqual([len(x) for x in classes.values()], [1, 7, 7, 49])
        self.assertEqual(sum(map(len, classes.values())), 64)

    def test_diagonal_has_eight_states_including_origin(self):
        self.assertEqual(len(DIAGONAL), 8)
        self.assertIn(0, DIAGONAL)
        self.assertEqual(len([x for x in DIAGONAL if x != 0]), 7)

    def test_swap_is_involution(self):
        S = swap_permutation()
        self.assertTrue(np.array_equal(S @ S, np.eye(N, dtype=int)))

    def test_coupled_operator_commutes_with_swap(self):
        L = hamming_laplacian()
        P = np.zeros((N, N), dtype=int)
        P[DIAGONAL, DIAGONAL] = 1
        H = L + P
        S = swap_permutation()
        self.assertTrue(np.array_equal(H @ S, S @ H))

    def test_positive_definite_at_lambda_one(self):
        L = hamming_laplacian()
        P = np.zeros((N, N), dtype=int)
        P[DIAGONAL, DIAGONAL] = 1
        self.assertGreater(np.linalg.eigvalsh((L + P).astype(float))[0], 0.0)


if __name__ == "__main__":
    unittest.main()
