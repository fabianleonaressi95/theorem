#!/usr/bin/env python3
"""Exact Fano/trigram incidence and Q6 sign-multiplicity bridge."""
from pathlib import Path
import runpy

# Bit i is the coefficient of alpha**i in F_8=F_2[alpha]/(alpha^3+alpha+1).
POWER_VECTORS = (1, 2, 4, 3, 6, 7, 5)
DIFFERENCE_SET = (0, 1, 3)


def xor_sum(values):
    out = 0
    for value in values:
        out ^= value
    return out


def fano_lines():
    return tuple(tuple(sorted((k + d) % 7 for d in DIFFERENCE_SET))
                 for k in range(7))


def verify_fano_trigram_bridge():
    assert set(POWER_VECTORS) == set(range(1, 8))
    lines = fano_lines()
    assert len(set(lines)) == 7
    assert all(len(line) == 3 for line in lines)
    for line in lines:
        assert xor_sum(POWER_VECTORS[k] for k in line) == 0
    pair_counts = {}
    for line in lines:
        for i in range(3):
            for j in range(i + 1, 3):
                pair = tuple(sorted((line[i], line[j])))
                pair_counts[pair] = pair_counts.get(pair, 0) + 1
    assert len(pair_counts) == 21
    assert set(pair_counts.values()) == {1}
    assert all(sum(k in line for line in lines) == 3 for k in range(7))
    return lines


def existing_q6_sign_audit():
    root = Path(__file__).resolve().parents[2]
    audit = root / "scripts" / "audits" / "t316_q6_sign_isotypic_multiplicity.py"
    result = runpy.run_path(str(audit))["build_audit"]()
    assert result["group_order"] == 24
    assert result["sign_isotypic_multiplicity_over_Q"] == 7
    assert result["dim_H2_Q6_two_skeleton"] == 111
    return result


def build_result():
    lines = verify_fano_trigram_bridge()
    q6 = existing_q6_sign_audit()
    return {
        "field": "F_8 = F_2[alpha]/(alpha^3+alpha+1)",
        "point_labels": list(range(7)),
        "trigram_vectors_binary": list(POWER_VECTORS),
        "difference_set": list(DIFFERENCE_SET),
        "fano_lines": [list(line) for line in lines],
        "fano_axioms": "PASS",
        "q6_sign_multiplicity": q6["sign_isotypic_multiplicity_over_Q"],
        "q6_h2_dimension": q6["dim_H2_Q6_two_skeleton"],
        "comparison_status": "EXACT_CARDINALITY_AND_INCIDENCE; NO_CANONICAL_IDENTIFICATION",
        "reason": (
            "S4 acts on the sign-isotypic component as scalar sign; "
            "the multiplicity space is 7-dimensional and has no preferred "
            "basis or Fano incidence from this S4 action alone."
        ),
    }


if __name__ == "__main__":
    result = build_result()
    print("T316 Fano-trigram-sign-seven bridge: PASS")
    for key, value in result.items():
        print(f"{key}: {value}")
