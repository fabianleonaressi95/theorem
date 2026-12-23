import subprocess
import sys
import unittest


class T346EquivariantArtinPairingTests(unittest.TestCase):
    def test_exact_rebuild_and_equivariance(self):
        result = subprocess.run(
            [sys.executable, "scripts/audits/t346_equivariant_artin_pairing.py"],
            check=False, capture_output=True, text=True,
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        expected = [
            "T345_lsop_certificate=CERTIFIED",
            "automorphism_group_order=24",
            "degree_one_quotient_dimension=9",
            "degree_two_quotient_dimension=15",
            "degree_three_quotient_dimension=1",
            "pairing_shape=(9, 15)",
            "pairing_rank_over_Q=9",
            "all_24_pairing_equivariance_checks=True",
            "old_T341_T343_invariants_reused=False",
            "PASS",
        ]
        for item in expected:
            self.assertIn(item, result.stdout)


if __name__ == "__main__":
    unittest.main()
