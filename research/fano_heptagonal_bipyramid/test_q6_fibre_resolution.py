import unittest
from q6_fibre_resolution import audit_fibre_resolution, fibre_decomposition
from q6_cubical_chain_map import cubical_cells

class FibreResolutionTests(unittest.TestCase):
    def test_exact_fibre_dimensions(self):
        result = audit_fibre_resolution()
        self.assertEqual(result["uniform_non_degenerate_fibres"],
                         {0: True, 1: True, 2: True})
        self.assertEqual(result["degenerate_square_auxiliary_variables"], 48)
        self.assertTrue(result["all_exact_checks_pass"])

    def test_every_source_cell_is_accounted_for(self):
        for degree in range(3):
            fibres = fibre_decomposition(degree)
            grouped = [cell for values in fibres.values()
                       for cell, _sign in values]
            if degree < 2:
                self.assertEqual(len(grouped), len(cubical_cells(6, degree)))
            else:
                self.assertEqual(len(grouped), 192)
                self.assertEqual(len(cubical_cells(6, degree)) - len(grouped), 48)

    def test_boundary_is_one_step(self):
        result = audit_fibre_resolution()
        self.assertTrue(result["boundary_has_radius_one_cell_support"])
        self.assertTrue(all(result["cellular_boundary_squared_zero"].values()))

if __name__ == "__main__":
    unittest.main()
