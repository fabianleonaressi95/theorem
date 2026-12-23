import unittest
from pathlib import Path
import sys
from sympy import Matrix, eye

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts" / "audits"))
from t333_hesse_rank_two_monodromy import (
    CONJUGATORS, T3, VECTORS, audit,
)


class HesseRankTwoMonodromyTests(unittest.TestCase):
    def test_four_distinct_projective_cusps(self):
        classes = set()
        for p, q in VECTORS:
            a, b = p % 3, q % 3
            classes.add((a, b) if a else (0, 1))
        self.assertEqual(len(classes), 4)

    def test_each_local_matrix_is_integral_conjugate_of_T3(self):
        for P in CONJUGATORS:
            self.assertEqual(P.det(), 1)
            M = P * T3 * P.inv()
            self.assertEqual(M.det(), 1)
            self.assertEqual(M.trace(), 2)
            self.assertTrue(all(int(x) % 3 == 0 for x in M - eye(2)))

    def test_ordered_product_relation(self):
        matrices = [P * T3 * P.inv() for P in CONJUGATORS]
        product = eye(2)
        for M in matrices:
            product *= M
        self.assertEqual(product, eye(2))

    def test_audit_boundary_is_explicit(self):
        self.assertIn("GEOMETRIC_LOOP_IDENTIFICATION_OPEN", audit()["status"])


if __name__ == "__main__":
    unittest.main()
