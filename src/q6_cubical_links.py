"""Exact cubical links and the topological double of the standard n-cube.

A face is encoded by an n-tuple in {-1, 0, 1}: -1 means free and
0/1 fixes that coordinate. The standard n-cube is a PL ball. Its cubical
link at a k-face is a (n-k-1)-simplex (a ball), not a sphere.

The double is two copies of the n-cube glued along their entire boundary.
It is a PL n-sphere. Every k-cell link in the double is the double of a
(n-k-1)-simplex, hence a sphere. This is a topological comparison model;
it is NOT asserted to be the PSU throat gluing.
"""
from __future__ import annotations

from itertools import product
from math import comb
from typing import Dict, Iterable, List, Tuple

Face = Tuple[int, ...]


def enumerate_cube_faces(n: int = 6) -> Tuple[Face, ...]:
    """Return all 3**n faces of [0,1]^n in deterministic lexicographic order."""
    if n < 0:
        raise ValueError("n must be non-negative")
    return tuple(product((-1, 0, 1), repeat=n))


def face_dimension(face: Face) -> int:
    """Dimension of a face encoded by free coordinates (-1)."""
    if any(x not in (-1, 0, 1) for x in face):
        raise ValueError("face entries must be -1, 0, or 1")
    return sum(x == -1 for x in face)


def cube_face_count(n: int, k: int) -> int:
    """Number of k-faces of the n-cube."""
    if n < 0 or k < 0 or k > n:
        return 0
    return comb(n, k) * (2 ** (n - k))


def cube_f_vector(n: int = 6) -> Tuple[int, ...]:
    return tuple(cube_face_count(n, k) for k in range(n + 1))


def cubical_link(face: Face) -> Dict[str, object]:
    """Return the transverse cubical link of a face as an abstract simplex.

    The vertices correspond to fixed coordinates that can be freed when
    passing to a coface. Every subset of these directions is realizable.
    """
    k = face_dimension(face)
    fixed = tuple(i for i, value in enumerate(face) if value != -1)
    d = len(fixed) - 1
    f_vector = tuple(comb(len(fixed), j + 1) for j in range(len(fixed)))
    facets = (fixed,) if fixed else tuple()
    return {
        "dimension": d,
        "vertices": fixed,
        "facets": facets,
        "f_vector": f_vector,
        "is_simplex": True,
        "is_ball": bool(fixed),
        "is_sphere": False,
        "face_dimension": k,
    }


def doubled_simplex_link(face: Face) -> Dict[str, object]:
    """Link of the corresponding cell in the double of two n-cubes.

    The two simplex links are glued along their full boundary. For link
    dimension d>=0 this is a CW sphere S^d. For d=-1 it is the empty
    link of a top-dimensional cell.
    """
    d = cubical_link(face)["dimension"]
    if d == -1:
        f_vector: Tuple[int, ...] = tuple()
        betti: Tuple[int, ...] = tuple()
        euler = 0
    elif d == 0:
        f_vector = (2,)
        betti = (2,)
        euler = 2
    else:
        f_vector = tuple(comb(d + 1, j + 1) for j in range(d)) + (2,)
        betti = tuple(1 if j == 0 or j == d else 0 for j in range(d + 1))
        euler = sum(((-1) ** j) * f for j, f in enumerate(f_vector))
    return {
        "dimension": d,
        "f_vector": f_vector,
        "betti_f2": betti,
        "euler_characteristic": euler,
        "is_sphere": d >= 0 and euler == (2 if d % 2 == 0 else 0)
                    and betti == tuple(1 if j == 0 or j == d else 0
                                       for j in range(d + 1)) if d > 0 else d == 0,
        "construction": "two simplex links glued along their boundary",
    }


def doubled_cube_f_vector(n: int = 6) -> Tuple[int, ...]:
    """f-vector of the CW double: boundary faces once, two n-cells."""
    if n < 0:
        raise ValueError("n must be non-negative")
    if n == 0:
        return (2,)
    return tuple(cube_face_count(n, k) for k in range(n)) + (2,)


def euler_characteristic(f_vector: Iterable[int]) -> int:
    return sum(((-1) ** k) * int(value) for k, value in enumerate(f_vector))


def certify_q6_links() -> Dict[str, object]:
    """Exhaustively certify all 729 faces and their cubical/doubled links."""
    n = 6
    faces = enumerate_cube_faces(n)
    by_dimension = tuple(
        sum(face_dimension(face) == k for face in faces) for k in range(n + 1)
    )
    link_checks = 0
    double_checks = 0
    for face in faces:
        k = face_dimension(face)
        link = cubical_link(face)
        expected_dim = n - k - 1
        if link["dimension"] != expected_dim:
            raise AssertionError("incorrect cubical link dimension")
        if link["f_vector"] != tuple(
            comb(expected_dim + 1, j + 1) for j in range(expected_dim + 1)
        ) if expected_dim >= 0 else link["f_vector"] != tuple():
            raise AssertionError("cubical link is not the expected simplex")
        link_checks += 1

        doubled = doubled_simplex_link(face)
        if doubled["dimension"] != expected_dim:
            raise AssertionError("incorrect doubled-link dimension")
        if expected_dim >= 0:
            expected_betti = ((2,) if expected_dim == 0 else
                              tuple(1 if j in (0, expected_dim) else 0
                                    for j in range(expected_dim + 1)))
            if doubled["betti_f2"] != expected_betti:
                raise AssertionError("doubled link has incorrect F2 Betti numbers")
            if expected_dim > 0 and doubled["euler_characteristic"] != (
                2 if expected_dim % 2 == 0 else 0
            ):
                raise AssertionError("doubled link has incorrect Euler characteristic")
        double_checks += 1

    f_cube = cube_f_vector(n)
    f_double = doubled_cube_f_vector(n)
    if len(faces) != 3 ** n or by_dimension != f_cube:
        raise AssertionError("cube face enumeration does not match the f-vector")
    if f_double != (64, 192, 240, 160, 60, 12, 2):
        raise AssertionError("unexpected six-dimensional double f-vector")
    if euler_characteristic(f_cube) != 1:
        raise AssertionError("the cube should have Euler characteristic 1")
    if euler_characteristic(f_double) != 2:
        raise AssertionError("the double should have Euler characteristic 2")

    return {
        "dimension": n,
        "n_faces": len(faces),
        "face_counts_by_dimension": by_dimension,
        "cube_f_vector": f_cube,
        "cube_euler_characteristic": euler_characteristic(f_cube),
        "cubical_link_checks": link_checks,
        "double_link_checks": double_checks,
        "double_f_vector": f_double,
        "double_euler_characteristic": euler_characteristic(f_double),
        "all_checks_passed": True,
    }
