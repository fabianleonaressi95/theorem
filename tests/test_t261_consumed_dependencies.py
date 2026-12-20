import json
import unittest

from scripts.audit_t261_consumed_dependencies import OUT, main


class T261ConsumedDependenciesTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        main()
        cls.report = json.loads(OUT.read_text())

    def test_all_dependency_audits_exit_zero(self):
        self.assertEqual(self.report["verification"]["result"], "PASS")
        self.assertTrue(self.report["all_exit_zero"])
        self.assertTrue(all(r["exit_code"] == 0 for r in self.report["results"]))

    def test_required_markers_are_present(self):
        by_name = {r["name"]: r for r in self.report["results"]}
        self.assertIn("EXACT_EMBEDDING_INTERTWINER=PASS", by_name["vesica_eisenstein_c6_kappa7"]["markers_found"])
        self.assertIn("All period-7 Davenport-Heilbronn numerical audits passed", by_name["davenport_heilbronn_mod7_characters"]["markers_found"])
        self.assertIn("NO-GO proven", by_name["zeckendorf_automaton"]["markers_found"])
        self.assertIn("not a cubical graph isomorphism", by_name["q6_projective_f7_singer_cycle"]["markers_found"])

    def test_open_items_remain_explicit(self):
        text = json.dumps(self.report)
        self.assertIn("OPEN", text)
        self.assertIn("does not modify their certificates", self.report["scope"])


if __name__ == "__main__":
    unittest.main()
