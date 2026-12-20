import importlib.util
from pathlib import Path
import unittest

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "audits" / "t276q_a4_ext_quiver.py"
SPEC = importlib.util.spec_from_file_location("t276q_a4_ext_quiver", SCRIPT)
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


class T276QExtQuiverTests(unittest.TestCase):
    def test_group_order_and_closure(self):
        self.assertEqual(len(MODULE.ELEMENTS), 12)
        for g in MODULE.ELEMENTS:
            for h in MODULE.ELEMENTS:
                self.assertIn(MODULE.multiply(g, h), MODULE.INDEX)

    def test_simple_module_relations(self):
        for g in MODULE.ELEMENTS:
            r = MODULE.representation(g, 2)
            self.assertEqual(MODULE.matmul(r, MODULE.representation(g, 2)),
                             MODULE.representation(MODULE.multiply(g, g), 2))
        self.assertEqual(MODULE.power_c3(3), MODULE.I2)

    def test_ext_dimensions_and_rank_certificate(self):
        expected = {
            (1, 1): (0, 0, 0, 12),
            (1, 2): (2, 4, 2, 20),
            (2, 1): (2, 4, 2, 20),
            (2, 2): (2, 4, 2, 44),
        }
        for (i, j), value in expected.items():
            self.assertEqual(MODULE.h1_data(i, j), value)

    def test_report(self):
        MODULE.main()


if __name__ == "__main__":
    unittest.main()
