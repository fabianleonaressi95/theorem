import unittest

from audits.dodeca_icosa_q6_dodecahedral_rp2_local_system import run_audit


class TestDodecahedralRP2LocalSystem(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.result = run_audit()

    def test_t146_dodecahedron_quotient_is_rp2(self):
        r = self.result
        self.assertEqual(r["source_cell_counts"], [20, 30, 12])
        self.assertEqual(r["quotient"], "RP^2")
        self.assertEqual(
            r["local_systems"]["trivial"]["chain_dimensions_degrees_0_to_2"],
            [10, 15, 6],
        )
        self.assertEqual(
            r["local_systems"]["trivial"]["boundary_ranks_degrees_1_to_2_mod_prime"],
            [9, 6],
        )
        self.assertEqual(
            r["local_systems"]["trivial"]["betti_degrees_0_to_2"], [1, 0, 0]
        )

    def test_orientation_local_system_retains_top_class(self):
        r = self.result["local_systems"]["orientation_sign"]
        self.assertEqual(r["boundary_ranks_degrees_1_to_2_mod_prime"], [10, 5])
        self.assertEqual(r["betti_degrees_0_to_2"], [0, 0, 1])
        self.assertTrue(r["ranks_certified_over_Q"])
        self.assertEqual(r["d_squared_max_abs_residual"], 0)

    def test_relative_cylinder_moves_top_class_to_degree_three(self):
        r = self.result["relative_cylinder"]
        self.assertEqual(r["trivial_relative_betti_degrees_1_to_3"], [1, 0, 0])
        self.assertEqual(r["orientation_sign_relative_betti_degrees_1_to_3"],
                         [0, 0, 1])
        self.assertIn("not the internal PSU/Anti-Twin", self.result["distinction"])


if __name__ == "__main__":
    unittest.main()
