import unittest
from scripts.audit_rizzo_kerr_weyl_moments import audit, curvature_moments

class TestRizzoKerrWeylMoments(unittest.TestCase):
    def test_invalid_parameters(self):
        with self.assertRaises(ValueError): curvature_moments(0.0,2.0,0.2)
        with self.assertRaises(ValueError): curvature_moments(1.0,2.0,1.1)
    def test_positive_finite(self):
        x=curvature_moments(1.0,2.0,0.6,100,60)
        self.assertGreater(x["I2"],0.0)
        self.assertGreater(x["I4"],0.0)
        self.assertGreater(x["rbar"],0.0)
    def test_nonrotating_scale(self):
        x=audit(180,90)["nonrotating_control"]
        self.assertAlmostEqual(x["rbar_ratio"],2.0,places=9)
        self.assertAlmostEqual(x["m_rbar_ratio"],1.0,places=9)
    def test_rotating_proxy_near_but_not_exact(self):
        x=audit(180,90)["fixed_chi_pair"]
        self.assertGreater(x["rbar_ratio"],1.9)
        self.assertLess(x["rbar_ratio"],2.0)
        self.assertGreater(x["m_rbar_ratio"],0.98)
        self.assertLess(x["m_rbar_ratio"],1.0)

if __name__=="__main__": unittest.main()
