import unittest

from scripts.audits.t316_relative_factor_swap import run_audit

class RelativeFactorSwapTests(unittest.TestCase):
    def test_exact_chain_map_and_involution(self):
        r = run_audit()
        self.assertEqual(r["status"], "EXACT_COMBINATORIAL")
        self.assertTrue(r["preserves_K"])
        self.assertTrue(r["preserves_relative_cells"])
        self.assertTrue(r["involution_on_all_relative_cells"])
        self.assertTrue(all(x["commutes_with_boundary"] for x in r["chain_map_checks"]))

    def test_induced_homology_action(self):
        r = run_audit()
        self.assertEqual(r["H3_basis_action"], [[0, 1], [1, 0]])
        self.assertEqual(r["H5_basis_action"], [[0, 1], [1, 0]])
        self.assertEqual(r["all_four_generator_signs"], "+1")

if __name__ == "__main__":
    unittest.main()
