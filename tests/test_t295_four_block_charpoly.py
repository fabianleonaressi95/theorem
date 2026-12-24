import unittest

from audits.t295_four_block_charpoly import audit


class T295FourBlockCharacteristicPolynomialTests(unittest.TestCase):
    def test_exact_four_block_dimensions_and_traces(self):
        result = audit()
        self.assertEqual(result["global_checks"], {
            "dimension_sum": 64,
            "trace_LQ6_sum": 384,
            "trace_LFano_sum": 42,
            "expected_dimension_sum": 64,
            "expected_trace_LQ6": 384,
            "expected_trace_LFano": 42,
        })
        blocks = result["blocks"]
        self.assertEqual(
            [blocks[k]["dimension"] for k in (
                "S_plus_g_plus", "S_plus_g_minus",
                "S_minus_g_plus", "S_minus_g_minus",
            )],
            [24, 12, 12, 16],
        )

    def test_mixed_blocks_have_distinct_characteristic_polynomials(self):
        blocks = audit()["blocks"]
        self.assertNotEqual(
            blocks["S_plus_g_minus"]["characteristic_polynomial_factored"],
            blocks["S_minus_g_plus"]["characteristic_polynomial_factored"],
        )
        self.assertTrue(all(
            item["characteristic_polynomial_factored"].startswith(("lambda", "(", "-("))
            for item in blocks.values()
        ))


if __name__ == "__main__":
    unittest.main()
