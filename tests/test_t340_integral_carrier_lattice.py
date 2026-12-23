import unittest
from scripts.audits.t340_integral_carrier_lattice import (
    BETA, build_adiprasito_pairing, quotient_coordinate_matrix,
    integer_image_lattice,
)

class T340IntegralCarrierLatticeTests(unittest.TestCase):
    def test_marked_pairing_is_exact(self):
        _, _, B = build_adiprasito_pairing()
        self.assertEqual(B * BETA, __import__("sympy").Matrix([1] + [0] * 8))

    def test_integral_quotient_lattice_has_full_rank(self):
        _, Qmap = quotient_coordinate_matrix()
        den, H = integer_image_lattice(Qmap)
        self.assertGreater(den, 0)
        self.assertEqual(H.shape, (15, 15))
        self.assertNotEqual(H.det(), 0)

if __name__ == "__main__":
    unittest.main()
