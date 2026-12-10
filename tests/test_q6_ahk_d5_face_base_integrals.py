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
        # The bivariate orthant formula is exact: P(X>0)=1/4+asin(rho)/(2pi).
        import numpy as np
        c = np.array([[5.0 / 6.0, 2.0 / 3.0], [2.0 / 3.0, 4.0 / 3.0]])
        cov = np.linalg.inv(c)
        rho = cov[0, 1] / math.sqrt(cov[0, 0] * cov[1, 1])
        expected = 2.0 * math.pi / math.sqrt(float(np.linalg.det(c))) * (
            0.25 + math.asin(float(rho)) / (2.0 * math.pi)
        )
        self.assertAlmostEqual(exact_face_integral((0, 1)), expected, places=13)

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
