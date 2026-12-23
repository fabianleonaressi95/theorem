import importlib.util
from pathlib import Path
import unittest

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "audits" / "t339_rational_symplectic_extension.py"
SPEC = importlib.util.spec_from_file_location("t339_extension", SCRIPT)
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


class T339RationalSymplecticExtensionTests(unittest.TestCase):
    def test_extensions_preserve_ambient_symplectic_form(self):
        data = MODULE.audit()
        self.assertTrue(all(data["symplectic_extension_checks"].values()))
        self.assertEqual(data["ambient_rational_dimension"], 18)
        self.assertEqual(data["symplectic_complement_dimension"], 16)

    def test_restriction_is_exactly_the_four_hesse_matrices(self):
        data = MODULE.audit()
        self.assertEqual(data["restrictions_to_marked_carrier"],
                         {k: [list(row) for row in v] for k, v in MODULE.HESSE.items()})

    def test_complement_is_fixed_and_ordered_relation_survives(self):
        data = MODULE.audit()
        self.assertTrue(all(data["complement_fixed_pointwise"].values()))
        self.assertTrue(data["ordered_product_M1_M3_M2_M4_is_identity"])

    def test_does_not_overclaim_original_integrality_or_naturality(self):
        data = MODULE.audit()
        self.assertEqual(data["integrality_in_original_T326_ambient_lattice"], "OPEN")
        self.assertEqual(data["natural_action_from_face_ring_or_triangulation"], "OPEN")


if __name__ == "__main__":
    unittest.main()
