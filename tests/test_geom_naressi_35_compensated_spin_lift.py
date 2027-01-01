import json
import subprocess
import sys
import unittest
from pathlib import Path


class TestGeomNaressi35CompensatedSpinLift(unittest.TestCase):
    def test_exact_audit(self):
        script = Path(__file__).resolve().parents[1] / "scripts" / "audit_geom_naressi_35_compensated_spin_lift.py"
        completed = subprocess.run(
            [sys.executable, str(script)],
            check=True,
            capture_output=True,
            text=True,
        )
        result = json.loads(completed.stdout)
        self.assertEqual(result["status"], "EXACT_CERTIFICATE")
        for key in (
            "M_symmetric_involution",
            "E_orthogonal",
            "E_in_SO6",
            "spin_lift_unitary",
            "all_six_generator_conjugation_identities",
            "fermion_parity_preserved",
            "Xi_bino_invariant_under_E",
            "K_Xi_self_adjoint",
            "K_Xi_commutes_with_exterior_action",
            "K_Xi_even",
            "representations_kept_distinct",
        ):
            self.assertTrue(result[key], key)
        self.assertEqual(result["spin_lift_square"], "i*P_f")
        self.assertEqual(result["mobius_spin_element_square"], "-I8")
        self.assertFalse(result["compensated_lift_equals_mobius_element"])


if __name__ == "__main__":
    unittest.main()
