import unittest

from scripts.audit_geom_bb_27_vesica_pin_spin_choice import audit


class GeomBB27VesicaPinSpinTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.result = audit()

    def test_tetrahedral_duality_is_not_the_compensating_sign(self):
        self.assertEqual(self.result["dual_tetrahedra_parity_checks"], 8)

    def test_unsigned_eye_exchange_is_pin_type(self):
        data = self.result["E0_unsigned_eye_channel_exchange"]
        self.assertEqual(data["square"], "I6")
        self.assertEqual(data["determinant"], -1)
        self.assertEqual(data["negative_eigenspace_dimension"], 3)
        self.assertEqual(data["Pin_plus_lift_square"], -1)
        self.assertEqual(data["Pin_minus_lift_square"], 1)

    def test_spin_branch_requires_one_channel_reversal(self):
        data = self.result["E_spin_compensated_exchange"]
        self.assertEqual(data["square"], "-I6")
        self.assertEqual(data["determinant"], 1)
        self.assertEqual(data["C_one_channel_reversal_determinant"], -1)

    def test_relative_complex_structure_covariance(self):
        self.assertEqual(self.result["relative_complex_structure_checks"], 48)


if __name__ == "__main__":
    unittest.main()
