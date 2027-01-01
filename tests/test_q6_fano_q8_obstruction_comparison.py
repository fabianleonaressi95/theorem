import unittest
from scripts.audit_q6_fano_q8_obstruction_comparison import audit

class TestQ6FanoQ8ObstructionComparison(unittest.TestCase):
    def test_restriction_is_q8_and_bianchi_b_is_distinct_cochain_model(self):
        result=audit()
        self.assertEqual(result["status"],"PASS")
        ext=result["Fano_local_extension"]
        self.assertEqual(ext["preimage_in_2O_order"],8)
        self.assertTrue(ext["preimage_equals_binary_Q8"])
        self.assertEqual(ext["factor_set_cocycle_checks"],64)
        self.assertEqual(ext["H2_V4_C2_class"],"NONTRIVIAL")
        self.assertEqual(ext["distinct_nonidentity_pairs_anticommute"],6)
        cube=result["Q6_cubical_B"]
        self.assertEqual(cube["uncorrected_central_defects"],16)
        self.assertEqual(cube["central_B_coboundary_minus_one_cells"],16)
        self.assertEqual(cube["corrected_defects"],0)
        self.assertEqual(result["comparison"]["chain_level_identification_of_the_two_cohomology_models"] if "chain_level_identification_of_the_two_cohomology_models" in result["comparison"] else result["epistemic"]["chain_level_identification_of_the_two_cohomology_models"],"OPEN")

if __name__=="__main__":
    unittest.main()
