import importlib.util
from pathlib import Path
import unittest

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "audit_geom_naressi_01g_01h_harmonic_trigrams.py"
SPEC = importlib.util.spec_from_file_location("harmonic_trigrams_audit", SCRIPT)
AUDIT = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(AUDIT)


class HarmonicTrigramAuditTests(unittest.TestCase):
    def test_exact_finite_audit(self):
        result = AUDIT.run()
        self.assertEqual(result["status"], "PASS")
        self.assertEqual(result["V4_order"], 4)
        self.assertEqual(result["regular_orbits"], 2)
        self.assertEqual(result["A4_order_on_each_orbit"], 12)
        self.assertEqual(result["S4_order_on_each_orbit"], 24)

    def test_rotation_orientation(self):
        self.assertEqual(AUDIT.rotate((1, 1, 0)), (0, 1, 1))
        self.assertEqual(AUDIT.rotate((0, 1, 1)), (1, 0, 1))
        self.assertEqual(AUDIT.rotate((1, 0, 1)), (1, 1, 0))


if __name__ == "__main__":
    unittest.main()
