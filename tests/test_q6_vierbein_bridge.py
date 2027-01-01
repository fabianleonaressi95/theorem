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


if __name__ == "__main__":
    unittest.main()
