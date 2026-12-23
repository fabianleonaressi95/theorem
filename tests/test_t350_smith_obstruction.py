import subprocess
import sys
import unittest


class T350SmithObstructionTests(unittest.TestCase):
    def test_extracts_exact_integer_obstruction(self):
        result = subprocess.run(
            [sys.executable, "scripts/audits/t350_smith_obstruction.py"],
            check=False, capture_output=True, text=True, timeout=3600,
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("system_shape=(270, 54)", result.stdout)
        self.assertIn("integer_unknown_count=54", result.stdout)
        self.assertIn("integral_D12_equivariant_section_exists=False", result.stdout)
        self.assertIn("witness_row=", result.stdout)
        self.assertIn("classification=EXACT_CERTIFICATE", result.stdout)
        self.assertIn("PASS", result.stdout)


if __name__ == "__main__":
    unittest.main()
