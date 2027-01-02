import importlib.util
from pathlib import Path
import unittest

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "audits" / "geom_naressi_06ag_pappus_holonomy_bridge.py"
SPEC = importlib.util.spec_from_file_location("pappus_holonomy_bridge", SCRIPT)
MOD = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MOD)

class PappusHolonomyBridgeTests(unittest.TestCase):
    def test_quaternionic_commutator_identity(self):
        r = MOD.audit()
        self.assertEqual(r["additive_pappus_defect"], {"a":0,"b":0,"c":0,"d":2})
        self.assertEqual(r["quaternionic_group_commutator"], {"a":-1,"b":0,"c":0,"d":0})
        self.assertTrue(r["identity_K_minus_1_equals_D_times_inverse_product"])

    def test_abelian_transport_cannot_detect_commutator(self):
        r = MOD.audit()
        self.assertEqual(r["abelian_U1_commutator"], [1.0,0.0])

if __name__ == "__main__":
    unittest.main()
