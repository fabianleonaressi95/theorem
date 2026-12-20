import unittest

from audits.t283_h3_q6_fourier_block_traces import audit


class T283Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.result = audit()

    def test_a5_has_five_exact_conjugacy_classes(self):
        classes = self.result["a5_conjugacy_classes"]
        self.assertEqual(
            {item["A5_type"]: item["size"] for item in classes},
            {"1": 1, "2": 15, "3": 20, "5a": 12, "5b": 12},
        )

    def test_h3_has_ten_product_classes(self):
        classes = self.result["classes"]
        self.assertEqual(len(classes), 10)
        signatures = {(item["A5_type"], item["C2_bit"]) for item in classes}
        self.assertEqual(
            signatures,
            {(kind, bit)
             for kind in ("1", "2", "3", "5a", "5b")
             for bit in (0, 1)},
        )
        self.assertEqual(
            sorted(item["size"] for item in classes),
            [1, 1, 12, 12, 12, 12, 15, 15, 20, 20],
        )

    def test_ten_irreducible_character_traces(self):
        blocks = self.result["irreducible_fourier_trace_blocks"]
        self.assertEqual(len(blocks), 10)
        self.assertEqual({item["degree"] for item in blocks}, {1, 3, 4, 5})

    def test_degree_three_galois_pair_and_sign_sectors(self):
        blocks = self.result["irreducible_fourier_trace_blocks"]
        three = [item for item in blocks if item["degree"] == 3]
        self.assertEqual(len(three), 4)
        self.assertEqual({item["C2_sign"] for item in three}, {"+", "-"})

    def test_exact_outputs(self):
        for block in self.result["irreducible_fourier_trace_blocks"]:
            self.assertIn("rational", block["trace_rho_A"])
            self.assertIn("sqrt5", block["trace_rho_A"])
            self.assertIn("rational", block["central_projection_scalar"])
            self.assertIn("sqrt5", block["central_projection_scalar"])


if __name__ == "__main__":
    unittest.main()
