import unittest
from scripts.audit_q6_majorana_joint_model import audit_joint_model

class TestMajoranaJointModel(unittest.TestCase):
    def test_six_majoranas_and_five_sector_bits(self):
        r=audit_joint_model()
        self.assertEqual(r["sector_count"],32)
        self.assertEqual(r["sector_dimension_distribution"],{"2":32})
        self.assertEqual(r["Q6_coordinate_order"],["x1","x2","x3","x4","x5","x0"])
        self.assertLess(r["max_sector_projector_idempotence_error"],1e-12)
        self.assertEqual(r["clifford_relations"],"PASS")
    def test_majorana_parity_is_the_five_coordinate_product(self):
        r=audit_joint_model()
        self.assertLess(r["fermion_parity_identity_error"],1e-12)
        self.assertEqual(r["fixed_parity_subspace_dimensions"],{"even":32,"odd":32})
        self.assertEqual(r["sectors_per_fixed_parity"],16)

    def test_logical_qubit_is_preserved(self):
        self.assertTrue(audit_joint_model()["logical_X_Z_commute_with_majoranas_and_sectors"])
    def test_model_escapes_commutant_only_no_go(self):
        r=audit_joint_model()
        self.assertFalse(r["majoranas_commute_with_all_sector_observables"])
        self.assertEqual(r["status"],"EXACT_CONSTRUCTIVE_MODEL_NOT_CANONICAL_Q6_CSS_MAP")

if __name__=="__main__": unittest.main()
