import unittest
from fractions import Fraction as F

from scripts.audits.t384_geometric_solder_coframe import (
    audit, cayley, dot, face_torsion, mv
)


class T384GeometricSolderTests(unittest.TestCase):
    def setUp(self):
        self.edge = [F(3, 5), F(4, 7), F(0)]
        self.north = [F(2), F(-1), F(-3)]
        self.south = [F(2), F(-1), F(3)]

    def test_epsilon_one_exact_torsion(self):
        c = cayley(F(1))
        north, south = face_torsion(c, self.north, self.south, self.edge)
        expected = [x-y for x, y in zip(mv([[c[j][i] for j in range(3)] for i in range(3)], self.edge), self.edge)]
        self.assertEqual(north, expected)
        self.assertEqual(south, [F(0)]*3)
        self.assertEqual(dot(north, north), F(4, 197)*dot(self.edge, self.edge))

    def test_flat_connection_has_zero_torsion(self):
        north, south = face_torsion(cayley(F(0)), self.north, self.south, self.edge)
        self.assertEqual(north, [F(0)]*3)
        self.assertEqual(south, [F(0)]*3)

    def test_audit(self):
        self.assertEqual(audit(F(1))["squared_norm_factor"], "4/197")
        self.assertEqual(audit(F(0))["north_torsion"], ["0", "0", "0"])


if __name__ == "__main__":
    unittest.main()
