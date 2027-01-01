import unittest

from scripts.audit_geom_bb_28_local_connection_spin_selection import audit


class GeomBB28LocalConnectionSpinTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.result = audit()

    def test_connection_does_not_generate_channel_reversal(self):
        self.assertEqual(self.result["C"]["determinant"], -1)
        self.assertTrue(self.result["C"]["outside_SO3xSO3"])
        self.assertEqual(self.result["transport_covariance_pairs"], 576)

    def test_connection_alone_does_not_distinguish_the_lifts(self):
        self.assertEqual(self.result["connection_generator_pairs"], 9)

    def test_complex_structure_selects_spin_component(self):
        self.assertEqual(self.result["relative_complex_structure_checks"], 24)

    def test_parity_selection(self):
        p = self.result["parity_orientation_character"]
        self.assertTrue(p["E0_flips_total_fermion_parity"])
        self.assertTrue(p["E_preserves_total_fermion_parity"])

    def test_pin_spin_squares_and_determinants(self):
        self.assertEqual(self.result["E0"]["square"], "I6")
        self.assertEqual(self.result["E0"]["determinant"], -1)
        self.assertEqual(self.result["E"]["square"], "-I6")
        self.assertEqual(self.result["E"]["determinant"], 1)


if __name__ == "__main__":
    unittest.main()
