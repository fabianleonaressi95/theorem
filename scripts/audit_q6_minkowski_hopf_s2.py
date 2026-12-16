#!/usr/bin/env python3
"""Exact Q6 -> projective null cone -> Hopf S2 audit.

Uses only the Python standard library. The chosen 2+4 split is explicit and
coordinate-dependent; no full Q6 or Fano equivariance is claimed.
"""
from __future__ import annotations
import itertools
import json
from collections import Counter

def zeros(n, m):
    return [[0j for _ in range(m)] for _ in range(n)]

def eye(n):
    a = zeros(n, n)
    for i in range(n):
        a[i][i] = 1
    return a

def matmul(a, b):
    return [[sum(a[i][k] * b[k][j] for k in range(len(b)))
             for j in range(len(b[0]))] for i in range(len(a))]

def kron(a, b):
    out = zeros(len(a) * len(b), len(a[0]) * len(b[0]))
    for i in range(len(a)):
        for j in range(len(a[0])):
            for k in range(len(b)):
                for ell in range(len(b[0])):
                    out[i * len(b) + k][j * len(b[0]) + ell] = a[i][j] * b[k][ell]
    return out

def scale(c, a):
    return [[c * x for x in row] for row in a]

def add(a, b):
    return [[x + y for x, y in zip(ra, rb)] for ra, rb in zip(a, b)]

def clifford_2_4():
    """8x8 complex matrices with signature diag(+,+,-,-,-,-)."""
    I = eye(2)
    s1 = [[0, 1], [1, 0]]
    s2 = [[0, -1j], [1j, 0]]
    s3 = [[1, 0], [0, -1]]
    euclidean = [
        kron(kron(s1, I), I),
        kron(kron(s2, I), I),
        kron(kron(s3, s1), I),
        kron(kron(s3, s2), I),
        kron(kron(s3, s3), s1),
        kron(kron(s3, s3), s2),
    ]
    return [euclidean[0], euclidean[1]] + [scale(1j, g) for g in euclidean[2:]]

def rotate_bits3(v):
    return sum(((v >> i) & 1) << ((i + 1) % 3) for i in range(3))

def fano_lines():
    return sorted({tuple(sorted((u, v, u ^ v)))
                   for u in range(1, 8) for v in range(u + 1, 8)})

def signs(bits):
    return tuple(2 * b - 1 for b in bits)

def hopf_from_signs(s):
    """Exact Hopf map for z1=(s2+i s3)/2, z2=(s4+i s5)/2."""
    a, b, c, d = s[2], s[3], s[4], s[5]
    return ((a*c + b*d) // 2,
            (a*d - b*c) // 2,
            (a*a + b*b - c*c - d*d) // 4)

def state_bits(u, v):
    return tuple((u >> i) & 1 for i in range(3)) + tuple((v >> i) & 1 for i in range(3))

def main():
    gamma = clifford_2_4()
    eta = (1, 1, -1, -1, -1, -1)
    clifford_checks = 0
    for a in range(6):
        for b in range(6):
            lhs = add(matmul(gamma[a], gamma[b]), matmul(gamma[b], gamma[a]))
            rhs = scale(2 * eta[a] if a == b else 0, eye(8))
            if lhs != rhs:
                raise AssertionError(f"Clifford relation failed for ({a},{b})")
            clifford_checks += 1

    # Null-cone section: Q(a,b)=||a||^2-||b||^2 in R^(2,4).
    # For every centered cube vertex, ||a||^2=2 and ||b||^2=4.
    # The normalized point is (a/2, b/(2 sqrt(2))), hence both block
    # norms squared equal 1/2, total Euclidean norm squared 1, and Q=0.
    all_bits = list(itertools.product((0, 1), repeat=6))
    all_hopf = Counter()
    projective_reps = set()
    for bits in all_bits:
        s = signs(bits)
        a2 = s[0] * s[0] + s[1] * s[1]
        b2 = sum(x * x for x in s[2:])
        if (a2, b2) != (2, 4):
            raise AssertionError("Unexpected cube block norms")
        if a2 / 4 != b2 / 8 or a2 / 4 + b2 / 8 != 1:
            raise AssertionError("Normalized point is not unit-null")
        projective_reps.add(min(s, tuple(-x for x in s)))
        n = hopf_from_signs(s)
        if sum(x*x for x in n) != 1:
            raise AssertionError("Hopf image is not on S2")
        all_hopf[n] += 1
    if len(projective_reps) != 32:
        raise AssertionError("The projective quotient must identify exactly 32 antipodal pairs")
    if len(all_hopf) != 4 or set(all_hopf.values()) != {16}:
        raise AssertionError("The full cube must map to four equatorial directions, 16 each")

    mixed = [(u, v) for u in range(1, 8) for v in range(1, 8)]
    mixed_hopf = Counter(hopf_from_signs(signs(state_bits(u, v)))
                         for u, v in mixed)
    diagonal_hopf = Counter(hopf_from_signs(signs(state_bits(u, u)))
                            for u in range(1, 8))
    off_hopf = Counter(hopf_from_signs(signs(state_bits(u, v)))
                       for u in range(1, 8) for v in range(1, 8) if u != v)
    if sum(mixed_hopf.values()) != 49 or sum(diagonal_hopf.values()) != 7:
        raise AssertionError("Incorrect mixed or diagonal state count")
    if mixed_hopf != diagonal_hopf + off_hopf:
        raise AssertionError("Diagonal/off-diagonal Hopf counts do not add")
    expected_mixed = {(1, 0, 0): 11, (0, -1, 0): 10,
                      (-1, 0, 0): 14, (0, 1, 0): 14}
    expected_diagonal = {(1, 0, 0): 1, (0, -1, 0): 0,
                         (-1, 0, 0): 2, (0, 1, 0): 4}
    expected_off = {(1, 0, 0): 10, (0, -1, 0): 10,
                    (-1, 0, 0): 12, (0, 1, 0): 10}
    if {k: mixed_hopf[k] for k in expected_mixed} != expected_mixed:
        raise AssertionError("Unexpected 49-state Hopf distribution")
    if ({k: diagonal_hopf[k] for k in expected_diagonal} != expected_diagonal
            or {k: off_hopf[k] for k in expected_off} != expected_off):
        raise AssertionError("Unexpected diagonal/off-diagonal Hopf distribution")

    # Record the six ordered pairs on each Fano line under this chart.
    line_hopf = {}
    lines = set(fano_lines())
    if len(lines) != 7:
        raise AssertionError("The Fano plane must have seven lines")
    for line in sorted(lines):
        counts = Counter()
        for u, v in itertools.permutations(line, 2):
            counts[hopf_from_signs(signs(state_bits(u, v)))] += 1
        if sum(counts.values()) != 6:
            raise AssertionError("A Fano line must contain six ordered pairs")
        line_hopf["".join(map(str, line))] = {
            ",".join(map(str, k)): counts[k] for k in sorted(counts)
        }

    # Verify the Fano pair-to-line map commutes with the diagonal C3 action.
    for u, v in itertools.product(range(1, 8), repeat=2):
        if u == v:
            continue
        line = tuple(sorted((u, v, u ^ v)))
        ru, rv = rotate_bits3(u), rotate_bits3(v)
        rotated_line_from_pair = tuple(sorted((ru, rv, ru ^ rv)))
        rotated_line = tuple(sorted(rotate_bits3(x) for x in line))
        if rotated_line_from_pair != rotated_line or rotated_line not in lines:
            raise AssertionError("Fano completion is not C3-equivariant")

    report = {
        "status": "PASS",
        "arithmetic": "exact_integer_checks_plus_exact_complex_clifford_entries",
        "clifford_signature": "(2,4), eta=diag(+,+,-,-,-,-)",
        "clifford_representation": "8x8 complex Dirac matrices",
        "clifford_anticommutator_checks": clifford_checks,
        "ambient_null_cone": "Q= a1^2+a2^2-b1^2-b2^2-b3^2-b4^2 = 0",
        "cube_to_null_cone": "block normalization on the Euclidean S5 section",
        "projective_null_cone_topology": "(S1 x S3)/Z2",
        "cube_vertices": 64,
        "projective_antipodal_pairs": len(projective_reps),
        "hopf_map": "S3 -> S2, n=(2 Re(conj(z1)z2), 2 Im(conj(z1)z2), |z1|^2-|z2|^2)",
        "all_64_hopf_directions": {str(k): v for k, v in sorted(all_hopf.items())},
        "mixed_49_hopf_directions": {str(k): v for k, v in sorted(mixed_hopf.items())},
        "diagonal_7_hopf_directions": {str(k): v for k, v in sorted(diagonal_hopf.items())},
        "off_diagonal_42_hopf_directions": {str(k): v for k, v in sorted(off_hopf.items())},
        "fano_line_hopf_distribution": line_hopf,
        "fano_pair_to_line_C3_equivariance": True,
        "scope_limit": (
            "The Hopf image of the chosen cube chart is four equatorial S2 points, "
            "not a dense or uniform S2 sample. The 2+4 split and complex pairing "
            "are coordinate choices; no full Q6, Fano, Lorentz, or physical "
            "equivariance is claimed."
        ),
    }
    print(json.dumps(report, indent=2, sort_keys=True))

if __name__ == "__main__":
    main()
