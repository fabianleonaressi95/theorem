import subprocess
import sys
import unittest


class T343UnimodularOverlatticeTests(unittest.TestCase):
    def test_exact_overlattice_and_radical_quotient_pairing(self):
        result = subprocess.run(
            [sys.executable, "scripts/audits/t343_unimodular_overlattice.py"],
            check=False, capture_output=True, text=True,
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("original_image_index=1153437570130726371582000000000000", result.stdout)
        self.assertIn("overlattice_contains_original_B2=True", result.stdout)
        self.assertIn("overlattice_index_over_original_B2=", result.stdout)
        self.assertIn("new_pairing_image_index=1", result.stdout)
        self.assertIn("induced_pairing_on_radical_quotient_is_unimodular=True", result.stdout)
        self.assertIn("geometric_preferred_lattice=OPEN", result.stdout)
        self.assertIn("PASS", result.stdout)


if __name__ == "__main__":
    unittest.main()
