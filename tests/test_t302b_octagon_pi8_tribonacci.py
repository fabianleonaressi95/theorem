import unittest
from scripts.audit_t302b_octagon_pi8_tribonacci import audit

class T302BOctagonPi8Tests(unittest.TestCase):
    def test_octagon_half_step_is_not_rotation_step(self):
        g = audit()["exact_angle_lattice"]
        self.assertEqual(g["C8_step"]["degrees"], 45)
        self.assertEqual(g["octagon_half_step_pi_over_8"]["degrees"], 22.5)
        self.assertEqual(g["generated_rotation_group_by_C6_and_C8_steps"]["degrees"], 15)
        self.assertEqual(g["generated_rotation_group_by_C6_and_C8_steps"]["order"], 24)
        self.assertFalse(g["pi_over_8_in_generated_C24_rotation_lattice"])

    def test_dihedral_axis_offset(self):
        d = audit()["octagon_dihedral_geometry"]
        self.assertEqual(d["vertex_axis_to_adjacent_edge_axis_offset_degrees"], 22.5)
        self.assertTrue(d["pi_over_8_is_a_D8_reflection_axis_offset"])
        self.assertFalse(d["pi_over_8_is_a_C8_rotation"])

    def test_tribonacci_twist_is_not_pi_over_8(self):
        t = audit()["tribonacci_twist_comparison"]
        self.assertFalse(t["equal"])
        self.assertAlmostEqual(t["difference_degrees"], 6.03243959961364, places=12)
        self.assertEqual(t["status"], "SEPARATE_METRIC_QUANTITY")

if __name__ == "__main__":
    unittest.main()
