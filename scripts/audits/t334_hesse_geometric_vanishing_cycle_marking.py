#!/usr/bin/env python3
"""Exact rank-two monodromy audit from Hicks' Hesse vanishing-cycle slopes.

The four primitive homology slopes are stated in Hicks, Tropical Lagrangians
in toric del-Pezzo surfaces, Remark 5.2.2:
(0,1), (1,0), (1,1), (1,-1).

For each slope v, P_v is an SL(2,Z) matrix whose first column is v.
The local I_3 monodromy is P_v T^3 P_v^{-1}, with
T^3 = [[1,3],[0,1]]. We check an ordered product identity, but do not
claim that the source fixes this precise based-loop ordering.
"""
import json
import sympy as sp

T3 = sp.Matrix([[1, 3], [0, 1]])
SLOPES = ((0, 1), (1, 0), (1, 1), (1, -1))
CONJUGATORS = (
    sp.Matrix([[0, -1], [1, 0]]),
    sp.eye(2),
    sp.Matrix([[1, 0], [1, 1]]),
    sp.Matrix([[1, 0], [-1, 1]]),
)
ORDER = (0, 2, 1, 3)  # labels 1, 3, 2, 4


def as_list(matrix):
    return [[int(matrix[i, j]) for j in range(2)] for i in range(2)]


def audit():
    matrices = []
    checks = []
    for slope, p in zip(SLOPES, CONJUGATORS):
        m = p * T3 * p.inv()
        matrices.append(m)
        checks.append(
            p.det() == 1
            and (int(p[0, 0]), int(p[1, 0])) == slope
            and m.det() == 1
            and m.trace() == 2
            and all(int(m[i, j] - (1 if i == j else 0)) % 3 == 0
                    for i in range(2) for j in range(2))
        )
    product = sp.eye(2)
    for index in ORDER:
        product = product * matrices[index]
    residues = {(a % 3, b % 3) for a, b in SLOPES}
    result = {
        "status": "EXACT_SOURCE_SLOPE_GAMMA3_MARKING_MODEL",
        "source": "Jeffrey Hicks, Tropical Lagrangians in toric del-Pezzo surfaces, Remark 5.2.2 (2021)",
        "slopes": [list(v) for v in SLOPES],
        "conjugators": [as_list(p) for p in CONJUGATORS],
        "local_monodromies": [as_list(m) for m in matrices],
        "ordered_labels": [i + 1 for i in ORDER],
        "ordered_product": as_list(product),
        "primitive_slopes": all(sp.gcd(a, b) == 1 for a, b in SLOPES),
        "four_distinct_P1_F3_classes": len(residues) == 4,
        "all_local_checks": all(checks),
        "product_is_identity": product == sp.eye(2),
        "epistemic_boundary": (
            "The primitive slopes are source-stated geometric vanishing-cycle "
            "classes for a chosen path system. The precise based-loop order, "
            "orientation convention, and identification with the source figure's "
            "transport convention are not independently reconstructed here."
        ),
    }
    if not (result["primitive_slopes"] and result["four_distinct_P1_F3_classes"]
            and result["all_local_checks"] and result["product_is_identity"]):
        raise AssertionError("T334 exact Hesse slope monodromy audit failed")
    return result


if __name__ == "__main__":
    print(json.dumps(audit(), indent=2, sort_keys=True))
