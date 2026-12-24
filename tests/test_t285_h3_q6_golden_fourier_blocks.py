import unittest

from audits.t285_h3_q6_golden_fourier_blocks import audit


class T285Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.result = audit()

    def test_twelve_cosets_and_rank_three_projectors(self):
        self.assertEqual(self.result["left_cosets"], 12)
        self.assertEqual(
            self.result["character_projector_ranks"],
            {"3": 3, "3_galois": 3},
        )

    def test_projectors_are_exact_and_orthogonal(self):
        self.assertTrue(self.result["character_projectors_idempotent"])
        self.assertTrue(self.result["galois_projectors_orthogonal"])

    def test_four_golden_field_blocks(self):
        blocks = self.result["blocks"]
        self.assertEqual(len(blocks), 4)
        self.assertEqual(
            {(b["irrep"], b["C2_sign"]) for b in blocks},
            {("3", "+"), ("3", "-"), ("3'", "+"), ("3'", "-")},
        )
        for block in blocks:
            self.assertEqual(len(block["matrix"]), 3)
            self.assertTrue(all(len(row) == 3 for row in block["matrix"]))

    def test_representation_laws_and_t283_traces(self):
        self.assertTrue(
            self.result["representation_laws_checked_for_all_120x120_pairs"]
        )
        self.assertTrue(self.result["trace_crosscheck_against_T283"])

    def test_spectral_and_physical_claims_remain_open(self):
        self.assertEqual(
            self.result["limitations"]["spectral_decomposition_and_eigenspaces"],
            "OPEN",
        )
        self.assertEqual(
            self.result["limitations"]["PSU_Anti_Twin_filter"], "OPEN"
        )


if __name__ == "__main__":
    unittest.main()
