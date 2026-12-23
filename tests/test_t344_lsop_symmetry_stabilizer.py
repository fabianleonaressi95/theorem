import subprocess
import sys
import unittest


class T344LsopSymmetryTests(unittest.TestCase):
    def test_exact_stabilizer_audit(self):
        result = subprocess.run(
            [sys.executable, "scripts/audits/t344_lsop_symmetry_stabilizer.py"],
            check=False, capture_output=True, text=True,
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        expected = [
            "graph_automorphism_order=24",
            "simplicial_automorphism_order=24",
            "marked_vertex_stabilizer_order=2",
            "lsop_rowspace_stabilizer_order=1",
            "lsop_stabilizer_is_trivial=True",
            "nontrivial_symmetry_descends_to_current_artinian_quotient=False",
            "intrinsic_geometric_canonicity=OPEN",
            "PASS",
        ]
        for item in expected:
            self.assertIn(item, result.stdout)


if __name__ == "__main__":
    unittest.main()
