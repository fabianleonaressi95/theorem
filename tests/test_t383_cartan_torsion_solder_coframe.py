import unittest
from fractions import Fraction as F

from scripts.audits.t383_cartan_torsion_solder_coframe import (
    EX, EY, EZ, audit, cayley, face_torsions, mm, transpose, eye, mv
)


class T383CartanTorsionTests(unittest.TestCase):
    def test_metric_connection(self):
        c = cayley(F(1))
        self.assertEqual(mm(transpose(c), c), eye())

    def test_exact_face_torsion(self):
        north, south = face_torsions(F(1))
        self.assertEqual(north, mv(transpose(cayley(F(1))), EX))
        self.assertEqual(south, [-x for x in EX])
        self.assertNotEqual(north, [F(0)]*3)
        self.assertNotEqual(south, [F(0)]*3)

    def test_flat_connection_does_not_force_zero_for_this_cochain(self):
        north, south = face_torsions(F(0))
        self.assertEqual(north, EX)
        self.assertEqual(south, [-x for x in EX])

    def test_report(self):
        result = audit(F(1))
        self.assertTrue(result["singer_c7_equivariance"])
        self.assertTrue(result["north_nonzero"])
        self.assertTrue(result["south_nonzero"])


if __name__ == "__main__":
    unittest.main()
