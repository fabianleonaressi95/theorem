import importlib.util
from pathlib import Path
import unittest


SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "audit_jitterbug_q3_wd3.py"
SPEC = importlib.util.spec_from_file_location("audit_jitterbug_q3_wd3", SCRIPT)
AUDIT = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(AUDIT)


class TestJitterbugQ3WeylBridge(unittest.TestCase):
    def test_exact_wd3_order_and_faithful_action(self):
        result = AUDIT.audit()
        self.assertEqual(result["group_elements"], 24)
        self.assertEqual(result["distinct_vertex_permutations"], 24)

    def test_jitterbug_panel_graph_is_cube_graph(self):
        self.assertEqual(result := len(AUDIT.Q3_VERTICES), 8)
        self.assertEqual(len(AUDIT.Q3_EDGES), 12)
        self.assertTrue(all(
            sum(a != b for a, b in zip(v, w)) == 1
            for v, w in AUDIT.Q3_EDGES
        ))

    def test_wd3_preserves_q3_and_q6_embedding(self):
        result = AUDIT.audit()
        self.assertTrue(result["vertex_action_transitive"])
        self.assertTrue(result["preserves_q3_edges"])
        self.assertTrue(result["preserves_embedded_q3_in_q6"])


if __name__ == "__main__":
    unittest.main()
