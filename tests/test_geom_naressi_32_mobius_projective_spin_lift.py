import unittest

from scripts.audit_geom_naressi_32_mobius_projective_spin_lift import audit


class GeomNaressi32MobiusSpinTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.result = audit()

    def test_projective_loop_has_antipodal_lift(self):
        self.assertIn("RP^2", self.result["base_loop"])

    def test_local_connection_and_global_transition_are_distinguished(self):
        self.assertEqual(self.result["local_projected_connection"], "0")
        self.assertEqual(self.result["frame_transition"], "-I_2")
        self.assertEqual(self.result["vector_plane_holonomy"], "rotation by pi")

    def test_spin_lift_matches_logical_majorana_candidate(self):
        self.assertEqual(self.result["spin_lift"], "+/- gamma3 gamma4")
        self.assertEqual(self.result["chosen_logical_spin_lift"], "i Z_M")
        self.assertEqual(self.result["spin_lift_square"], "-I")


if __name__ == "__main__":
    unittest.main()
