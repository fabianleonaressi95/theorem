"""Regression tests for the T276-N Ext^1 audit."""
import unittest
from scripts.audits.t276n_a4_ext1 import audit

class TestT276NA4Ext1(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data=audit()

    def test_mackey_double_coset_profile(self):
        self.assertEqual(self.data["normalizer_order"],4)
        self.assertEqual(self.data["double_cosets_by_intersection_order"],{"2":2,"1":2})

    def test_only_m6_self_extension_survives(self):
        self.assertEqual(self.data["M6_self_Ext1_dimension"],2)
        vals=self.data["indecomposable_pair_Ext1_dimensions"]
        self.assertEqual(vals["M6_to_M6"],2)
        self.assertTrue(all(v==0 for k,v in vals.items() if k!="M6_to_M6"))

    def test_q6_and_c60_self_extension_dimensions(self):
        self.assertEqual(self.data["Q_GAP_restricted_A4_Ext1_self_dimension"],72)
        self.assertEqual(self.data["F2_C60_restricted_A4_Ext1_self_dimension"],0)

if __name__=="__main__":
    unittest.main()
