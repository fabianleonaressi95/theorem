import math
import unittest

from scripts.audit_t303_spin_lift_q6 import audit, spin_lift


class T303SpinLiftTests(unittest.TestCase):
    def test_c3_rotation_lift_has_order_six(self):
        q = spin_lift(2 * math.pi / 3)
        self.assertAlmostEqual(q.norm(), 1.0, places=12)
        self.assertAlmostEqual((q ** 3).w, -1.0, places=12)
        self.assertAlmostEqual((q ** 3).z, 0.0, places=12)
        self.assertAlmostEqual((q ** 6).w, 1.0, places=12)
        self.assertAlmostEqual((q ** 6).z, 0.0, places=12)

    def test_spinor_two_pi_four_pi_periodicity(self):
        self.assertAlmostEqual(spin_lift(2 * math.pi).w, -1.0, places=12)
        self.assertAlmostEqual(spin_lift(4 * math.pi).w, 1.0, places=12)

    def test_pi_over_eight_is_not_a_full_turn_per_eight_steps(self):
        q = spin_lift(math.pi / 8)
        q8, q16, q32 = q ** 8, q ** 16, q ** 32
        self.assertAlmostEqual(q8.w, 0.0, places=12)
        self.assertAlmostEqual(q8.z, 1.0, places=12)
        self.assertAlmostEqual(q16.w, -1.0, places=12)
        self.assertAlmostEqual(q32.w, 1.0, places=12)

    def test_open_links_are_not_claimed_as_proved(self):
        result = audit()
        self.assertEqual(result["status"], "PASS")
        self.assertEqual(result["scope"]["panel_to_spin_connection"], "OPEN")
        self.assertEqual(result["scope"]["tribonacci_to_spin_connection"], "OPEN")


if __name__ == "__main__":
    unittest.main()
