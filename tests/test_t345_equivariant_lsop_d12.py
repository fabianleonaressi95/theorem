import subprocess
import sys
import unittest


class T345EquivariantLsopTests(unittest.TestCase):
    def test_exact_integral_equivariant_lsop(self):
        result = subprocess.run(
            [sys.executable, "scripts/audits/t345_equivariant_lsop_d12.py"],
            check=False, capture_output=True, text=True,
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        expected = [
            "graph_automorphism_order=24",
            "simplicial_automorphism_order=24",
            "automorphism_group_identification=D_12 (dihedral order 24)",
            "coefficient_matrix_rank=3",
            "coefficient_matrix_integral=True",
            "all_24_actions_preserve_rowspace=True",
            "all_induced_matrices_in_GL3Z=True",
            "facet_minor_values=[-2, 2]",
            "kind_kleinschmidt_l_sop=CERTIFIED",
            "old_T341_pairing_transfers_unchanged=False",
            "PASS",
        ]
        for item in expected:
            self.assertIn(item, result.stdout)


if __name__ == "__main__":
    unittest.main()
