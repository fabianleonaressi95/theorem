import unittest
from scripts.audit_q6_spin3_octant_lift import audit

class TestQ6Spin3OctantLift(unittest.TestCase):
    def test_dimension_is_configuration_times_spinor_fibre(self):
        r = audit()
        self.assertEqual(r["Q6_configuration_count"], 64)
        self.assertEqual(r["spinor_fibre_dimension"], 2)
        self.assertEqual(r["lifted_complex_dimension"], 128)

    def test_all_octants_have_spinorial_720_degree_period(self):
        r = audit()
        self.assertEqual(r["octant_count"], 8)
        self.assertTrue(r["all_octants_2pi_give_minus_identity"])
        self.assertTrue(r["all_octants_4pi_give_identity"])
        self.assertTrue(r["all_octants_unitary"])

if __name__ == "__main__":
    unittest.main()
