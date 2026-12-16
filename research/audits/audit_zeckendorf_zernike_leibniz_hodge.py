#!/usr/bin/env python3
"""Exact, dependency-free first audit for the Zeckendorf–Zernike–Leibniz–Hodge bridge.

Scope: canonical indexing, exact radial orthogonality, a polynomial Leibniz
identity, and a separate simplicial Hodge-complex sanity check.  The last
check is NOT a Q6 computation and no geometric equivalence is inferred.
"""
from fractions import Fraction
from math import factorial


def fibs_through(limit: int) -> list[int]:
    """Distinct positive Fibonacci numbers, beginning 1, 2."""
    values = [1, 2]
    while values[-1] <= limit:
        values.append(values[-1] + values[-2])
    return [v for v in values if v <= limit]


def zeckendorf(n: int) -> tuple[int, ...]:
    """Return Fibonacci indices (F_2=1, F_3=2) in the greedy expansion."""
    if n < 1:
        raise ValueError("Zeckendorf coding here is defined for n >= 1")
    fibs = [1, 2]
    while fibs[-1] <= n:
        fibs.append(fibs[-1] + fibs[-2])
    remainder = n
    chosen = []
    for index in range(len(fibs) - 1, -1, -1):
        if fibs[index] <= remainder:
            chosen.append(index + 2)
            remainder -= fibs[index]
    if remainder:
        raise AssertionError("greedy expansion left a remainder")
    return tuple(sorted(chosen))


def decode_zeckendorf(indices: tuple[int, ...]) -> int:
    if any(b - a == 1 for a, b in zip(indices, indices[1:])):
        raise ValueError("consecutive Fibonacci indices are forbidden")
    return sum(fibonacci_value(k) for k in indices)


def fibonacci_value(index: int) -> int:
    a, b = 0, 1
    for _ in range(index):
        a, b = b, a + b
    return a


def mode_from_rank(rank: int) -> tuple[int, int]:
    """1-based enumeration: n=0,1,...; m=-n,-n+2,...,n."""
    if rank < 1:
        raise ValueError("rank must be positive")
    n = 0
    while rank > (n + 1) * (n + 2) // 2:
        n += 1
    previous = n * (n + 1) // 2
    offset = rank - previous - 1
    return n, -n + 2 * offset


def rank_from_mode(n: int, m: int) -> int:
    if n < 0 or abs(m) > n or (n - m) % 2:
        raise ValueError("inadmissible Zernike index")
    return n * (n + 1) // 2 + (m + n) // 2 + 1


def radial_zernike(n: int, m: int) -> dict[int, Fraction]:
    """R_n^m(r), represented as {power: exact coefficient}; m may be signed."""
    m = abs(m)
    if n < 0 or m > n or (n - m) % 2:
        raise ValueError("inadmissible Zernike index")
    out: dict[int, Fraction] = {}
    for s in range((n - m) // 2 + 1):
        power = n - 2 * s
        coeff = Fraction(
            (-1) ** s * factorial(n - s),
            factorial(s) * factorial((n + m) // 2 - s)
            * factorial((n - m) // 2 - s),
        )
        out[power] = coeff
    return out


def radial_inner(a: dict[int, Fraction], b: dict[int, Fraction]) -> Fraction:
    """Integral_0^1 a(r)b(r) r dr, evaluated exactly."""
    total = Fraction(0)
    for i, ci in a.items():
        for j, cj in b.items():
            total += ci * cj / (i + j + 2)
    return total


def derivative(poly: dict[int, Fraction]) -> dict[int, Fraction]:
    return {p - 1: p * c for p, c in poly.items() if p and c}


def multiply(a: dict[int, Fraction], b: dict[int, Fraction]) -> dict[int, Fraction]:
    out: dict[int, Fraction] = {}
    for i, ci in a.items():
        for j, cj in b.items():
            out[i + j] = out.get(i + j, Fraction(0)) + ci * cj
    return {p: c for p, c in out.items() if c}


def add(a: dict[int, Fraction], b: dict[int, Fraction]) -> dict[int, Fraction]:
    out = dict(a)
    for p, c in b.items():
        out[p] = out.get(p, Fraction(0)) + c
    return {p: c for p, c in out.items() if c}


def scale(poly: dict[int, Fraction], scalar: Fraction) -> dict[int, Fraction]:
    return {p: scalar * c for p, c in poly.items() if scalar * c}


def audit_zeckendorf(max_rank: int = 2000) -> int:
    for rank in range(1, max_rank + 1):
        code = zeckendorf(rank)
        assert decode_zeckendorf(code) == rank
        assert all(b - a > 1 for a, b in zip(code, code[1:]))
    return max_rank


def audit_mode_bijection(max_degree: int = 40) -> int:
    count = 0
    for n in range(max_degree + 1):
        for m in range(-n, n + 1, 2):
            rank = rank_from_mode(n, m)
            assert mode_from_rank(rank) == (n, m)
            assert decode_zeckendorf(zeckendorf(rank)) == rank
            count += 1
    assert count == (max_degree + 1) * (max_degree + 2) // 2
    return count


def audit_radial_orthogonality(max_degree: int = 16) -> int:
    checks = 0
    for m in range(max_degree + 1):
        degrees = range(m, max_degree + 1, 2)
        polys = {n: radial_zernike(n, m) for n in degrees}
        for n, a in polys.items():
            for n2, b in polys.items():
                value = radial_inner(a, b)
                expected = Fraction(1, 2 * (n + 1)) if n == n2 else Fraction(0)
                assert value == expected, (n, n2, m, value, expected)
                checks += 1
    return checks


def audit_leibniz() -> int:
    """Check (fg)' = f'g + fg' exactly on a family of Zernike radial factors."""
    checks = 0
    for n in range(1, 13):
        for m in range(n % 2, n + 1, 2):
            f = radial_zernike(n, m)
            g = radial_zernike(n + 2, m)
            lhs = derivative(multiply(f, g))
            rhs = add(multiply(derivative(f), g), multiply(f, derivative(g)))
            assert lhs == rhs
            checks += 1
    return checks


def matmul(a: list[list[int]], b: list[list[int]]) -> list[list[int]]:
    return [[sum(a[i][k] * b[k][j] for k in range(len(b)))
             for j in range(len(b[0]))] for i in range(len(a))]


def rank_rational(matrix: list[list[int]]) -> int:
    """Exact Gaussian elimination over Q."""
    a = [[Fraction(x) for x in row] for row in matrix]
    rows, cols = len(a), len(a[0])
    pivot_row = 0
    for col in range(cols):
        pivot = next((r for r in range(pivot_row, rows) if a[r][col]), None)
        if pivot is None:
            continue
        a[pivot_row], a[pivot] = a[pivot], a[pivot_row]
        scale_factor = a[pivot_row][col]
        a[pivot_row] = [x / scale_factor for x in a[pivot_row]]
        for r in range(rows):
            if r != pivot_row and a[r][col]:
                factor = a[r][col]
                a[r] = [x - factor * y for x, y in zip(a[r], a[pivot_row])]
        pivot_row += 1
        if pivot_row == rows:
            break
    return pivot_row


def audit_hodge_triangle() -> tuple[int, int, int]:
    """Cochain sanity check for one filled 2-simplex (not Q6)."""
    d0 = [[-1, 1, 0], [-1, 0, 1], [0, -1, 1]]
    d1 = [[1, -1, 1]]
    composition = matmul(d1, d0)
    assert composition == [[0, 0, 0]]
    r0, r1 = rank_rational(d0), rank_rational(d1)
    betti = (3 - r0, 3 - r0 - r1, 1 - r1)
    assert betti == (1, 0, 0)
    assert sum((-1) ** k * b for k, b in enumerate(betti)) == 1
    return r0, r1, betti[0]


def main() -> None:
    zeck = audit_zeckendorf()
    modes = audit_mode_bijection()
    radial = audit_radial_orthogonality()
    leibniz = audit_leibniz()
    hodge = audit_hodge_triangle()
    print("PASS Zeckendorf round-trips:", zeck)
    print("PASS Zeckendorf <-> admissible Zernike modes:", modes)
    print("PASS exact radial orthogonality integrals:", radial)
    print("PASS exact polynomial Leibniz identities:", leibniz)
    print("PASS filled-triangle cochain/Hodge sanity:", hodge)
    print("LIMIT: no Q6 operator intertwiner, spherical transform, or physical claim tested.")


if __name__ == "__main__":
    main()
