import unittest

from audits.t284_h3_q6_noncentral_fourier_blocks import audit


class T284Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.result = audit()

    def test_six_sylow_five_subgroups(self):
        self.assertEqual(self.result["sylow5_subgroup_count"], 6)

    def test_all_rational_fourier_blocks_present(self):
        blocks = self.result["blocks"]
        self.assertEqual(len(blocks), 4)
        self.assertEqual(
            {(b["irrep"], b["C2_sign"]) for b in blocks},
            {("4", "+"), ("4", "-"), ("5", "+"), ("5", "-")},
        )
        self.assertEqual({b["degree"] for b in blocks}, {4, 5})

    def test_exact_matrix_shapes_and_integer_entries(self):
        for block in self.result["blocks"]:
            matrix = block["matrix"]
            degree = block["degree"]
            self.assertEqual(len(matrix), degree)
            self.assertTrue(all(len(row) == degree for row in matrix))
            self.assertTrue(all(type(x) is int for row in matrix for x in row))

    def test_matrix_traces_match_character_traces(self):
        self.assertTrue(self.result["trace_crosscheck_against_T283"])

    def test_representation_laws_were_checked(self):
        self.assertTrue(
            self.result["representation_laws_checked_for_all_group_pairs"]
        )

    def test_open_boundaries_are_explicit(self):
        limitations = self.result["limitations"]
        self.assertEqual(
            limitations["degree3_Galois_conjugate_matrices_over_Qsqrt5"], "OPEN"
        )
        self.assertEqual(
            limitations["full_spectral_decomposition_and_eigenspaces"], "OPEN"
        )


if __name__ == "__main__":
    unittest.main()
