import importlib.util
from pathlib import Path
import unittest

MODULE_PATH = Path(__file__).resolve().parents[1] / "scripts" / "audit_wyler_d5_q6_embedding.py"
SPEC = importlib.util.spec_from_file_location("wyler_d5_q6_audit", MODULE_PATH)
AUDIT = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(AUDIT)


class TestWylerD5Q6Embedding(unittest.TestCase):
    def test_simple_reflections_are_involutions(self):
        for generator in AUDIT.GENERATORS:
            self.assertEqual(AUDIT.matpow(generator, 2), AUDIT.IDENTITY)

    def test_d5_coxeter_relations(self):
        # D5 diagram: 1--2--3 with 3--4 and 3--5.
        edges = {(0, 1), (1, 2), (2, 3), (2, 4)}
        for i in range(5):
            for j in range(i + 1, 5):
                order = 3 if (i, j) in edges else 2
                product_matrix = AUDIT.matmul(AUDIT.GENERATORS[i], AUDIT.GENERATORS[j])
                self.assertEqual(AUDIT.matpow(product_matrix, order), AUDIT.IDENTITY)
                if order == 3:
                    self.assertNotEqual(AUDIT.matpow(product_matrix, 1), AUDIT.IDENTITY)
                    self.assertNotEqual(AUDIT.matpow(product_matrix, 2), AUDIT.IDENTITY)

    def test_generated_group_has_exact_d5_order(self):
        self.assertEqual(len(AUDIT.generated_group()), 1920)

    def test_q6_graph_is_preserved(self):
        result = AUDIT.audit()
        self.assertEqual(result["q6_vertices"], 64)
        self.assertEqual(result["q6_edges"], 192)
        self.assertTrue(result["generator_maps_q6_vertices"])
        self.assertTrue(result["generator_preserves_q6_edges"])


if __name__ == "__main__":
    unittest.main()
