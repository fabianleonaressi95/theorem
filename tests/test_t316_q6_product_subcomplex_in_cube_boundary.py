import unittest
from scripts.audits.t316_q6_product_subcomplex_in_cube_boundary import run_audit


class ProductSubcomplexTests(unittest.TestCase):
    def test_cell_counts_and_all_vertices(self):
        result = run_audit()
        self.assertEqual(result["status"], "EXACT_CERTIFICATE")
        self.assertEqual(result["ambient_6_cube_boundary_cell_counts_C0_to_C5"],
                         [64, 192, 240, 160, 60, 12])
        self.assertEqual(result["product_subcomplex_cell_counts_C0_to_C4"],
                         [64, 192, 240, 144, 36])
        self.assertTrue(result["all_64_6_cube_vertices_included_once"])

    def test_exact_boundary_inclusion(self):
        result = run_audit()
        self.assertEqual(result["ambient_boundary_comparison_degrees"], [1, 2, 3, 4])
        self.assertEqual(result["product_boundary_nonzero_entries_C1_to_C4"],
                         [384, 960, 864, 288])
        self.assertEqual(result["omitted_ambient_cells_C3_C4_C5"], [16, 24, 12])


if __name__ == "__main__":
    unittest.main()
