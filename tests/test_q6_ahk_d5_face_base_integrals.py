import math
import unittest

from scripts.q6_ahk_d5_face_base_integrals import (
    compute_face_bases,
    exact_face_integral,
    face_subsets,
)


class Q6D5FaceBaseIntegralTests(unittest.TestCase):
    def test_boolean_face_lattice_and_exact_subfamilies(self):
        subsets = face_subsets()
        self.assertEqual(len(subsets), 31)
        self.assertEqual(sum(len(s) < 5 for s in subsets), 30)
        exact = [exact_face_integral(s) for s in subsets]
        self.assertEqual(sum(v is not None for v in exact), 16)
        self.assertEqual(sum(v is None for v in exact), 15)
        self.assertAlmostEqual(
            exact_face_integral((0,)),
            math.sqrt(math.pi / (2.0 * (5.0 / 6.0))),
            places=13,
        )
        self.assertAlmostEqual(
            exact_face_integral((0, 1)),
            math.pi * math.sqrt(3.0) / 3.0,
            places=12,
        )

    def test_qmc_face_table_is_complete_and_epistemically_labelled(self):
        rows, summary = compute_face_bases(m=8, scrambles=2, seed=1729)
        self.assertEqual(len(rows), 31)
        self.assertEqual(summary["proper_nonempty_face_integrals"], 30)
        self.assertEqual(summary["exact_formula_count"], 16)
        self.assertEqual(summary["numeric_qmc_count"], 15)
        self.assertFalse(summary["interval_certified"])
        self.assertFalse(summary["riesz_coefficients_computed"])
        for row in rows:
            self.assertGreater(float(row["integral"]), 0.0)
            if row["status"] == "NUMERIC_QMC":
                self.assertGreaterEqual(float(row["standard_error"]), 0.0)


if __name__ == "__main__":
    unittest.main()
