import importlib.util
from pathlib import Path
import unittest

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "audit_pappus_noncommutative_symbolic.py"
SPEC = importlib.util.spec_from_file_location("pappus_symbolic", SCRIPT)
AUDIT = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(AUDIT)


class PappusNoncommutativeSymbolicTests(unittest.TestCase):
    def test_exact_symbolic_defect(self):
        result = AUDIT.audit()
        self.assertEqual(result["all_intermediate_incidences"], "EXACT_ZERO")
        self.assertEqual(result["final_residual"], "ab - ba")
        self.assertTrue(result["residual_is_not_the_zero_polynomial"])
        self.assertEqual(result["status"], "EXACT_SYMBOLIC_CERTIFICATE")

    def test_order_is_not_commuted(self):
        self.assertNotEqual(AUDIT.ab, AUDIT.ba)
        self.assertEqual(AUDIT.ab.terms, ((("a", "b"), 1),))
        self.assertEqual(AUDIT.ba.terms, ((("b", "a"), 1),))


if __name__ == "__main__":
    unittest.main()
