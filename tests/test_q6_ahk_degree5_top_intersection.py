import csv
import json
import tempfile
import unittest
from fractions import Fraction
from pathlib import Path

from scripts.q6_ahk_degree5_top_intersection import (
    exact_audit,
    contribution_records,
    write_outputs,
)


class Q6AHKDegreeFiveTopIntersectionTests(unittest.TestCase):
    def test_exact_126_orbit_contraction(self):
        report = exact_audit()
        self.assertEqual(report["status"], "EXACT_CERTIFICATE")
        self.assertEqual(report["basis_dimension"], 126)
        self.assertEqual(report["stanley_reisner_degree_five_monomials"], 19502)
        self.assertEqual(report["unweighted_sum_of_126_coordinates"], -48)
        self.assertEqual(report["weighted_total"], "155520/1")
        self.assertEqual(report["target_factorization"], "5! * 6^4 = 155520")
        self.assertEqual(sum(
            Fraction(value) for value in report["chain_length_subtotals"].values()
        ), Fraction(155520))

    def test_every_orbit_contribution_is_exact_and_reconstructs_total(self):
        rows = contribution_records()
        self.assertEqual(len(rows), 126)
        total = sum((row["weighted_contribution"] for row in rows), Fraction(0))
        self.assertEqual(total, Fraction(155520))
        self.assertTrue(all(
            isinstance(row["divisor_expansion_coefficient"], Fraction)
            and isinstance(row["weighted_contribution"], Fraction)
            for row in rows
        ))

    def test_committed_csv_and_json_are_reproducible(self):
        root = Path(__file__).resolve().parents[1]
        csv_path = root / "data" / "q6_ahk_degree5_top_intersection_contributions.csv"
        json_path = root / "data" / "q6_ahk_degree5_top_intersection_audit.json"
        if not csv_path.exists() or not json_path.exists():
            self.skipTest("generated exact audit data not present in source checkout")
        rows = contribution_records()
        with csv_path.open(newline="", encoding="utf-8") as handle:
            committed = list(csv.DictReader(handle))
        self.assertEqual(len(committed), 126)
        expected = []
        for r in rows:
            expected.append({
                "index": str(r["index"]),
                "exponents": ":".join(map(str, r["exponents"])),
                "ordered_block_sizes": ":".join(map(str, r["block_sizes"])),
                "orbit_size": str(r["orbit_size"]),
                "representative_degree": str(r["representative_degree"]),
                "degree_coordinate": str(r["degree_coordinate"]),
                "divisor_expansion_coefficient": (
                    f"{r['divisor_expansion_coefficient'].numerator}/"
                    f"{r['divisor_expansion_coefficient'].denominator}"
                ),
                "weighted_contribution": (
                    f"{r['weighted_contribution'].numerator}/"
                    f"{r['weighted_contribution'].denominator}"
                ),
            })
        self.assertEqual(committed, expected)
        payload = json.loads(json_path.read_text(encoding="utf-8"))
        self.assertEqual(payload["weighted_total"], "155520/1")
        self.assertEqual(payload["unweighted_sum_of_126_coordinates"], -48)
        self.assertEqual(len(payload["coordinates"]), 126)
        self.assertEqual(
            [row["weighted_contribution"] for row in payload["coordinates"]],
            [row["weighted_contribution"] for row in expected],
        )


if __name__ == "__main__":
    unittest.main()
