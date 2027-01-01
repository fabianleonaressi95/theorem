import unittest

from scripts.audit_geom_bb_33_explicit_fano_bivector_intertwiner import run


class GeomBB33ExplicitFanoBivectorIntertwinerTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = run()

    def test_unique_physical_bivector_channel(self):
        self.assertEqual(self.data["v6_multiplicity_in_wedge2_v6"], 0)
        self.assertEqual(self.data["v8_multiplicity_in_wedge2_v6"], 1)
        self.assertEqual(self.data["hom_W_to_wedge2_v6_dimension"], 1)

    def test_explicit_map_is_rank_eight(self):
        self.assertEqual(self.data["intertwiner_rank"], 8)
        self.assertEqual(self.data["kernel_dimension"], 6)
        self.assertEqual(self.data["image_dimension"], 8)

    def test_all_168_equivariance_identities(self):
        self.assertEqual(self.data["intertwiner_equivariance_failures"], 0)

    def test_kills_canonical_v6_summand(self):
        self.assertTrue(self.data["annihilates_canonical_V6_inclusion"])

    def test_exact_matrix_is_the_reynolds_average(self):
        self.assertTrue(self.data["intertwiner_is_N_over_168"])
        self.assertEqual(self.data["group_order"], 168)


if __name__ == "__main__":
    unittest.main()
