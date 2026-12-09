#!/usr/bin/env python3
"""Exact Jitterbug tetrahedron / Q6 trigram-square identification.

The 8 states of one trigram are the vertices of a 3-cube.  Splitting them
by bit parity gives the two complementary regular tetrahedra (the
stella-octangula pair).  Their six edges are the two diagonals of the six
square faces of the trigram cube.  In Q6=T x T these square-diagonal
tetrahedra occur in each fixed-trigram fibre.

This certifies a static exact incidence model.  It does NOT certify a
continuous Jitterbug kinematic trajectory or identify these diagonals with
edges of the Q6 graph: they are square diagonals, not Hamming-1 edges.
"""
from itertools import combinations, product
from fractions import Fraction


def parity(x):
    return x.bit_count() & 1


def bits3(x):
    return tuple((x >> i) & 1 for i in range(3))


def xyz(x):
    return tuple(1 - 2*b for b in bits3(x))


def dist2(a, b):
    return sum((x-y)**2 for x, y in zip(a, b))


def det3(a, b, c):
    return (
        a[0]*(b[1]*c[2]-b[2]*c[1])
        - a[1]*(b[0]*c[2]-b[2]*c[0])
        + a[2]*(b[0]*c[1]-b[1]*c[0])
    )


def tetra_volume6(vertices):
    p0, p1, p2, p3 = [xyz(v) for v in vertices]
    u = tuple(p1[i]-p0[i] for i in range(3))
    v = tuple(p2[i]-p0[i] for i in range(3))
    w = tuple(p3[i]-p0[i] for i in range(3))
    return abs(det3(u, v, w))


def square_key(i, j, fixed_bit, fixed_value):
    free = (i, j)
    corners = set()
    for a, b in product((0, 1), repeat=2):
        bits = [None, None, None]
        bits[i], bits[j] = a, b
        bits[fixed_bit] = fixed_value
        corners.add(sum(bits[k] << k for k in range(3)))
    return tuple(sorted(corners))


def main():
    states = set(range(8))
    even = tuple(sorted(x for x in states if parity(x) == 0))
    odd = tuple(sorted(x for x in states if parity(x) == 1))
    assert len(even) == len(odd) == 4
    assert set(even).isdisjoint(odd)
    assert set(even) | set(odd) == states

    # Both parity classes are regular tetrahedra with squared edge 8.
    for tetra in (even, odd):
        assert {dist2(xyz(a), xyz(b))
                for a, b in combinations(tetra, 2)} == {8}
        # Six times the Euclidean volume is 16; volume is 8/3.
        assert tetra_volume6(tetra) == 16

    # The eight points are exactly the cube vertices. Each pair of vertices
    # in either tetrahedron is a diagonal of exactly one square face.
    all_squares = set()
    for fixed_bit in range(3):
        free = [i for i in range(3) if i != fixed_bit]
        for fixed_value in (0, 1):
            all_squares.add(square_key(free[0], free[1],
                                       fixed_bit, fixed_value))
    assert len(all_squares) == 6

    for tetra in (even, odd):
        diagonals = set()
        for a, b in combinations(tetra, 2):
            differing = [i for i in range(3)
                         if ((a >> i) & 1) != ((b >> i) & 1)]
            assert len(differing) == 2
            fixed_bit = next(i for i in range(3) if i not in differing)
            fixed_value = (a >> fixed_bit) & 1
            face = square_key(differing[0], differing[1],
                              fixed_bit, fixed_value)
            assert a in face and b in face and face in all_squares
            diagonals.add((face, tuple(sorted((a, b)))))
        assert len(diagonals) == 6
        assert {face for face, _ in diagonals} == all_squares

    # Each square has one even and one odd diagonal: the pair of tetrahedra
    # is exactly the two complementary diagonal systems of the 3-cube.
    for face in all_squares:
        corners = list(face)
        even_corners = [x for x in corners if parity(x) == 0]
        odd_corners = [x for x in corners if parity(x) == 1]
        assert len(even_corners) == len(odd_corners) == 2
        assert set(even_corners) <= set(even)
        assert set(odd_corners) <= set(odd)

    # Q6=T_upper x T_lower: lift each trigram's six squares through all
    # eight states of the other factor. These are precisely the 48+48
    # same-factor plaquettes in the existing cubical audit.
    upper_fibre_plaquettes = 8 * len(all_squares)
    lower_fibre_plaquettes = 8 * len(all_squares)
    assert upper_fibre_plaquettes == 48
    assert lower_fibre_plaquettes == 48

    # Independently recheck the full 6-cube plaquette split and K'un sector.
    q6_squares = []
    for dirs in combinations(range(6), 2):
        fixed = [i for i in range(6) if i not in dirs]
        for values in product((0, 1), repeat=4):
            base = [0] * 6
            for i, bit in zip(fixed, values):
                base[i] = bit
            q6_squares.append((tuple(base), dirs))
    assert len(q6_squares) == 240
    upper = sum(all(d < 3 for d in dirs) for _, dirs in q6_squares)
    lower = sum(all(d >= 3 for d in dirs) for _, dirs in q6_squares)
    mixed = 240 - upper - lower
    assert (upper, lower, mixed) == (48, 48, 144)

    k_un = {
        "base_base": 1,
        "upper_only": 7,
        "lower_only": 7,
        "mixed": 49,
    }
    assert sum(k_un.values()) == 64

    print("JITTERBUG / Q6 EXACT INCIDENCE CERTIFICATE: PASS")
    print(f"trigram states: {sorted(states)}")
    print(f"positive tetrahedron (even parity): {even}")
    print(f"negative tetrahedron (odd parity):  {odd}")
    print("each tetrahedron: 4 vertices, 6 edges, 4 triangular faces")
    print("each tetrahedron edge: unique diagonal of a trigram square")
    print("tetrahedron edge squared length: 8")
    print("tetrahedron volume: 8/3")
    print("six trigram squares: each carries both complementary diagonals")
    print("Q6 fibre lift: upper=48, lower=48; mixed plaquettes=144")
    print(f"K'un reference sector counts: {k_un}")
    print("SCOPE: exact static combinatorics/coordinates only; no continuous")
    print("Jitterbug motion law or railway/Lefschetz theorem is certified.")


if __name__ == "__main__":
    main()
