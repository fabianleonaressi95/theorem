import importlib.util
from pathlib import Path
import unittest

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "audit_q6_vierbein_bridge.py"
SPEC = importlib.util.spec_from_file_location("audit_q6_vierbein_bridge", SCRIPT)
AUDIT = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(AUDIT)


class VierbeinBridgeFiniteAlgebraTests(unittest.TestCase):
    def test_c3_augmentation_polynomial(self):
        r = AUDIT.c3_augmentation_rotation()
        r2 = AUDIT.matmul(r, r)
        lhs = AUDIT.matadd(AUDIT.matadd(r2, r), AUDIT.identity(2))
        self.assertTrue(AUDIT.close_matrix(lhs, [[0.0, 0.0], [0.0, 0.0]]))

    def test_c3_complex_structure(self):
        r = AUDIT.c3_augmentation_rotation()
        i2 = AUDIT.identity(2)
        j = [[(2.0 * r[a][b] + i2[a][b]) / (3.0 ** 0.5)
              for b in range(2)] for a in range(2)]
        self.assertTrue(AUDIT.close_matrix(AUDIT.matmul(j, j),
                                           [[-1.0, 0.0], [0.0, -1.0]]))

    def test_majorana_complex_structure_is_orthogonal(self):
        j = AUDIT.majorana_complex_structure()
        jt = [list(row) for row in zip(*j)]
        self.assertTrue(AUDIT.close_matrix(AUDIT.matmul(j, j),
                                           [[-x for x in row]
                                            for row in AUDIT.identity(6)]))
        self.assertTrue(AUDIT.close_matrix(AUDIT.matmul(jt, j),
                                           AUDIT.identity(6)))


    def test_observer_map_intertwines_hodge_and_majorana_J(self):
        field = [1.0, -2.0, 0.5, 3.0, 0.25, -1.5]
        lhs = AUDIT.phi_observer(AUDIT.hodge_em(field))
        rhs = AUDIT.majorana_j(AUDIT.phi_observer(field))
        self.assertTrue(all(abs(x-y) < 1e-12 for x, y in zip(lhs, rhs)))

    def test_boost_preserves_split_not_observer_euclidean_metric(self):
        field = [0.0, 1.0, 0.0, 0.0, 0.0, 0.0]
        boosted = AUDIT.boost_x_em(field, 0.6)
        self.assertAlmostEqual(AUDIT.split_bivector_norm(boosted),
                               AUDIT.split_bivector_norm(field), places=12)
        self.assertGreater(AUDIT.euclidean_norm(boosted),
                           AUDIT.euclidean_norm(field))


if __name__ == "__main__":
    unittest.main()
