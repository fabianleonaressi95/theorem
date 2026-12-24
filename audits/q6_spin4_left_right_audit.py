#!/usr/bin/env python3
"""Exact Q8 x Q8 -> SO(4) audit via left/right quaternion multiplication."""
from itertools import product

I4 = tuple(tuple(int(r == c) for c in range(4)) for r in range(4))
Q8 = (
    (1, 0, 0, 0), (-1, 0, 0, 0),
    (0, 1, 0, 0), (0, -1, 0, 0),
    (0, 0, 1, 0), (0, 0, -1, 0),
    (0, 0, 0, 1), (0, 0, 0, -1),
)


def qmul(x, y):
    a, b, c, d = x
    e, f, g, h = y
    return (
        a*e - b*f - c*g - d*h,
        a*f + b*e + c*h - d*g,
        a*g - b*h + c*e + d*f,
        a*h + b*g - c*f + d*e,
    )


def qconj(x):
    return (x[0], -x[1], -x[2], -x[3])


def mmul(A, B):
    return tuple(tuple(sum(A[r][k] * B[k][c] for k in range(4))
                       for c in range(4)) for r in range(4))


def transpose(A):
    return tuple(tuple(A[r][c] for r in range(4)) for c in range(4))


def left_matrix(x):
    basis = (Q8[0], Q8[2], Q8[4], Q8[6])
    cols = [qmul(x, e) for e in basis]
    return tuple(tuple(cols[c][r] for c in range(4)) for r in range(4))


def right_matrix(x):
    basis = (Q8[0], Q8[2], Q8[4], Q8[6])
    cols = [qmul(e, x) for e in basis]
    return tuple(tuple(cols[c][r] for c in range(4)) for r in range(4))


def det_bareiss(A):
    M = [list(row) for row in A]
    sign, previous = 1, 1
    n = len(M)
    for k in range(n - 1):
        if M[k][k] == 0:
            swap = next((r for r in range(k + 1, n) if M[r][k]), None)
            if swap is None:
                return 0
            M[k], M[swap] = M[swap], M[k]
            sign *= -1
        pivot = M[k][k]
        for r in range(k + 1, n):
            for c in range(k + 1, n):
                numerator = M[r][c] * pivot - M[r][k] * M[k][c]
                assert numerator % previous == 0
                M[r][c] = numerator // previous
        for r in range(k + 1, n):
            M[r][k] = 0
        previous = pivot
    return sign * M[n - 1][n - 1]


def run_audit():
    left = {x: left_matrix(x) for x in Q8}
    right = {x: right_matrix(x) for x in Q8}

    for M in list(left.values()) + list(right.values()):
        assert mmul(transpose(M), M) == I4
        assert det_bareiss(M) == 1

    for A in left.values():
        for B in right.values():
            assert mmul(A, B) == mmul(B, A)

    for x, y in product(Q8, repeat=2):
        assert mmul(left[x], left[y]) == left[qmul(x, y)]
        # Right multiplication reverses composition: R_x R_y = R_(y*x).
        assert mmul(right[x], right[y]) == right[qmul(y, x)]

    # q -> a*q*b^{-1}; the kernel is the diagonal centre.
    image = {
        mmul(left[a], right[qconj(b)])
        for a, b in product(Q8, repeat=2)
    }
    assert len(image) == 32
    assert I4 in image
    assert all(det_bareiss(M) == 1 for M in image)
    assert all(mmul(A, B) in image for A in image for B in image)

    kernel = [(a, b) for a, b in product(Q8, repeat=2)
              if mmul(left[a], right[qconj(b)]) == I4]
    assert set(kernel) == {(Q8[0], Q8[0]), (Q8[1], Q8[1])}

    L, R = set(left.values()), set(right.values())
    minus_I = tuple(tuple(-v for v in row) for row in I4)
    assert len(L) == len(R) == 8
    assert L & R == {I4, minus_I}

    return {
        "q8_order": 8,
        "product_order": 64,
        "diagonal_kernel_order": 2,
        "spin4_image_order": len(image),
        "left_image_order": len(L),
        "right_image_order": len(R),
        "left_right_intersection_order": len(L & R),
        "all_image_determinants_plus_one": True,
        "left_right_commute": True,
        "closure": True,
    }


if __name__ == "__main__":
    for key, value in run_audit().items():
        print(f"{key}={value}")
