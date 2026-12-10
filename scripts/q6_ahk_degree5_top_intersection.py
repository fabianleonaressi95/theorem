#!/usr/bin/env python3
"""Exact orbit-by-orbit audit of the permutohedral divisor fifth power.

All arithmetic is Fraction/integer arithmetic. The 126 orbit-sum coordinates
are contracted against the multinomial expansion of the centered
permutohedron divisor D = sum_F |F|(6-|F|)/2 x_F.
"""
from __future__ import annotations

import csv
import json
from collections import defaultdict
from fractions import Fraction
from math import factorial, prod
from pathlib import Path

from scripts.q6_ahk_degree5_chow_vector import orbit_records, top_self_intersection


def divisor_coefficient(exponents: tuple[int, ...], blocks: tuple[int, ...]) -> Fraction:
    """Coefficient of the orbit monomial in D^5, exact over Q."""
    coefficient = Fraction(factorial(5), prod(factorial(a) for a in exponents))
    rank = 0
    for exponent, block_size in zip(exponents, blocks[:-1]):
        rank += block_size
        coefficient *= Fraction(rank * (6 - rank), 2) ** exponent
    return coefficient


def contribution_records() -> list[dict[str, object]]:
    records = orbit_records()
    if len(records) != 126:
        raise AssertionError(f"expected 126 orbit coordinates, got {len(records)}")
    output = []
    for index, row in enumerate(records, start=1):
        exponents = tuple(row["exponents"])
        blocks = tuple(row["block_sizes"])
        coefficient = divisor_coefficient(exponents, blocks)
        contribution = int(row["degree_coordinate"]) * coefficient
        output.append({
            "index": index,
            "exponents": exponents,
            "block_sizes": blocks,
            "orbit_size": int(row["orbit_size"]),
            "representative_degree": int(row["representative_degree"]),
            "degree_coordinate": int(row["degree_coordinate"]),
            "divisor_expansion_coefficient": coefficient,
            "weighted_contribution": contribution,
        })
    return output


def exact_audit() -> dict[str, object]:
    rows = contribution_records()
    raw_coordinate_sum = sum(int(row["degree_coordinate"]) for row in rows)
    weighted_total = sum(
        (row["weighted_contribution"] for row in rows), Fraction(0)
    )
    by_chain_length: dict[int, Fraction] = defaultdict(Fraction)
    for row in rows:
        by_chain_length[len(row["exponents"])] += row["weighted_contribution"]

    generator_total = top_self_intersection(orbit_records())
    if weighted_total != generator_total:
        raise AssertionError("independent orbit contraction disagrees with generator")
    if weighted_total != 155520:
        raise AssertionError(f"unexpected D^5: {weighted_total}")
    if raw_coordinate_sum != -48:
        raise AssertionError(f"unexpected unweighted coordinate sum: {raw_coordinate_sum}")
    if sum(by_chain_length.values(), Fraction(0)) != Fraction(155520):
        raise AssertionError("chain-length subtotal checksum failed")

    return {
        "status": "EXACT_CERTIFICATE",
        "basis_dimension": len(rows),
        "stanley_reisner_degree_five_monomials": sum(
            int(row["orbit_size"]) for row in rows
        ),
        "unweighted_sum_of_126_coordinates": raw_coordinate_sum,
        "warning": (
            "The raw coordinate sum is -48, not 155520. The top intersection "
            "is the weighted contraction against D^5."
        ),
        "divisor": "D = sum_{nonempty proper F subset [6]} |F|(6-|F|)/2 * x_F",
        "contraction": (
            "sum_(a,b) t_(a,b) * 5!/prod(a_i!) * "
            "prod_r (s_r*(6-s_r)/2)^a_r, s_r=b_1+...+b_r"
        ),
        "chain_length_subtotals": {
            str(k): f"{v.numerator}/{v.denominator}"
            for k, v in sorted(by_chain_length.items())
        },
        "weighted_total": f"{weighted_total.numerator}/{weighted_total.denominator}",
        "target_factorization": "5! * 6^4 = 155520",
        "coordinates": [
            {
                **{k: (list(v) if isinstance(v, tuple) else v)
                   for k, v in row.items()
                   if k not in ("divisor_expansion_coefficient", "weighted_contribution")},
                "divisor_expansion_coefficient": (
                    f"{row['divisor_expansion_coefficient'].numerator}/"
                    f"{row['divisor_expansion_coefficient'].denominator}"
                ),
                "weighted_contribution": (
                    f"{row['weighted_contribution'].numerator}/"
                    f"{row['weighted_contribution'].denominator}"
                ),
            }
            for row in rows
        ],
    }


def write_outputs(root: Path | None = None) -> tuple[Path, Path]:
    root = root or Path(__file__).resolve().parents[1]
    rows = contribution_records()
    csv_path = root / "data" / "q6_ahk_degree5_top_intersection_contributions.csv"
    json_path = root / "data" / "q6_ahk_degree5_top_intersection_audit.json"
    csv_path.parent.mkdir(parents=True, exist_ok=True)
    with csv_path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle)
        writer.writerow([
            "index", "exponents", "ordered_block_sizes", "orbit_size",
            "representative_degree", "degree_coordinate",
            "divisor_expansion_coefficient", "weighted_contribution",
        ])
        for row in rows:
            coefficient = row["divisor_expansion_coefficient"]
            contribution = row["weighted_contribution"]
            writer.writerow([
                row["index"], ":".join(map(str, row["exponents"])),
                ":".join(map(str, row["block_sizes"])), row["orbit_size"],
                row["representative_degree"], row["degree_coordinate"],
                f"{coefficient.numerator}/{coefficient.denominator}",
                f"{contribution.numerator}/{contribution.denominator}",
            ])
    payload = exact_audit()
    json_path.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n",
                         encoding="utf-8")
    return csv_path, json_path


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    result = exact_audit()
    if args.write:
        csv_path, json_path = write_outputs()
        result["csv"] = str(csv_path)
        result["json"] = str(json_path)
    print(json.dumps({k: v for k, v in result.items() if k != "coordinates"},
                     indent=2, sort_keys=True))
    print("Q6 AHK DEGREE-5 TOP INTERSECTION: EXACT PASS")
