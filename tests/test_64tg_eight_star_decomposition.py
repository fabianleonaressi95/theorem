import unittest

from scripts.audit_64tg_eight_star_decomposition import audit


class Test64TGEightStarDecomposition(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.report = audit()

    def test_exact_fcc_source_counts(self):
        model = self.report["coordinate_model"]
        self.assertEqual(model["vertices"], 63)
        self.assertEqual(model["edges"], 240)
        self.assertEqual(model["regular_tetrahedra"], 64)
        self.assertEqual(model["physical_edge_length"], "a/2")

    def test_eight_corner_stars_partition_all_tetrahedra(self):
        stars = self.report["eight_star_partition"]
        self.assertEqual(stars["star_count"], 8)
        self.assertEqual(stars["tetrahedra_per_star"], [8] * 8)
        self.assertEqual(stars["unique_tetrahedra_covered"], 64)
        self.assertEqual(stars["partition_multiplicity"], {"1": 64})
        self.assertEqual(stars["inside_outside_per_star"], [[7, 1]] * 8)

    def test_all_octahedral_faces_have_one_tetrahedral_incident_cell(self):
        stars = self.report["eight_star_partition"]["stars"]
        self.assertTrue(all(x["each_octahedron_face_has_one_tetrahedron"] for x in stars))
        self.assertTrue(all(x["octahedron_triangular_faces"] == 8 for x in stars))

    def test_six_axial_cavities_are_overlapping_not_disjoint_stars(self):
        axial = self.report["six_axial_cavity_incidence"]
        self.assertEqual(axial["tetrahedra_per_cavity"], [8] * 6)
        self.assertEqual(
            axial["tetrahedron_multiplicity_distribution"],
            {"0": 32, "1": 24, "3": 8},
        )

    def test_40_plus_24_is_not_fabricated_from_eight_star_partition(self):
        source = self.report["source_40_plus_24_correspondence"]
        self.assertEqual(source["status"], "NOT_IDENTIFIED")
        self.assertEqual(
            self.report["epistemic_status"]["40_plus_24_source_decomposition"],
            "NOT_RECONSTRUCTED",
        )


if __name__ == "__main__":
    unittest.main()
