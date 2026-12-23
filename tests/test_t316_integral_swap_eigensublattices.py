import unittest

from scripts.audits.t316_integral_swap_eigensublattices import run_audit


class IntegralSwapEigensublatticeTests(unittest.TestCase):
    def test_exact_integral_eigenchains(self):
        result = run_audit()
        self.assertEqual(result["status"], "EXACT_COMBINATORIAL")
        for group in ("H3", "H5"):
            self.assertTrue(result["groups"][group]["S_plus_equals_plus"])
            self.assertTrue(result["groups"][group]["S_minus_equals_minus"])

    def test_index_two_lattice_and_mod_two_collapse(self):
        result = run_audit()
        self.assertEqual(result["integral_eigenbasis_columns"], [[1, 1], [1, -1]])
        self.assertEqual(result["change_of_basis_determinant"], -2)
        self.assertEqual(result["eigensublattice_index_in_H"], 2)
        self.assertEqual(result["mod2"]["fixed_space_dimension_over_F2"], 1)
        self.assertEqual(result["mod2"]["S_minus_I_rank_over_F2"], 1)


if __name__ == "__main__":
    unittest.main()
