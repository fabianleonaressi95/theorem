import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from ramanujan_prime_audit import mobius, prime_pi_sieve


class TestArithmetic(unittest.TestCase):
    def test_mobius_values(self):
        self.assertEqual(
            [mobius(k) for k in range(1, 16)],
            [1, -1, -1, 0, -1, 1, -1, 0, 0, 1, -1, 0, -1, 1, 1],
        )

    def test_prime_counts(self):
        expected = {
            8: 4, 10: 4, 24: 9, 26: 9, 38: 12, 40: 12,
            50: 15, 300: 62, 1000: 168, 1729: 269, 4096: 564,
        }
        for n, value in expected.items():
            with self.subTest(n=n):
                self.assertEqual(prime_pi_sieve(n), value)


if __name__ == "__main__":
    unittest.main()
