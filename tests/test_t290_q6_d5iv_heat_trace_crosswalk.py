"""Regression tests for the T290 normalized partial heat-trace crosswalk."""
import unittest

from audits.t290_q6_d5iv_heat_trace_crosswalk import audit


class T290Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.result = audit()

    def test_all_four_q6_blocks_are_kept_separate(self):
        spectra = self.result["spectra"]
        for key in ("Q6_DH_C2_+", "Q6_DH_C2_-",
                    "Q6_T280_face_C2_+", "Q6_T280_face_C2_-"):
            self.assertIn(key, spectra)
            self.assertEqual(len(spectra[key]["normalized_eigenvalues"]), 5)

    def test_normalized_spectra_and_heat_traces(self):
        for record in self.result["spectra"].values():
            values = record["normalized_eigenvalues"]
            self.assertAlmostEqual(values[0], 0.0, places=10)
            self.assertAlmostEqual(values[-1], 1.0, places=10)
            curve = record["partial_heat_trace"]
            self.assertEqual(len(curve), 5)
            traces = [row["normalized_trace"] for row in curve]
            self.assertTrue(all(0.0 < x <= 1.0 for x in traces))
            self.assertTrue(all(a >= b for a, b in zip(traces, traces[1:])))

    def test_d5_meshes_are_compared(self):
        spectra = self.result["spectra"]
        for key in ("D5IV_T1_36x24", "D5IV_T1_48x32", "D5IV_T1_72x48"):
            self.assertIn(key, spectra)
        self.assertEqual(len(self.result["comparisons"]), 12)

    def test_noncommuting_q6_operators_not_collapsed(self):
        self.assertEqual(set(self.result["preserved_noncommutation"]
                             ["T279bis_DH_vs_T280_face_commutator_first_nonzero_by_C2"]),
                         {"+", "-"})
        self.assertEqual(self.result["status"],
                         "PASS_T290_NORMALIZED_PARTIAL_HEAT_TRACE_AUDIT")


if __name__ == "__main__":
    unittest.main()
