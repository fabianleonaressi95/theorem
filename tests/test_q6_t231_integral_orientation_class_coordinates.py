import unittest
from audits.q6_t231_integral_orientation_class_coordinates import audit

class TestT231IntegralOrientationCoordinates(unittest.TestCase):
    def test_inverse_subdivision_and_integral_cycle(self):
        r=audit()
        self.assertTrue(r["inverse_subdivision_exact"])
        self.assertEqual(r["relative_chain_dimensions"],(22,96,165))
        self.assertEqual(r["kernel_rank"],91)
        self.assertEqual(r["pivot_minor_determinant"],1)

    def test_coordinate_vector_and_wall_pairing(self):
        r=audit()
        self.assertEqual(len(r["kernel_coordinates"]),91)
        self.assertEqual(r["crossing_square_count"],90)
        self.assertEqual(r["upper_square_count"],75)
        self.assertGreater(r["source_cycle_nonzero_coefficients"],0)

if __name__=="__main__":
    unittest.main()
