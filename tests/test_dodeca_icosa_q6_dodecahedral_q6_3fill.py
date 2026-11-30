import unittest

from audits.dodeca_icosa_q6_dodecahedral_q6_3fill import run_audit


class TestDodecahedralQ6ThreeFill(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.result = run_audit()

    def test_exact_equivariant_chain_map_through_dodecahedron_faces(self):
        r = self.result
        self.assertTrue(r["checks"]["dodecahedron_to_q6_2_boundary_exact"])
        self.assertTrue(r["checks"]["antipodal_equivariance_exact"])
        self.assertTrue(r["checks"]["dodecahedral_fundamental_cycle_closed"])
        self.assertTrue(r["checks"]["antipode_reverses_dodecahedron_orientation"])

    def test_selected_equivariant_extension_annihilates_fundamental_cycle(self):
        r = self.result
        self.assertFalse(r["image_cycle_nonzero"])
        self.assertEqual(r["image_cycle_support"], 0)
        self.assertTrue(r["checks"]["q6_image_is_2_cycle"])
        self.assertTrue(r["checks"]["q6_d2_d3_zero_exact"])
        self.assertTrue(r["checks"]["q6_image_bounds_in_3_chains"])
        self.assertEqual(r["q6_three_chain_filler_support"], 0)

    def test_nonzero_antipodal_orientation_transport_to_q6_2_skeleton(self):
        r = self.result
        for key in (
            "chosen_3chain_is_antipodally_odd",
            "chosen_2cycle_is_antipodally_odd",
            "corrected_chain_map_boundary_exact",
            "corrected_chain_map_antipodal_equivariance",
            "corrected_fundamental_cycle_maps_to_q",
            "corrected_image_is_nonzero",
            "corrected_image_is_2_cycle",
        ):
            self.assertTrue(r["checks"][key], key)
        self.assertGreater(r["corrected_image_cycle_support"], 0)
        self.assertGreater(r["q6_three_chain_filler_support"], 0)

    def test_all_residuals_are_exactly_zero(self):
        self.assertTrue(all(v == "0" for v in self.result["exact_residuals"].values()))


if __name__ == "__main__":
    unittest.main()
