"""Tests for the per-4-cube Q6 Cartan decomposition."""
import unittest

from audits import rgs_q6_cartan_cellwise_discrepancy as cellwise
from audits import rgs_q6_link_cartan_feec as q


class CellwiseDiscrepancyTests(unittest.TestCase):
    def test_sixty_cells_reconcile_with_global_flat_audit(self):
        flat = {(u, v): q.I2 for u, v, _ in q.q6_edges()}
        result = cellwise.decompose_background(
            flat, "flat_identity_test", varied_key=(0, 1), generator_index=0)
        self.assertEqual(result["four_cells"], 60)
        for error in result["global_reconciliation_abs_errors"].values():
            self.assertLess(error, 1e-10)
        self.assertLess(abs(result["sums"]["cell_discrepancy"]), 1e-10)

    def test_nonflat_three_sector_split_reconciles(self):
        result = cellwise.decompose_background(
            q.LINKS, "existing_nonflat_test", varied_key=(0, 1), generator_index=0)
        self.assertEqual(result["four_cells"], 60)
        for row in result["cells"]:
            self.assertLess(abs(row["three_sector_reconciliation_error"]), 1e-10)
            self.assertLess(abs(row["curvature_sector_reconciliation_error"]), 1e-10)
        for error in result["global_reconciliation_abs_errors"].values():
            self.assertLess(error, 1e-10)

    def test_incident_cell_reduction_matches_full_cell_audit(self):
        full = cellwise.decompose_background(
            q.LINKS, "existing_nonflat_full_test",
            varied_key=(0, 1), generator_index=0)
        reduced = cellwise.decompose_direction(
            q.LINKS, "existing_nonflat_reduced",
            varied_key=(0, 1), generator_index=0)
        self.assertEqual(reduced["incident_four_cells"], 10)
        for key in full["sums"]:
            self.assertAlmostEqual(reduced["sums"][key], full["sums"][key], places=10)
        self.assertLess(reduced["max_abs_three_sector_reconciliation_error"], 1e-10)
        self.assertLess(reduced["max_abs_curvature_sector_reconciliation_error"], 1e-10)

    def test_incident_cell_selection_at_upper_corner_edge(self):
        cells = cellwise.incident_four_cells((62, 63))
        self.assertEqual(len(cells), 10)
        for _, (free, base) in cells:
            self.assertIn(0, free)
            fixed_mask = 0b111111 ^ sum(1 << axis for axis in free)
            self.assertEqual(base & fixed_mask, 62 & fixed_mask)

    def test_cell_rows_retain_separate_action_sectors(self):
        flat = {(u, v): q.I2 for u, v, _ in q.q6_edges()}
        result = cellwise.decompose_background(
            flat, "flat_identity_test", varied_key=(0, 1), generator_index=0)
        for row in result["cells"]:
            self.assertAlmostEqual(
                row["action_total"],
                row["action_coframe_sector"] + row["action_curvature_sector"],
                places=10)
            self.assertLess(abs(row["three_sector_reconciliation_error"]), 1e-10)
            self.assertLess(abs(row["curvature_sector_reconciliation_error"]), 1e-10)


if __name__ == "__main__":
    unittest.main(verbosity=2)
