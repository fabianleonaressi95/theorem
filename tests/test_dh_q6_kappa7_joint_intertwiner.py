import unittest
import sympy as sp
from audits.dh_q6_kappa7_joint_intertwiner import (
    A_DIR, M_KAPPA7, P, S, audit, normal_basis_intertwiner, sigma,
)

class DHQ6Kappa7JointIntertwinerTests(unittest.TestCase):
    def test_regular_c6_representations_have_exact_intertwiner(self):
        v, X, det = normal_basis_intertwiner()
        self.assertNotEqual(det, 0)
        self.assertEqual(X*P, sigma*X)

    def test_q5_direction_average_is_c6_central(self):
        self.assertEqual(P*A_DIR, A_DIR*P)

    def test_q7_kappa_is_antipodal_odd_not_c6_invariant(self):
        self.assertEqual(S*M_KAPPA7*S, -M_KAPPA7)
        self.assertNotEqual(sigma*M_KAPPA7, M_KAPPA7*sigma)

    def test_weighted_operators_are_not_similar(self):
        x=sp.Symbol("x")
        cp=sp.factor(A_DIR.charpoly(x).as_expr())
        cq=sp.factor(M_KAPPA7.charpoly(x).as_expr())
        self.assertEqual(sp.expand(cp-(x-1)*(x-sp.Rational(1,5))**5),0)
        self.assertEqual(sp.expand(cq-(x**6-249*x**4+171*x**2-27)),0)
        self.assertNotEqual(cp,cq)

    def test_audit_labels_representation_and_operator_results_separately(self):
        result=audit()
        self.assertTrue(result["C6_representation_intertwiner_exact"])
        self.assertTrue(result["q5_direction_operator_commutes_with_C6"])
        self.assertFalse(result["q7_kappa_operator_commutes_with_C6"])
        self.assertFalse(result["direct_weighted_operator_similarity"])
        self.assertFalse(result["joint_C6_and_weighted_operator_intertwiner"])

if __name__=="__main__":
    unittest.main()
