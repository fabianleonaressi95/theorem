import unittest
from audits.pellis_gsr_operator_domains import (
    PHI,
    OPERATOR_DOMAIN,
    QUADRATIC_FORM_DOMAIN,
    operator_domain_partial_sum,
    quadratic_form_partial_sum,
    normalized_geometric_example,
)


class TestPellisGSROperatorDomains(unittest.TestCase):
    def test_domain_definitions_are_distinct(self):
        self.assertIn("phi^(2n)", OPERATOR_DOMAIN)
        self.assertIn("phi^n", QUADRATIC_FORM_DOMAIN)
        self.assertNotEqual(OPERATOR_DOMAIN, QUADRATIC_FORM_DOMAIN)

    def test_example_is_normalized_in_the_infinite_limit(self):
        coefficients = normalized_geometric_example(100)
        self.assertAlmostEqual(sum(abs(c)**2 for c in coefficients), 1.0, places=12)

    def test_example_is_in_form_domain_but_not_operator_domain(self):
        # For c_n=C*phi^(-n), the form summand is C^2*phi^(-n),
        # while the operator-domain summand is C^2 for every n.
        short = normalized_geometric_example(100)
        long = normalized_geometric_example(1000)
        q_short = quadratic_form_partial_sum(short)
        q_long = quadratic_form_partial_sum(long)
        op_short = operator_domain_partial_sum(short)
        op_long = operator_domain_partial_sum(long)
        self.assertGreater(q_long, q_short)
        self.assertLess(q_long - q_short, 1e-10)
        self.assertGreater(op_long, 9.0 * op_short)

    def test_partial_sum_helpers_are_positive(self):
        coefficients = [1.0 + 0j, 0.5 - 0.25j]
        self.assertGreater(quadratic_form_partial_sum(coefficients), 0.0)
        self.assertGreater(operator_domain_partial_sum(coefficients), 0.0)


if __name__ == "__main__":
    unittest.main()
