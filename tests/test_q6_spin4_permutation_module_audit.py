import unittest

from audits.q6_spin4_permutation_module_audit import run_audit


class Q6PermutationModuleAuditTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.result = run_audit()

    def test_group_and_orbital_counts(self):
        self.assertEqual(self.result["GL3_2_order"], 168)
        self.assertEqual(self.result["product_group_order"], 28224)
        self.assertEqual(self.result["single_factor_pair_orbit_sizes"], [1, 7, 7, 7, 42])
        self.assertEqual(self.result["product_action_orbitals"], 25)

    def test_module_decomposition_and_no_go(self):
        self.assertEqual(self.result["dimension_check"], 64)
        self.assertEqual(self.result["commutant_dimension"], 25)
        self.assertFalse(self.result["G_equivariant_complex_structure_exists"])
        self.assertFalse(self.result["G_equivariant_quaternionic_structure_exists"])


if __name__ == "__main__":
    unittest.main()
