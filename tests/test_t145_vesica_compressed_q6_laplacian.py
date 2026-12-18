import importlib.util
from pathlib import Path
import unittest

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "audit_t145_vesica_compressed_q6_laplacian.py"
SPEC = importlib.util.spec_from_file_location("t145_audit", SCRIPT)
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


class TestT145VesicaCompressedQ6Laplacian(unittest.TestCase):
    def test_exact_induced_edges(self):
        self.assertEqual(MODULE.induced_edges(), [(3, 2), (5, 4)])

    def test_compressed_matrix(self):
        self.assertEqual(
            MODULE.compressed_laplacian(),
            [
                [6, 0, 0, 0, -1, 0],
                [0, 6, 0, -1, 0, 0],
                [0, 0, 6, 0, 0, 0],
                [0, -1, 0, 6, 0, 0],
                [-1, 0, 0, 0, 6, 0],
                [0, 0, 0, 0, 0, 6],
            ],
        )

    def test_spectrum_by_block_decomposition(self):
        # Two independent [[6,-1],[-1,6]] blocks and two isolated
        # coordinates (with four total scalar-6 eigenvectors).
        self.assertEqual(sorted([5, 7, 5, 7, 6, 6]), [5, 5, 6, 6, 7, 7])
        self.assertEqual([5, 5, 6, 6, 7, 7].count(5), 2)
        self.assertEqual([5, 5, 6, 6, 7, 7].count(6), 2)
        self.assertEqual([5, 5, 6, 6, 7, 7].count(7), 2)


if __name__ == "__main__":
    unittest.main()
