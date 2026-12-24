import json
import math
import unittest
from pathlib import Path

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
        self.assertEqual(sum(v is not None for v in exact), 26)
        self.assertEqual(sum(v is None for v in exact), 5)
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

    def test_committed_json_artifact_has_all_face_rows(self):
        path = Path("data/q6_ahk_d5_face_base_integrals.json")
        payload = json.loads(path.read_text(encoding="utf-8"))
        self.assertEqual(len(payload["faces"]), 31)
        self.assertEqual(payload["summary"]["proper_nonempty_face_integrals"], 30)
        self.assertEqual(payload["summary"]["exact_formula_count"], 26)
        self.assertEqual(payload["summary"]["numeric_qmc_count"], 5)
        self.assertFalse(payload["summary"]["interval_certified"])
        self.assertFalse(payload["summary"]["riesz_coefficients_computed"])

    def test_qmc_face_table_is_complete_and_epistemically_labelled(self):
        rows, summary = compute_face_bases(m=8, scrambles=2, seed=1729)
        self.assertEqual(len(rows), 31)
        self.assertEqual(summary["proper_nonempty_face_integrals"], 30)
        self.assertEqual(summary["exact_formula_count"], 26)
        self.assertEqual(summary["numeric_qmc_count"], 5)
        self.assertFalse(summary["interval_certified"])
        self.assertFalse(summary["riesz_coefficients_computed"])
        for row in rows:
            self.assertGreater(float(row["integral"]), 0.0)
            if row["status"] == "NUMERIC_QMC":
                self.assertGreaterEqual(float(row["standard_error"]), 0.0)


    def test_committed_rows_match_closed_form_generator(self):
        path = Path("data/q6_ahk_d5_face_base_integrals.json")
        payload = json.loads(path.read_text(encoding="utf-8"))
        by_subset = {row["subset_1_based"]: row for row in payload["faces"]}
        for subset in face_subsets():
            key = ",".join(str(i + 1) for i in subset)
            row = by_subset[key]
            exact = exact_face_integral(subset)
            if exact is not None:
                self.assertEqual(row["status"], "EXACT_FORMULA")
                self.assertAlmostEqual(row["integral"], exact, places=12)
            else:
                self.assertEqual(row["status"], "NUMERIC_QMC")
                self.assertEqual(len(subset), 4)


if __name__ == "__main__":
    unittest.main()
