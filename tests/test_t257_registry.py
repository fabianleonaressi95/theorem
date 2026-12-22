import json
import unittest
from pathlib import Path

from scripts.audit_t257_registry import audit_registry, ROOT


class T257RegistryTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = audit_registry()
        cls.registry = json.loads((ROOT / "research" / "T257_REGISTRY.json").read_text())

    def test_registry_audit_passes(self):
        self.assertEqual(self.data["verification"]["result"], "PASS")
        self.assertEqual(self.data["problems"], [])

    def test_bg_mandatory_assets_present(self):
        keys = {a["key"] for a in self.registry["modules"]["BG"]["mandatory_assets"]}
        for required in (
            "T097-barycentric-kinematic-frank-burgers-law",
            "T098-two-circle-positive-gradient-negative-barycentre-duality",
            "T070-dirichlet-barycentric-phase-moments",
            "T162-q6-barycentric-gradient-lorentzian-lift",
            "T146-dodecahedral-dual-q6-barycentre-spectral-audit",
        ):
            self.assertIn(required, keys)

    def test_t_number_collisions_are_explicit(self):
        keys = [a["key"] for a in self.registry["modules"]["BG"]["mandatory_assets"]]
        self.assertIn("T070-dirichlet-barycentric-phase-moments", keys)
        self.assertIn("T070-oriented-circumcentric-dual-spherical-icosphere", keys)
        self.assertIn("T162-q6-barycentric-gradient-lorentzian-lift", keys)
        self.assertIn("T162-refined-covariant-whitney-commuting-defect", keys)

    def test_pending_modules_are_explicit(self):
        self.assertEqual(self.registry["modules"]["M4"]["status"], "PENDING_RECOVERY")
        self.assertEqual(self.registry["modules"]["QH"]["status"], "PENDING_RECOVERY")
        for key in (
            "T144-vesica-q6-dirichlet-commutator",
            "T145-vesica-compressed-q6-laplacian",
            "T146-vesica-cycle-connection-laplacian",
        ):
            self.assertIn(key, self.data["external_branch_assets"])

    def test_external_certified_inputs_preserved(self):
        ext = self.registry["external_certified_inputs"]
        self.assertTrue(ext["PR_1591"]["do_not_modify"])
        self.assertTrue(ext["PR_1592"]["consume_only"])
        self.assertTrue(ext["PR_1552"]["do_not_modify"])


if __name__ == "__main__":
    unittest.main()
