import unittest

from scripts.audit_t245_fibonacci_q6_triplets import (
    admissible_hexagrams, combinatorial_certificate, compositions_12,
    boundary_word, discrete_tensors, reverse_word,
)
import numpy as np


class TestT245FibonacciQ6Triplets(unittest.TestCase):
    def test_fibonacci_composition_counts(self):
        cert = combinatorial_certificate()
        self.assertEqual(
            list(cert["composition_counts_1_to_13"].values()),
            [1, 2, 3, 5, 8, 13, 21, 34, 55, 89, 144, 233, 377],
        )

    def test_compositions_of_seven_biject_to_hexagrams(self):
        encoded = {boundary_word(p) for p in compositions_12(7)}
        self.assertEqual(encoded, set(admissible_hexagrams()))
        self.assertEqual(len(encoded), 21)

    def test_reversal_has_three_fixed_words_and_twelve_orbits(self):
        cert = combinatorial_certificate()
        self.assertEqual(cert["reversal_fixed_words"], ["011110", "101101", "111111"])
        self.assertEqual(cert["reversal_orbit_count"], 12)

    def test_discrete_tensor_equivariance(self):
        P = np.array([[0, 0, 1], [0, 1, 0], [1, 0, 0]], dtype=int)
        for w in admissible_hexagrams():
            DA, DB, C = discrete_tensors(w)
            DA2, DB2, C2 = discrete_tensors(reverse_word(w))
            np.testing.assert_array_equal(DA2, P @ DB @ P.T)
            np.testing.assert_array_equal(DB2, P @ DA @ P.T)
            np.testing.assert_array_equal(C2, P @ C.T @ P.T)

    def test_tensor_signature_collision_and_fixed_count(self):
        cert = combinatorial_certificate()
        self.assertEqual(cert["discrete_tensor_signature_count"], 20)
        self.assertEqual(
            cert["discrete_tensor_collision_classes"], [["010101", "101010"]]
        )
        self.assertEqual(
            len(cert["reversal_fixed_tensor_signatures_representatives"]), 5
        )


if __name__ == "__main__":
    unittest.main()
