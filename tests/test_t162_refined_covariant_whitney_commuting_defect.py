import json
import unittest
from pathlib import Path


REPORT = (Path(__file__).resolve().parents[1] / "results" / "json"
          / "t162_refined_covariant_whitney_commuting_defect.json")


class T162RefinedCovariantWhitneyDefect(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        with REPORT.open(encoding="utf-8") as handle:
            cls.report = json.load(handle)

    def test_refined_meshes_and_parent_map(self):
        expected=[[32,90,60],[122,360,240],[272,810,540],[482,1440,960]]
        self.assertEqual([r["counts"] for r in self.report["meshes"]],expected)
        self.assertIn("not re-fitted",self.report["normal_field"])

    def test_finite_difference_stability(self):
        for r in self.report["meshes"]:
            self.assertLess(r["relative_step_change"],2e-3)
            self.assertTrue(all(x["surface_RMS"]>1e-8 for x in r["finite_difference_results"]))

    def test_defect_scaling_is_reported_without_forced_conclusion(self):
        values=[r["finite_difference_results"][-1]["surface_RMS"] for r in self.report["meshes"]]
        self.assertTrue(all(v>0 for v in values))
        self.assertIn("diagnostic evidence only",self.report["interpretation"])


if __name__=="__main__":
    unittest.main()
