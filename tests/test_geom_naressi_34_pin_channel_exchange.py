import unittest

from scripts.audit_geom_naressi_34_pin_channel_exchange import audit


class TestGeomNaressi34PinChannelExchange(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.result = audit()

    def test_orientation_reversing_exchange(self):
        self.assertEqual(self.result["exchange_determinant"], -1)
        self.assertEqual(self.result["exchange_square"], "I6")
        self.assertFalse(self.result["spin6_implementer_exists"])

    def test_standard_pin_and_ordinary_adjoint_are_distinguished(self):
        self.assertEqual(
            self.result["standard_pin_lift"],
            "q=w1*w2*w3 under twisted adjoint",
        )
        self.assertEqual(
            self.result["ordinary_adjoint_implementer"],
            "p=v1*v2*v3",
        )

    def test_phase_normalized_operator_is_an_involution(self):
        self.assertEqual(self.result["ordinary_implementer_square"], "-I8")
        self.assertEqual(self.result["S_square"], "I8")
        self.assertTrue(self.result["S_hermitian"])

    def test_all_six_majoranas_are_exchanged(self):
        self.assertTrue(self.result["all_six_generator_exchange_identities"])
        self.assertEqual(self.result["clifford_anticommutator_checks"], 36)

    def test_exchange_reverses_fermion_parity(self):
        self.assertEqual(
            self.result["S_parity_conjugation"],
            "S P_f S^{-1} = -P_f",
        )
        self.assertFalse(self.result["fixed_parity_sector_preserved"])


if __name__ == "__main__":
    unittest.main()
