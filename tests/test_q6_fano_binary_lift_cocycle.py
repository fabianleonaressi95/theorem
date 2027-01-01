import unittest
from scripts.audit_q6_fano_binary_lift_cocycle import audit

class TestQ6FanoBinaryLiftCocycle(unittest.TestCase):
    def test_binary_lift_defect(self):
        result=audit()
        self.assertEqual(result["status"],"PASS")
        cover=result["binary_cover"]
        self.assertEqual(cover["2O_order"],48)
        self.assertEqual(cover["adjoint_S4_order"],24)
        self.assertFalse(cover["central_extension_splits"])
        lift=result["lifted_Fano_cocycle"]
        self.assertEqual(lift["exact_cocycle_projection_checks"],197568)
        self.assertTrue(lift["nontrivial_central_defect_present"])
        self.assertEqual(sum(lift["central_defect_counts"].values()),197568)

if __name__=="__main__":
    unittest.main()
