import unittest

from audits.q6_e0_limit import (
    bernoulli_flip_invariance_checks,
    finite_cube_selector_audit,
    finite_prefix_convergence_audit,
    finite_flip_equivalent,
    finite_selector,
    limit_obstruction_examples,
)


class TestQ6E0FiniteSelectorLimit(unittest.TestCase):
    def test_finite_selectors_choose_orbit_representatives(self):
        for x in ((0, 0, 0), (0, 1, 0), (1, 1, 1), (1, 0, 1, 0)):
            for n in range(len(x) + 1):
                y = finite_selector(x, n)
                self.assertTrue(finite_flip_equivalent(x, y, n))
                self.assertEqual(y[:n], (0,) * n)
                self.assertEqual(y[n:], x[n:])

    def test_exhaustive_finite_cube_audit(self):
        result = finite_cube_selector_audit(6)
        self.assertEqual(result["status"], "EXACT_FINITE_CHECK")
        self.assertEqual(result["words_checked"], sum(2**n for n in range(7)))

    def test_limit_obstruction_is_not_mislabelled_as_finite_proof(self):
        result = limit_obstruction_examples(16)
        self.assertEqual(result["status"], "FINITE_EXAMPLES_ONLY")
        self.assertIn("not by finite truncation", result["warning"])
        for example in result["examples"].values():
            self.assertTrue(example["finite_selectors_are_in_finite_flip_orbit"])

    def test_coordinatewise_stabilization_on_finite_prefix(self):
        x = (1, 0, 1, 1, 0, 1, 0, 1)
        result = finite_prefix_convergence_audit(x, len(x))
        self.assertEqual(result["status"], "EXACT_FINITE_PREFIX_CHECK")
        self.assertGreater(result["coordinate_stabilization_checks"], 0)
        self.assertIn("finite truncation", result["scope"])

    def test_bernoulli_finite_cylinder_invariance(self):
        result = bernoulli_flip_invariance_checks(5)
        self.assertEqual(result["status"], "EXACT_FINITE_CYLINDER_CHECK")
        self.assertGreater(result["checks"], 0)


if __name__ == "__main__":
    unittest.main()
