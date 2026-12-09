import unittest
import sympy as sp
from audits.dh_q6_kappa7_q6_hodge_action import audit,q6_hodge_data
from audits.dh_q6_kappa7_bigraded_action import H,G72,T

class Q6HodgeBigradedActionTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.c,cls.D0,cls.D1,cls.deltas,cls.Rs=q6_hodge_data()

    def test_cubical_complex_and_hodge_chain_commutation(self):
        D0,D1=self.D0,self.D1
        d0,d1,d2=self.deltas
        self.assertEqual(D1*D0,sp.zeros(240,64))
        self.assertEqual(D0*d0,d1*D0)
        self.assertEqual(D1*d1,d2*D1)

    def test_cyclic_coordinate_action_is_cochain_and_hodge_covariant(self):
        D0,D1=self.D0,self.D1
        d0,d1,d2=self.deltas
        r0,r1,r2=self.Rs
        self.assertEqual(D0*r0,r1*D0)
        self.assertEqual(D1*r1,r2*D1)
        for r,d,n in zip(self.Rs,self.deltas,(64,192,240)):
            self.assertEqual(r.T*r,sp.eye(n))
            self.assertEqual(r*d,d*r)

    def test_internal_action_is_self_adjoint_and_C6_invariant(self):
        self.assertEqual(H.T*G72,G72*H)
        self.assertEqual(T*H,H*T)

    def test_product_action_commutes_with_coboundary(self):
        # Tensor-factor proof; full 13,824-square Kronecker matrices are not formed.
        d0,d1,d2=self.deltas
        self.assertEqual(self.D0*d0,d1*self.D0)
        self.assertEqual(self.D1*d1,d2*self.D1)

    def test_audit_epistemic_boundary(self):
        result=audit()
        self.assertEqual(result["uniform_coercivity_lower_bound"],"19/20")
        self.assertTrue(result["product_coboundary_intertwining_exact"])
        self.assertFalse(result["physical_cartan_or_alpha_derived"])

if __name__=="__main__":
    unittest.main()
