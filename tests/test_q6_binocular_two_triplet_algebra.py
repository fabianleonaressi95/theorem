import unittest

from scripts.audit_q6_binocular_two_triplet_algebra import run


class BinocularTwoTripletAlgebraTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.result = run()

    def test_two_commuting_rotation_algebras(self):
        self.assertTrue(self.result["left_su2_commutators_exact"])
        self.assertTrue(self.result["right_su2_commutators_exact"])
        self.assertTrue(self.result["left_right_cross_commutators_zero"])

    def test_existing_observer_action_is_diagonal(self):
        self.assertTrue(self.result["diagonal_generators_are_sums"])

    def test_spin_lift_center(self):
        self.assertTrue(self.result["left_2pi_spin_lift_is_minus_identity"])
        self.assertTrue(self.result["right_2pi_spin_lift_is_minus_identity"])
        self.assertTrue(self.result["simultaneous_diagonal_2pi_lift_is_plus_identity"])


if __name__ == "__main__":
    unittest.main()
