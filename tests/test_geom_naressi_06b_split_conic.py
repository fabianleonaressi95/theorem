import unittest
from fractions import Fraction as F
import audit_geom_naressi_06b_split_conic as audit


class SplitConicLiftTests(unittest.TestCase):
    def test_split_conic(self):
        audit.verify_split_lift()

    def test_pascal_exact(self):
        audit.verify_pascal()

    def test_brianchon_exact(self):
        audit.verify_brianchon()

    def test_sheet_exchange_and_chirotope(self):
        audit.verify_sheet_exchange_and_chirotope()

    def test_fixed_boundary_exact(self):
        audit.verify_fixed_boundary()


if __name__ == "__main__":
    unittest.main()
