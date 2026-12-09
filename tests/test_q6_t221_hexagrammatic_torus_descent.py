import unittest

from audits.q6_t221_hexagrammatic_torus_descent import run_audit


class T221HexagrammaticTorusDescentTests(unittest.TestCase):
    def test_exact_quotient_and_walsh_counts(self):
        audit = run_audit()
        self.assertEqual(audit["kernel_dimensions"], [63, 186, 225, 140, 45, 6, 0])
        self.assertEqual(audit["walsh_sectors"]["mixed_singleton_pairs"], 9)
        self.assertEqual(audit["walsh_sectors"]["mixed_remainder"], 40)

    def test_walsh_and_period_potential_certificates(self):
        audit = run_audit()
        self.assertTrue(audit["walsh_orthogonality"])
        self.assertTrue(audit["coordinate_potential_pullback"])


if __name__ == "__main__":
    unittest.main()
