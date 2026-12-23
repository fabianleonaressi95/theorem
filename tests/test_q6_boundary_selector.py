import unittest
from scripts.audit_q6_boundary_selector import audit, invariant_selector_without_boundary, select_from_boundary, swap

class TestQ6BoundarySelector(unittest.TestCase):
    def test_no_fixed_branch_under_exchange(self):
        self.assertEqual(invariant_selector_without_boundary(), [])
        self.assertNotEqual(swap("L"), "L")
        self.assertNotEqual(swap("R"), "R")
    def test_exchange_odd_boundary_selects_covariantly(self):
        for d in (-9, -1, 1, 9): self.assertEqual(select_from_boundary(-d), swap(select_from_boundary(d)))
    def test_symmetric_boundary_does_not_select(self):
        self.assertIsNone(select_from_boundary(0))
    def test_audit_summary(self):
        self.assertEqual(audit()["exchange_fixed_sides"], [])

if __name__ == "__main__": unittest.main()