import unittest

from scripts.audits.audit_desargues_projective_coordinates import (
    desargues_determinant,
    exact_rational_specialization,
)


class DesarguesProjectiveCoordinateTests(unittest.TestCase):
    def test_symbolic_determinant_is_zero_polynomial(self):
        self.assertEqual(desargues_determinant(), 0)

    def test_exact_rational_specialization(self):
        self.assertTrue(exact_rational_specialization())


if __name__ == "__main__":
    unittest.main()
