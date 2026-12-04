import unittest

from scripts.audit_64tg_40_plus_24_correspondence import audit


class Test64TGSource40Plus24(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.report = audit()

    def test_exact_fcc_model_counts(self):
        model = self.report["coordinate_model"]
        self.assertEqual(model["vertices"], 63)
        self.assertEqual(model["edges"], 240)
        self.assertEqual(model["regular_tetrahedra"], 64)
        self.assertEqual(model["tetrahedron_edge_length"], "a/2")

    def test_axial_incidence_gives_exact_40_plus_24_partition(self):
        result = self.report["source_40_plus_24_partition"]
        self.assertTrue(result["partition_is_disjoint_and_exhaustive"])
        self.assertEqual(len(result["base_40_indices"]), 40)
        self.assertEqual(len(result["added_24_indices"]), 24)
        self.assertEqual(result["base_40_axial_incidence"], {"0": 32, "3": 8})
        self.assertEqual(result["added_24_axial_incidence"], {"1": 24})

    def test_three_added_tetrahedra_at_each_of_eight_corner_stars(self):
        stars = self.report["eight_corner_stars"]
        self.assertEqual(stars["count"], 8)
        self.assertEqual(stars["per_star_counts"], [[4, 3, 1]] * 8)
        self.assertEqual(stars["added_cells_per_star"], [3] * 8)
        self.assertEqual(stars["base_cells_per_star"], [5] * 8)

    def test_complement_has_candidate_20_plus_20_orientation_split(self):
        split = self.report["candidate_two_ivm_orientation_split"]
        self.assertEqual(split["base_40"], {"positive": 20, "negative": 20})
        self.assertEqual(split["added_24"], {"positive": 12, "negative": 12})
        self.assertEqual(split["status"], "EXACT_COUNT_CANDIDATE_GEOMETRY_OPEN")

    def test_ivm_layering_is_not_claimed_without_geometry(self):
        result = self.report["remaining_ivm_question"]
        self.assertFalse(result["two_20_cell_ivms_identified"])
        self.assertFalse(result["10_6_3_1_layering_verified"])
        self.assertEqual(result["status"], "OPEN")


if __name__ == "__main__":
    unittest.main()
