import unittest

from q6_hodge_laplacian import audit_hodge_compatibility


class Q6HodgeCompatibilityTests(unittest.TestCase):
    def test_cochain_pullback_commutes_with_coboundary(self):
        result = audit_hodge_compatibility()
        self.assertTrue(result["cochain_pullback_commutes_with_d"])
        for check in result["cochain_checks_degrees_0_1"].values():
            self.assertTrue(check["equal"])

    def test_standard_hodge_laplacian_does_not_intertwine(self):
        result = audit_hodge_compatibility()
        self.assertFalse(result["hodge_laplacian_intertwines_exactly_all_degrees"])
        checks = result["hodge_checks_degrees_0_1_2"]
        self.assertEqual(
            [checks[k]["nonzero_entries"] for k in range(3)],
            [256, 576, 960],
        )
        self.assertEqual(
            [checks[k]["max_absolute_entry"] for k in range(3)],
            [3, 4, 4],
        )

    def test_exact_discrepancy_witnesses_are_present(self):
        checks = audit_hodge_compatibility()["hodge_checks_degrees_0_1_2"]
        self.assertTrue(all(check["first_witness"] is not None
                            for check in checks.values()))


if __name__ == "__main__":
    unittest.main()
