import unittest

from scripts.audit_geom_bb_31_binocular_compensator import audit


class GeomBB31BinocularCompensatorTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.result = audit()

    def test_baseline_generates_order_four_compensator_plane(self):
        self.assertTrue(self.result["baseline_compensator_frame_orthonormal"])
        self.assertEqual(self.result["compensator_action"], "B=-A; B^2=-I2")
        self.assertTrue(self.result["projector_exchange_invariant"])

    def test_tensor_cancels_central_obstruction(self):
        self.assertEqual(self.result["tensor_action_square"], "I4")
        self.assertTrue(self.result["fixed_tensor_nonzero"])

    def test_wedge_descent_is_nonzero_and_exchange_invariant(self):
        self.assertTrue(self.result["wedge_image_nonzero"])
        self.assertTrue(self.result["Lambda4E_Xi_equals_Xi"])
        self.assertEqual(
            self.result["Xi_coefficients"],
            {"e0123": "1/9", "e0124": "4/9", "e0125": "-8/9", "e0345": "-1"},
        )

    def test_fock_operator_is_even_self_adjoint_and_invariant(self):
        self.assertEqual(self.result["Fock_operator_dimension"], 64)
        self.assertTrue(self.result["K_Xi_self_adjoint"])
        self.assertTrue(self.result["K_Xi_exchange_invariant"])
        self.assertGreater(self.result["K_Xi_parity_even_nonzero_entries"], 0)

    def test_projected_connection_does_not_hide_normal_coupling(self):
        self.assertEqual(self.result["block_connection_projected_generator_checks"], 9)
        self.assertTrue(self.result["projected_connection_coefficients_zero_in_adapted_frame"])
        self.assertTrue(self.result["normal_second_fundamental_form_nonzero_witness"])


if __name__ == "__main__":
    unittest.main()
