import unittest

from scripts.audits.audit_desargues_projective_coordinates import (
    desargues_determinant,
    exact_rational_certificate,
    small_characteristic_regressions,
)


class DesarguesProjectiveCoordinateTests(unittest.TestCase):
    def test_symbolic_determinant_is_zero_polynomial_over_integers(self):
        self.assertEqual(desargues_determinant(), 0)

    def test_rational_certificate_checks_representatives_and_incidences(self):
        self.assertTrue(exact_rational_certificate())

    def test_small_characteristics(self):
        self.assertTrue(small_characteristic_regressions())


if __name__ == "__main__":
    unittest.main()
