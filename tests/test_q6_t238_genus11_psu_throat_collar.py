import unittest

from audits.q6_t238_genus11_psu_throat_collar import audit


class T238Genus11PsuThroatCollarTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.result = audit()

    def test_surface_and_homology(self):
        self.assertEqual(self.result["source_surface_f_vector"], [40, 180, 120])
        self.assertEqual(self.result["source_surface_genus"], 11)
        self.assertEqual(self.result["source_surface_homology"], ["Z", "Z^22", "Z"])

    def test_product_cell_dimensions(self):
        self.assertEqual(self.result["collar_cell_dimensions"], [240, 1360, 2060, 1200, 240])
        self.assertEqual(self.result["interface_cell_dimensions"], [80, 400, 420, 120])

    def test_exact_chain_and_retraction_certificates(self):
        self.assertTrue(self.result["boundary_squared_zero_over_Z"])
        self.assertTrue(self.result["explicit_deformation_retraction_to_shared_interface"])
        self.assertEqual(self.result["deformation_homotopy_identity"], "dH + Hd = id - i p")

    def test_anti_twin_involution_and_scope(self):
        self.assertTrue(self.result["anti_twin_reflection_is_chain_involution"])
        self.assertFalse(self.result["metric_or_lorentzian_solution"])


if __name__ == "__main__":
    unittest.main()
