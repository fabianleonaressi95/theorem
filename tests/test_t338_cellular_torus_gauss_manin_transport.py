import importlib.util
from pathlib import Path
import unittest

SCRIPT = (Path(__file__).resolve().parents[1] / "scripts" / "audits" /
          "t338_cellular_torus_gauss_manin_transport.py")
SPEC = importlib.util.spec_from_file_location("t338_cellular_transport", SCRIPT)
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


class T338CellularTorusTransportTests(unittest.TestCase):
    def test_hesse_generators_are_integral_cellular_chain_automorphisms(self):
        data = MODULE.audit()
        self.assertEqual(data["cellular_chain_ranks_C0_C1_C2"], [1, 2, 1])
        self.assertEqual(data["cellular_differentials"], "d1=0, d2=0")
        self.assertTrue(data["all_maps_integral_chain_automorphisms"])
        self.assertTrue(data["all_maps_preserve_oriented_fundamental_class"])

    def test_symplectic_and_unipotent_properties(self):
        data = MODULE.audit()
        self.assertTrue(data["all_maps_preserve_intersection_form"])
        self.assertEqual(
            data["all_generators_nontrivial_unipotent"],
            {"M1": True, "M2": True, "M3": True, "M4": True},
        )

    def test_ordered_relation_is_exact_identity(self):
        data = MODULE.audit()
        self.assertEqual(data["ordered_product_M1_M3_M2_M4"], [[1, 0], [0, 1]])

    def test_scope_does_not_claim_t326_naturality(self):
        data = MODULE.audit()
        self.assertEqual(data["bridge_to_T326_artinian_quotient"], "OPEN")
        self.assertIn("does not construct chain maps", data["scope"])


if __name__ == "__main__":
    unittest.main()
