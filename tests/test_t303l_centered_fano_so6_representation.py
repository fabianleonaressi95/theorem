import unittest
from scripts.audit_t303l_centered_fano_so6_representation import audit
class T303lCenteredFanoSO6Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls): cls.report=audit()
    def test_dimensions_and_faithfulness(self):
        e=self.report["exact_combinatorial"]
        self.assertEqual(e["GL3_2_order"],168)
        self.assertEqual(e["fixed_trivial_line_dimension"],1)
        self.assertEqual(e["orthogonal_complement_dimension"],6)
        self.assertEqual(e["distinct_restricted_representations"],168)
        self.assertTrue(e["faithful_SO6_representation"])
    def test_representation_law(self):
        self.assertEqual(self.report["exact_combinatorial"]["representation_law_pairs_checked"],28224)
    def test_special_orthogonal_residuals(self):
        n=self.report["numerical_checks"]
        self.assertLess(n["max_orthogonality_residual"],1e-12)
        self.assertLess(n["max_determinant_minus_one_residual"],1e-12)
    def test_geometric_claims_remain_open(self):
        e=self.report["epistemic"]
        self.assertEqual(e["Jitterbug_to_SO6_intertwiner"],"OPEN")
        self.assertEqual(e["physical_spin_interpretation"],"OPEN")
if __name__=="__main__": unittest.main()
