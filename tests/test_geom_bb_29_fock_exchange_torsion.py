import unittest

from scripts.audit_geom_bb_29_fock_exchange_torsion import audit


class GeomBB29FockExchangeTorsionTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.result = audit()

    def test_order_four_lift(self):
        self.assertEqual(self.result["E"]["square"], "-I6")
        self.assertEqual(self.result["E"]["determinant"], 1)
        self.assertEqual(self.result["E0"]["square"], "I6")

    def test_complex_structure_and_connection_covariance(self):
        self.assertEqual(self.result["relative_complex_structure_checks"], 24)
        self.assertEqual(self.result["connection_generator_pairs"], 9)

    def test_exterior_lift_central_square(self):
        self.assertEqual(self.result["exterior_degree_square_checks"], 64)

    def test_torsion_plane_but_not_torsion_line(self):
        t = self.result["torsion_form_action"]
        self.assertEqual(t["E_Hminus"], "-Hplus")
        self.assertEqual(t["E_Hplus"], "Hminus")
        self.assertFalse(t["Hminus_line_E_invariant"])
        self.assertTrue(t["span_Hminus_Hplus_E_invariant"])

    def test_torsion_operator_is_not_a_connection_coefficient(self):
        t = self.result["torsion_operator"]
        self.assertTrue(t["self_adjoint"])
        self.assertFalse(t["real_skew_adjoint_connection_coefficient"])
        self.assertEqual(t["E_conjugate"], "K(-Hplus)")


if __name__ == "__main__":
    unittest.main()
