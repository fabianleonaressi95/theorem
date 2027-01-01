import unittest
from scripts.audit_q6_majorana_clifford import audit

class TestMajoranaAudit(unittest.TestCase):
    def test_clifford_and_so6(self):
        r=audit()
        self.assertTrue(r["checks"]["PASS"])
        self.assertEqual(r["counts"]["so6_bivectors"],15)
    def test_six_majoranas_are_three_complex_modes(self):
        r=audit()["counts"]
        self.assertEqual(r["complex_fermion_modes"],3)
        self.assertEqual(r["independent_fermion_parities"],3)
    def test_conditional_commutant_obstruction(self):
        r=audit()["conditional_no_go"]
        self.assertFalse(r["five_fit"])
        self.assertEqual(r["max_independent_commuting_bits_in_multiplicity"],3)
    def test_no_css_mapping_claimed(self):
        r=audit()["identification"]
        self.assertFalse(r["CSS_logical_X_mapped"])
        self.assertFalse(r["CSS_logical_Z_mapped"])

if __name__=="__main__": unittest.main()
