import csv
import unittest
from pathlib import Path
import mpmath as mp

from scripts.q6_ahk_degree5_riesz_numeric import compute, gap_basis


class Q6NumericRieszTests(unittest.TestCase):
    def test_basis_is_complete_degree_five_gap_monomials(self):
        basis = gap_basis()
        self.assertEqual(len(basis), 126)
        self.assertEqual(len(set(basis)), 126)
        self.assertTrue(all(sum(a) == 5 for a in basis))

    def test_committed_numeric_vector_has_126_ordered_coordinates(self):
        path = Path("data/q6_ahk_degree5_riesz_numeric.csv")
        with path.open(newline="", encoding="utf-8") as handle:
            reader = csv.DictReader(handle)
            self.assertEqual(
                reader.fieldnames,
                [
                    "index",
                    "exponents",
                    "block_sizes",
                    "orbit_size",
                    "chow_coordinate",
                    "riesz_coefficient_numeric",
                ],
            )
            rows = list(reader)
        self.assertEqual(len(rows), 126)
        self.assertEqual([int(row["index"]) for row in rows], list(range(1, 127)))

        # CSV stores the compositions (a,b), not the expanded five-gap
        # exponent tuple returned by gap_basis(). Reconstruct that tuple
        # from the cumulative block sizes before comparing the order.
        expanded = []
        for row in rows:
            powers = tuple(map(int, row["exponents"].split(":")))
            blocks = tuple(map(int, row["block_sizes"].split(":")))
            self.assertEqual(len(blocks), len(powers) + 1)
            alpha = [0] * 5
            cumulative = 0
            for power, block in zip(powers, blocks[:-1]):
                cumulative += block
                alpha[cumulative - 1] = power
            expanded.append(tuple(alpha))
        self.assertEqual(expanded, gap_basis())

    def test_recurrence_and_high_precision_linear_solve(self):
        basis, records, gram, chow, coeffs, residual, base, moment = compute(dps=30)
        self.assertEqual(len(basis), 126)
        self.assertEqual(len(chow), 126)
        self.assertEqual(len(coeffs), 126)
        expected = mp.pi**(mp.mpf(5) / 2) / (30 * mp.sqrt(3))
        self.assertLess(abs(base(tuple(range(5))) - expected), mp.mpf("1e-28"))
        self.assertLess(residual, mp.mpf("1e-22"))
        self.assertEqual(len({tuple(row) for row in basis}), 126)


if __name__ == "__main__":
    unittest.main()
