import unittest
from fractions import Fraction as F

from scripts.audit_three_phase_em_operator import audit, matmul, transpose, trace, eye, msub, mscale


class TestThreePhaseEMOperator(unittest.TestCase):
    def test_exact_operator_identities(self):
        J = tuple(tuple(F(1) for _ in range(3)) for _ in range(3))
        I = eye(3)
        P2 = msub(I, mscale(F(1,3), J))
        B = (
            (F(1), F(-1), F(0)),
            (F(0), F(1), F(-1)),
            (F(-1), F(0), F(1)),
        )
        BtB = matmul(transpose(B), B)
        self.assertEqual(BtB, mscale(F(3), P2))
        A = msub(J, I)
        self.assertEqual(trace(matmul(A, P2)), F(-2))
        self.assertEqual(trace(matmul(BtB, P2)), F(6))

    def test_response_polynomial_exact_data(self):
        f = lambda x: F(1,2) + x/F(120) + x*x/F(240)
        self.assertEqual((f(0), f(1), f(2)), (F(1,2), F(41,80), F(8,15)))
        self.assertEqual(f(2)-2*f(1)+f(0), F(1,120))


if __name__ == "__main__":
    unittest.main()
