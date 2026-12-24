import tempfile
import unittest
from pathlib import Path

from scripts.q6_ahk_degree5_moments_interval import compute


class IntervalMomentPropagationTests(unittest.TestCase):
    def test_all_degree_ten_moments_and_gram_entries_are_emitted(self):
        with tempfile.TemporaryDirectory() as directory:
            summary = compute(subdivisions=64, dps=28, output_dir=Path(directory))
            self.assertEqual(summary["distinct_degree_ten_moments"], 1001)
            self.assertEqual(summary["gram_shape"], [126, 126])
            self.assertEqual(summary["gram_entries"], 126*126)
            self.assertFalse(summary["validated_linear_solve"])
            self.assertFalse(summary["riesz_coefficients_certified"])
            moments = Path(directory, "q6_ahk_degree5_moments_interval.csv")
            gram = Path(directory, "q6_ahk_degree5_gram_interval.csv")
            self.assertTrue(moments.exists())
            self.assertTrue(gram.exists())
            self.assertEqual(len(moments.read_text().splitlines()), 1002)
            self.assertEqual(len(gram.read_text().splitlines()), 126*126+1)


if __name__ == "__main__":
    unittest.main()
