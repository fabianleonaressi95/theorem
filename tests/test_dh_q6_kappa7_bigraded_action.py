import unittest
import sympy as sp
from audits.dh_q6_kappa7_bigraded_action import A,A36,B,Gamma,G72,H,I36,I2,P,T,T0,TAUX,audit
class BigradedActionTests(unittest.TestCase):
 def test_orbit_lift_and_full_action_are_C6_invariant(self):
  self.assertEqual(T0*B,B*T0); self.assertEqual(T*H,H*T)
 def test_antipodal_parity(self):
  coupling=sp.kronecker_product(TAUX,B)
  diagonal=sp.kronecker_product(I2,A36+I36+B**2)
  self.assertEqual(Gamma*coupling*Gamma,-coupling)
  self.assertEqual(Gamma*diagonal*Gamma,diagonal)
 def test_trace_metric_self_adjointness(self):
  self.assertEqual(H.T*G72,G72*H); self.assertEqual(T.T*G72*T,G72)
 def test_exact_positive_square_decomposition(self):
  self.assertEqual(A36+I36+B**2+B,A36+(B+sp.Rational(1,2)*I36)**2+sp.Rational(3,4)*I36)
  self.assertEqual(A36+I36+B**2-B,A36+(B-sp.Rational(1,2)*I36)**2+sp.Rational(3,4)*I36)
  x=sp.Symbol("x")
  self.assertEqual(sp.expand(A.charpoly(x).as_expr()-(x-1)*(x-sp.Rational(1,5))**5),0)
 def test_audit_does_not_claim_alpha(self):
  r=audit(); self.assertTrue(r["C6_covariance_exact"]); self.assertFalse(r["alpha_or_physical_coupling_derived"])
if __name__=="__main__": unittest.main()
