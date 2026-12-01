import unittest

from audits.dodeca_icosa_q6_antipodal_local_system import run_audit


class TestAntipodalLocalSystem(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.result = run_audit()

    def test_antipodal_quotient_is_rp5(self):
        r = self.result
        self.assertEqual(r["quotient"], "boundary of 6-cube / antipode = RP^5")
        self.assertEqual(
            r["untwisted"]["chain_dimensions_degrees_0_to_5"],
            [32, 96, 120, 80, 30, 6],
        )
        self.assertEqual(r["untwisted"]["betti_degrees_0_to_5"],
                         [1, 0, 0, 0, 0, 1])
        self.assertEqual(r["untwisted"]["boundary_ranks_degrees_1_to_5_mod_prime"],
                         [31, 65, 55, 25, 5])

    def test_nontrivial_sign_local_system_is_acyclic_over_Q(self):
        r = self.result
        self.assertEqual(r["local_system"],
                         "rank-one rational local system with monodromy -1")
        self.assertEqual(r["twisted"]["betti_degrees_0_to_5"],
                         [0, 0, 0, 0, 0, 0])
        self.assertTrue(r["twisted"]["ranks_certified_over_Q"])
        self.assertEqual(r["twisted"]["boundary_ranks_degrees_1_to_5_mod_prime"],
                         [32, 64, 56, 24, 6])
        self.assertEqual(r["twisted"]["d_squared_max_abs_residuals"],
                         [0, 0, 0, 0])

    def test_twist_removes_relative_bridge_not_generates_charge(self):
        r = self.result
        self.assertEqual(
            r["relative_cylinder"]["untwisted_relative_betti_degrees_1_to_6"],
            [1, 0, 0, 0, 0, 1],
        )
        self.assertEqual(
            r["relative_cylinder"]["twisted_relative_betti_degrees_1_to_6"],
            [0, 0, 0, 0, 0, 0],
        )
        self.assertEqual(r["relative_cylinder"]["sheet_reflection_character"], -1)
        self.assertIn("distinct from", r["distinction"])
        self.assertIn("does not create", r["interpretation"])


if __name__ == "__main__":
    unittest.main()
