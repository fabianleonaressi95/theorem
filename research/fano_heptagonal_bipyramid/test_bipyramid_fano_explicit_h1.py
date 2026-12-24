import unittest

from bipyramid_fano_explicit_h1 import certificate


class ExplicitSingerH1Tests(unittest.TestCase):
    def test_both_fundamental_cycle_bases_have_eight_vectors(self):
        c = certificate()
        self.assertEqual(len(c["source_fundamental_cycle_basis"]), 8)
        self.assertEqual(len(c["target_fundamental_cycle_basis"]), 8)

    def test_singer_matrices_have_order_seven(self):
        c = certificate()
        self.assertTrue(c["source_singer_order_7"])
        self.assertTrue(c["target_singer_order_7"])

    def test_induced_map_is_equivariant(self):
        self.assertTrue(certificate()["equivariance_on_H1"])

    def test_induced_map_rank_one(self):
        self.assertEqual(certificate()["induced_H1_rank"], 1)

    def test_explicit_kernel_basis(self):
        c = certificate()
        self.assertEqual(c["kernel_basis_count"], 7)
        self.assertTrue(c["kernel_annihilated"])
        self.assertEqual(c["kernel_basis_rank"], 7)

    def test_kernel_basis_is_saturated_in_the_integer_cycle_lattice(self):\n        c = certificate()\n        self.assertEqual(c["kernel_saturation_index"], 1)\n        self.assertTrue(c["kernel_is_saturated"])\n\n    def test_image_and_kernel_split_dimensions(self):
        c = certificate()
        self.assertEqual(c["induced_H1_rank"] + c["kernel_basis_count"], 8)


if __name__ == "__main__":
    unittest.main()
