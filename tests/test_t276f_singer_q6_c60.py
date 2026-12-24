import unittest
from scripts.audits.t276f_singer_q6_c60 import audit, gf8_mul, mat_vec


class SingerFanoQ6Test(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.d = audit()

    def test_exact_status(self):
        self.assertEqual(self.d["status"], "PASS_T276F_SINGER_FANO_Q6")

    def test_gf8_cycle_and_matrix(self):
        powers = self.d["field"]["primitive_element_powers_as_bit_vectors"]
        self.assertEqual(len(set(powers)), 7)
        self.assertEqual(set(powers), set(range(1, 8)))
        M = self.d["field"]["multiplication_by_alpha_matrix_rows"]
        for v in range(8):
            self.assertEqual(mat_vec(M, v), gf8_mul(2, v))

    def test_fano_difference_set(self):
        f = self.d["fano"]
        self.assertEqual((f["points"], f["lines"]), (7, 7))
        self.assertTrue(f["all_cyclic_translates_match_subspace_lines"])
        self.assertEqual(f["cyclic_difference_set"], [0, 1, 3])

    def test_gl32_two_transitive(self):
        g = self.d["gl32"]
        self.assertEqual(g["order"], 168)
        self.assertEqual(g["faithful_degree_7_permutations"], 168)
        self.assertTrue(g["two_transitive_on_ordered_distinct_pairs"])
        self.assertEqual(g["ordered_pair_orbit_size"], 42)

    def test_q6_orbits(self):
        self.assertEqual(self.d["q6"]["orbit_sizes"], [1, 7, 7, 49])

    def test_projective_eight_point_correction(self):
        p = self.d["eight_trigrams_vs_P1_F7"]
        self.assertTrue(p["set_bijection_possible"])
        self.assertFalse(p["equivariant_identification_certified"])

    def test_a5_obstruction(self):
        c = self.d["c60_a5"]
        self.assertFalse(c["singer_c7_embeds"])
        self.assertEqual(c["a5_element_orders"], [1, 2, 3, 5])


if __name__ == "__main__":
    unittest.main()
