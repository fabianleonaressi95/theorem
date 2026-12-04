import importlib.util
from pathlib import Path
import unittest

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "audit_wd3_vs_rotation_panel_actions.py"
SPEC = importlib.util.spec_from_file_location("audit_wd3_rot", SCRIPT)
AUDIT = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(AUDIT)


class TestWd3VsRotationActions(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.result = AUDIT.audit()

    def test_both_groups_order_24_closed(self):
        self.assertEqual(self.result["wd3_size"], 24)
        self.assertEqual(self.result["rot_size"], 24)
        self.assertTrue(self.result["wd3_closed"])
        self.assertTrue(self.result["rot_closed"])

    def test_both_are_s4_derived_series(self):
        self.assertEqual(self.result["wd3_derived_sizes"], [12, 4])
        self.assertEqual(self.result["rot_derived_sizes"], [12, 4])

    def test_wd3_has_two_tetrahedral_orbits(self):
        self.assertEqual(self.result["wd3_orbit_sizes"], [4, 4])
        self.assertTrue(self.result["wd3_two_tetrahedral_orbits"])

    def test_rotation_transitive_on_8(self):
        self.assertEqual(self.result["rot_orbit_sizes"], [8])
        self.assertTrue(self.result["rot_transitive_single_orbit"])

    def test_s4_action_on_each_tetrahedron(self):
        self.assertTrue(self.result["s4_action_on_even_tetrahedron"])
        self.assertTrue(self.result["kernel_on_even_tetrahedron"])

    def test_actions_provably_inequivalent(self):
        self.assertFalse(self.result["cycle_type_multisets_equal"])
        self.assertTrue(self.result["inequivalent_actions"])
        self.assertEqual(self.result["shared_permutations"], 12)


if __name__ == "__main__":
    unittest.main()
