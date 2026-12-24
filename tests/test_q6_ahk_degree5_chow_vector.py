import unittest

from scripts.q6_ahk_degree5_chow_vector import compute_certificate


class ExactDegreeFiveChowVectorTests(unittest.TestCase):
    def test_exact_degree_five_chow_vector(self):
        result = compute_certificate()
        vector = result["degree_vector"]
        self.assertEqual(result["basis_dimension"], 126)
        self.assertEqual(len(vector), 126)
        self.assertEqual(vector[:5], [6, 60, 120, 60, 6])
        self.assertEqual(vector[-1], 720)
        self.assertEqual(result["linear_relation_checks"], 122430)
        self.assertEqual(result["linear_relation_failures"], 0)
        self.assertEqual(sum(vector), -48)

    def test_basis_labels_are_unique_and_complete(self):
        result = compute_certificate(run_relation_audit=False)
        labels = [
            (tuple(row["exponents"]), tuple(row["block_sizes"]))
            for row in result["basis"]
        ]
        self.assertEqual(len(labels), 126)
        self.assertEqual(len(set(labels)), 126)
        for exponents, block_sizes in labels:
            self.assertEqual(sum(exponents), 5)
            self.assertEqual(sum(block_sizes), 6)
            self.assertTrue(all(size > 0 for size in block_sizes))
import csv
import json
import unittest
from math import factorial
from pathlib import Path

from scripts.q6_ahk_degree5_chow_vector import (
    degree_five_monomial_count,
    degree_state,
    orbit_records,
    top_self_intersection,
)


class Q6AHKDegreeFiveChowVectorTests(unittest.TestCase):
    def test_exact_orbit_basis_and_monomial_count(self):
        rows = orbit_records()
        self.assertEqual(len(rows), 126)
        self.assertEqual(degree_five_monomial_count(rows), 19502)
        self.assertEqual(sum(row["orbit_size"] for row in rows), 19502)

    def test_exact_degree_coordinates_are_integral(self):
        rows = orbit_records()
        self.assertTrue(all(isinstance(row["degree_coordinate"], int) for row in rows))
        self.assertEqual(
            rows[-1]["degree_coordinate"],
            720,  # the 720 maximal cones, each of multiplicity one
        )

    def test_linear_relation_reduction_is_choice_independent(self):
        for row in orbit_records():
            state = row["state"]
            self.assertEqual(
                degree_state(state, False),
                degree_state(state, True),
                msg=f"choice dependence for {row['exponents']} / {row['block_sizes']}",
            )

    def test_committed_csv_matches_exact_generator(self):
        rows = orbit_records()
        path = Path(__file__).resolve().parents[1] / "data" / "q6_ahk_degree5_chow_vector.csv"
        with path.open(newline="", encoding="utf-8") as handle:
            committed = list(csv.DictReader(handle))
        expected = [
            {
                "exponents": ":".join(map(str, row["exponents"])),
                "ordered_block_sizes": ":".join(map(str, row["block_sizes"])),
                "orbit_size": str(row["orbit_size"]),
                "representative_degree": str(row["representative_degree"]),
                "degree_coordinate": str(row["degree_coordinate"]),
            }
            for row in rows
        ]
        self.assertEqual(committed, expected)


    def test_committed_json_matches_exact_generator_and_csv(self):
        rows = orbit_records()
        path = Path(__file__).resolve().parents[1] / "data" / "q6_ahk_degree5_chow_vector.json"
        with path.open(encoding="utf-8") as handle:
            payload = json.load(handle)
        self.assertEqual(payload["status"], "EXACT_CERTIFICATE")
        self.assertEqual(payload["dimension"], 126)
        self.assertEqual(payload["monomial_count"], 19502)
        self.assertEqual(len(payload["coordinates"]), 126)
        expected = [
            {
                "index": index,
                "exponents": list(row["exponents"]),
                "ordered_block_sizes": list(row["block_sizes"]),
                "orbit_size": row["orbit_size"],
                "representative_degree": row["representative_degree"],
                "degree_coordinate": row["degree_coordinate"],
            }
            for index, row in enumerate(rows, start=1)
        ]
        self.assertEqual(payload["coordinates"], expected)
        vector = [row["degree_coordinate"] for row in rows]
        self.assertEqual(payload["checksums"], {
            "sum": sum(vector),
            "nonzero": sum(value != 0 for value in vector),
            "negative": sum(value < 0 for value in vector),
            "positive": sum(value > 0 for value in vector),
        })

    def test_permutohedron_top_intersection(self):
        rows = orbit_records()
        self.assertEqual(top_self_intersection(rows), factorial(5) * 6**4)
        self.assertEqual(top_self_intersection(rows), 155520)


if __name__ == "__main__":
    unittest.main()
