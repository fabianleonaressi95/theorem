import importlib.util
from pathlib import Path
import unittest

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "audit_t147_antitwin_u1_connection.py"
SPEC = importlib.util.spec_from_file_location("t147_audit", SCRIPT)
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


class TestT147AntiTwinU1Connection(unittest.TestCase):
    def test_pair_and_free_phase_counts(self):
        self.assertEqual(len(MODULE.representatives()), 32)
        _, angles = MODULE.build_phase_field()
        self.assertEqual(len(angles), 29)

    def test_all_q6_squares_are_flat(self):
        u, _ = MODULE.build_phase_field()
        faces = list(MODULE.square_faces())
        self.assertEqual(len(faces), 240)
        self.assertTrue(all(abs(MODULE.square_holonomy(u, g, i, j) - 1) < 1e-10
                            for g, i, j in faces))

    def test_antitwin_transport_invariance(self):
        u, _ = MODULE.build_phase_field()
        for g, h in MODULE.q6_edges_directed():
            self.assertLess(
                abs(MODULE.edge_transport(u, g ^ 7, h ^ 7)
                    - MODULE.edge_transport(u, g, h)),
                1e-10,
            )

    def test_vesica_cycle_has_trivial_holonomy(self):
        u, _ = MODULE.build_phase_field()
        edges, holonomy = MODULE.cycle_holonomy(u)
        expected = complex(0.5, math.sqrt(3) / 2)
        for value in edges:
            self.assertLess(abs(value - expected), 1e-10)
        self.assertLess(abs(holonomy - 1), 1e-10)


if __name__ == "__main__":
    import math
    unittest.main()
