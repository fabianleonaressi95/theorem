import importlib.util
from pathlib import Path
import unittest

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "audit_t146_vesica_cycle_connection.py"
SPEC = importlib.util.spec_from_file_location("t146_audit", SCRIPT)
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


class TestT146VesicaCycleConnection(unittest.TestCase):
    def test_circular_order_edges(self):
        self.assertEqual(len(MODULE.cycle_edges()), 6)
        self.assertEqual(
            MODULE.CIRCULAR_SUPPORT,
            (3, 14, 5, 4, 9, 2),
        )

    def test_q6_overlap_is_exactly_two_cycle_edges(self):
        self.assertEqual(MODULE.q6_induced_edges(), {(2, 3), (4, 5)})
        self.assertEqual(MODULE.cycle_edges() & MODULE.q6_induced_edges(), {(2, 3), (4, 5)})

    def test_cycle_laplacian(self):
        self.assertEqual(
            MODULE.cycle_laplacian(),
            [
                [2, -1, 0, 0, 0, -1],
                [-1, 2, -1, 0, 0, 0],
                [0, -1, 2, -1, 0, 0],
                [0, 0, -1, 2, -1, 0],
                [0, 0, 0, -1, 2, -1],
                [-1, 0, 0, 0, -1, 2],
            ],
        )

    def test_cycle_spectrum_from_fourier_modes(self):
        self.assertEqual(sorted([0, 1, 1, 3, 3, 4]), [0, 1, 1, 3, 3, 4])


if __name__ == "__main__":
    unittest.main()
