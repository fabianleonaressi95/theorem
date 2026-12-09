import unittest
from scripts.audit_vesica_jitterbug_mt_second_order import audit

class TetrahedralSecondOrderTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.report=audit()
    def test_all_five_samples_pass(self):
        self.assertEqual(self.report["status"],"PASS")
        self.assertEqual(len(self.report["samples"]),5)
        for row in self.report["samples"]:
            with self.subTest(lam=row["lambda"]):
                self.assertEqual(row["jacobian_rank"],113)
                self.assertEqual(row["right_nullity"],7)
                self.assertEqual(row["left_nullity"],7)
                self.assertLess(row["closure_residual_norm"],1e-10)
                self.assertLess(row["tangent_constraint_residual"],1e-7)
                self.assertGreater(row["alignment_with_independent_jacobian_null_mode"],0.99999)
                self.assertLess(row["max_left_null_obstruction_over_step_sizes"],1e-7)
    def test_three_hessian_steps_are_reported(self):
        for row in self.report["samples"]:
            self.assertEqual(set(row["second_order"]),{"0.002","0.001","0.0005"})

if __name__=="__main__": unittest.main()
