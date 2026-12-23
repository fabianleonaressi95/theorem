#!/usr/bin/env python3
"""T352: exact modular certificate for a 113x113 Jacobian minor at t=1/2.

At the symmetric Stachel witness t=1/2, every coefficient of the T340
analytic-form Jacobian lies in Z[1/6, sqrt(2), sqrt(3)].  The map
sqrt(2) -> 439 and sqrt(3) -> 149 in F_1009 is a valid specialization,
since 439^2=2 and 149^2=3 modulo 1009.

A nonzero 113x113 minor after this specialization proves that the original
algebraic minor is nonzero.  Thus the exact characteristic-zero rank is at
least 113.  The six independent global SE(3) gauge directions give the
general upper bound rank <= 114.  This audit deliberately does not claim
rank exactly 113: an exact seventh kernel vector is a separate open step.
"""
from __future__ import annotations

import json
from itertools import combinations, product

P = 1009
SQRT2 = 439
SQRT3 = 149
EXPECTED_MODULAR_RANK = 113
EXPECTED_MINOR_DETERMINANT = 462


def add(*xs: int) -> int:
    return sum(xs) % P


def mul(*xs: int) -> int:
    value = 1
    for x in xs:
        value = value * x % P
    return value


def inv(x: int) -> int:
    x %= P
    if x == 0:
        raise ZeroDivisionError("zero has no inverse in F_1009")
    return pow(x, -1, P)


def rank_and_pivots(matrix: list[list[int]]) -> tuple[int, list[int], list[int]]:
    a = [[x % P for x in row] for row in matrix]
    row_ids = list(range(len(a)))
    pivot_rows: list[int] = []
    pivot_cols: list[int] = []
    pivot_row = 0
    for col in range(len(a[0])):
        pivot = next((r for r in range(pivot_row, len(a)) if a[r][col]), None)
        if pivot is None:
            continue
        a[pivot_row], a[pivot] = a[pivot], a[pivot_row]
        row_ids[pivot_row], row_ids[pivot] = row_ids[pivot], row_ids[pivot_row]
        pivot_rows.append(row_ids[pivot_row])
        pivot_cols.append(col)
        scale = inv(a[pivot_row][col])
        a[pivot_row] = [mul(x, scale) for x in a[pivot_row]]
        for r in range(pivot_row + 1, len(a)):
            factor = a[r][col]
            if factor:
                a[r] = [(a[r][j] - factor * a[pivot_row][j]) % P
                        for j in range(len(a[0]))]
        pivot_row += 1
        if pivot_row == len(a):
            break
    return pivot_row, pivot_rows, pivot_cols


def determinant_mod(matrix: list[list[int]]) -> int:
    a = [[x % P for x in row] for row in matrix]
    n = len(a)
    determinant = 1
    for col in range(n):
        pivot = next((r for r in range(col, n) if a[r][col]), None)
        if pivot is None:
            return 0
        if pivot != col:
            a[col], a[pivot] = a[pivot], a[col]
            determinant = -determinant
        pivot_value = a[col][col]
        determinant = determinant * pivot_value % P
        pivot_inverse = inv(pivot_value)
        for r in range(col + 1, n):
            if a[r][col]:
                factor = a[r][col] * pivot_inverse % P
                for j in range(col + 1, n):
                    a[r][j] = (a[r][j] - factor * a[col][j]) % P
    return determinant % P


def cross(u: tuple[int, int, int], v: tuple[int, int, int]) -> tuple[int, int, int]:
    return (
        (u[1] * v[2] - u[2] * v[1]) % P,
        (u[2] * v[0] - u[0] * v[2]) % P,
        (u[0] * v[1] - u[1] * v[0]) % P,
    )


def build_specialized_jacobian() -> tuple[list[list[int]], list[tuple]]:
    """Build the T340 120x120 matrix over F_1009 at the exact t=1/2 pose."""
    isqrt2 = inv(SQRT2)
    isqrt3 = inv(SQRT3)
    isqrt6 = inv(mul(SQRT2, SQRT3))

    faces = list(product((1, -1), repeat=3))
    body_ids = sorted(
        [("panel", face) for face in faces]
        + [("dap", j) for j in range(12)],
        key=lambda item: (item[0], item[1]),
    )
    body_index = {body: i for i, body in enumerate(body_ids)}
    jacobian = [[0] * 120 for _ in range(120)]
    origins: dict[tuple, tuple[int, int, int]] = {}

    for j in range(12):
        origins[("dap", j)] = (0, 0, 0)
    for face in faces:
        origins[("panel", face)] = tuple(
            mul(2, sign, isqrt2, inv(3)) for sign in face
        )

    row = 0
    joint_id = 0
    for i, j in combinations(range(3), 2):
        k = ({0, 1, 2} - {i, j}).pop()
        for si, sj in product((1, -1), repeat=2):
            for sk in (1, -1):  # T323 axis_data order: face k=+1, then k=-1
                face_list = [None, None, None]
                face_list[i], face_list[j], face_list[k] = si, sj, sk
                face = tuple(face_list)

                point = [0, 0, 0]
                point[i] = mul(si, isqrt2)
                point[j] = mul(sj, isqrt2)
                panel_origin = origins[("panel", face)]
                rp = tuple((point[c] - panel_origin[c]) % P for c in range(3))

                sx, sy, sz = face
                # axis = (sx,sy,sz)/sqrt(3), reference = e_x.
                q1 = (0, mul(sz, isqrt2), -mul(sy, isqrt2) % P)
                q2 = (
                    -mul(2, isqrt6) % P,
                    mul(sx, sy, isqrt6),
                    mul(sx, sz, isqrt6),
                )

                ip = 6 * body_index[("panel", face)]
                idap = 6 * body_index[("dap", joint_id)]
                x, y, z = rp
                minus_skew = (
                    (0, z, -y % P),
                    (-z % P, 0, x),
                    (y, -x % P, 0),
                )
                for r in range(3):
                    jacobian[row + r][ip + r] = 1
                    for c in range(3):
                        jacobian[row + r][ip + 3 + c] = minus_skew[r][c] % P
                    jacobian[row + r][idap + r] = P - 1

                for offset, q in ((3, q1), (4, q2)):
                    for c in range(3):
                        jacobian[row + offset][ip + 3 + c] = q[c] % P
                        jacobian[row + offset][idap + 3 + c] = (-q[c]) % P

                row += 5
            joint_id += 1

    if row != 120 or joint_id != 12 or len(body_ids) != 20:
        raise AssertionError("T323/T340 model cardinalities changed")
    return jacobian, body_ids


def global_se3_generators(body_ids: list[tuple]) -> list[list[int]]:
    """Six global translation/rotation columns in body-origin twist coordinates."""
    isqrt2 = inv(SQRT2)
    isqrt3 = inv(SQRT3)
    origins = {}
    for j in range(12):
        origins[("dap", j)] = (0, 0, 0)
    for face in product((1, -1), repeat=3):
        origins[("panel", face)] = tuple(
            mul(2, sign, isqrt2, inv(3)) for sign in face
        )
    g = [[0] * 6 for _ in range(120)]
    for i, body in enumerate(body_ids):
        x, y, z = origins[body]
        base = 6 * i
        for c in range(3):
            g[base + c][c] = 1
            g[base + 3 + c][3 + c] = 1
        # v_origin = omega x origin = -skew(origin) omega.
        g[base + 0][4] = z
        g[base + 0][5] = -y % P
        g[base + 1][3] = -z % P
        g[base + 1][5] = x
        g[base + 2][3] = y
        g[base + 2][4] = -x % P
    return g


def matrix_product_is_zero(a: list[list[int]], b: list[list[int]]) -> bool:
    for row in a:
        for c in range(len(b[0])):
            if sum(row[k] * b[k][c] for k in range(len(row))) % P:
                return False
    return True


def audit() -> dict:
    if SQRT2 * SQRT2 % P != 2 or SQRT3 * SQRT3 % P != 3:
        raise AssertionError("chosen residues are not square roots in F_1009")

    jacobian, body_ids = build_specialized_jacobian()
    modular_rank, pivot_rows, pivot_cols = rank_and_pivots(jacobian)
    minor = [[jacobian[r][c] for c in pivot_cols] for r in pivot_rows]
    minor_det = determinant_mod(minor)

    gauge = global_se3_generators(body_ids)
    gauge_rank, _, _ = rank_and_pivots(gauge)
    gauge_annihilated = matrix_product_is_zero(jacobian, gauge)

    passed = (
        modular_rank == EXPECTED_MODULAR_RANK
        and minor_det == EXPECTED_MINOR_DETERMINANT
        and gauge_rank == 6
        and gauge_annihilated
    )
    return {
        "status": "PASS" if passed else "FAIL",
        "audit": "T352 exact modular specialization of the T340 analytic Jacobian",
        "witness": "Stachel symmetric pose t=1/2",
        "coefficient_field": "Q(sqrt(2),sqrt(3))",
        "specialization": {
            "prime": P,
            "sqrt2_residue": SQRT2,
            "sqrt3_residue": SQRT3,
            "sqrt2_square_check": SQRT2 * SQRT2 % P,
            "sqrt3_square_check": SQRT3 * SQRT3 % P,
        },
        "matrix_shape": [120, 120],
        "modular_rank": modular_rank,
        "minor_order": len(pivot_rows),
        "minor_determinant_mod_prime": minor_det,
        "minor_row_indices_zero_based": pivot_rows,
        "minor_column_indices_zero_based": pivot_cols,
        "global_SE3_gauge_rank_mod_prime": gauge_rank,
        "global_SE3_gauge_annihilated_mod_prime": gauge_annihilated,
        "exact_conclusion": (
            "The nonzero specialized 113x113 minor proves the characteristic-zero "
            "algebraic Jacobian rank is at least 113. Six independent global SE(3) "
            "symmetries give rank at most 114. Therefore the exact rank at this "
            "witness is either 113 or 114; an exact seventh kernel vector is still open."
        ),
        "epistemic_status": (
            "EXACT_CERTIFICATE_RANK_LOWER_BOUND_113; "
            "EXACT_RANK_113_VS_114_OPEN"
        ),
    }


if __name__ == "__main__":
    report = audit()
    print(json.dumps(report, indent=2))
    if report["status"] != "PASS":
        raise SystemExit("T352 exact modular Jacobian minor certificate failed")
