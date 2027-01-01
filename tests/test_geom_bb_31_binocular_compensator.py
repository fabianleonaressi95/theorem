import unittest

from scripts.audit_geom_bb_31_binocular_compensator import audit


class GeomBB31BinocularCompensatorTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.result = audit()

    def test_baseline_and_exchange_generate_orthonormal_plane(self):
        self.assertTrue(self.result["orthonormal_compensator_frame"])
        self.assertTrue(self.result["projector_exchange_invariant"])

    def test_induced_action_is_order_four(self):
        self.assertEqual(self.result["E_action_on_C"], "B=-A=[[0,-1],[1,0]], B^2=-I2")

    def test_tensor_cancels_central_obstruction(self):
        self.assertEqual(self.result["tensor_action_square"], "I4")
        self.assertTrue(self.result["fixed_tensor_nonzero"])
        self.assertEqual(
            self.result["fixed_tensor"],
            "Hminus tensor c2 + Hplus tensor c1",
        )
        self.assertEqual(self.result["plus_minus_eigenspace_dimensions"], [2, 2])

    def test_projected_connection_and_normal_coupling_are_distinguished(self):
        self.assertEqual(self.result["block_connection_projected_generator_checks"], 9)
        self.assertTrue(self.result["projected_connection_coefficients_zero_in_adapted_frame"])
        self.assertTrue(self.result["normal_second_fundamental_form_nonzero_witness"])


if __name__ == "__main__":
    unittest.main()
