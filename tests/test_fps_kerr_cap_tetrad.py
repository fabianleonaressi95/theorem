import unittest
from scripts.audit_fps_kerr_cap_tetrad import build_report

class FPSKerrCapTetradTests(unittest.TestCase):
    def test_local_kerr_limit(self):
        self.assertEqual(build_report()["local_limit_identity_residual"],"0")
    def test_opposite_spin_metric_pullback(self):
        self.assertTrue(all(x=="0" for x in build_report()["opposite_spin_metric_pullback_residual"]))
    def test_ks_tetrad_reproduces_metric(self):
        self.assertTrue(all(x=="0" for x in build_report()["KS_tetrad_metric_residual"]))
    def test_coframe_pullback(self):
        self.assertTrue(all(x=="0" for x in build_report()["opposite_spin_background_coframe_pullback_residual"]))
    def test_not_mislabeled_carter(self):
        self.assertIn("not Carter principal tetrad",build_report()["tetrad"])

if __name__=="__main__":
    unittest.main()
