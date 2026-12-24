import unittest

from bipyramid_fano_singer_homology import certificate_singer


class SingerHomologyRepresentationTests(unittest.TestCase):
    def test_singer_equivariance_of_both_graph_chain_maps(self):
        c = certificate_singer()
        self.assertTrue(c["singer_chain_equivariance"])
        self.assertTrue(c["chain_map_singer_equivariance"])

    def test_source_and_target_h1_characters(self):
        c = certificate_singer()
        expected = [8, 1, 1, 1, 1, 1, 1]
        self.assertEqual(c["source_H1_character_on_powers_0_to_6"], expected)
        self.assertEqual(c["target_H1_character_on_powers_0_to_6"], expected)

    def test_h1_image_is_trivial_one_dimensional_representation(self):
        c = certificate_singer()
        self.assertEqual(c["induced_H1_map_rank"], 1)
        self.assertEqual(c["image_H1_character"], [1] * 7)

    def test_h1_kernel_is_regular_representation(self):
        c = certificate_singer()
        self.assertEqual(c["kernel_H1_character"], [7, 0, 0, 0, 0, 0, 0])

    def test_kernel_dimension_and_representation_decomposition(self):
        c = certificate_singer()
        self.assertEqual(c["kernel_H1_representation"], "regular Q[C7]")
        self.assertEqual(
            c["regular_QC7_decomposition"],
            "trivial + irreducible 6-dimensional cyclotomic representation",
        )


if __name__ == "__main__":
    unittest.main()
