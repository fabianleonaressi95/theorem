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

from itertools import combinations, product
from math import comb, factorial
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


def _gf2_rank(columns: Iterable[int]) -> int:
    """Rank of a binary matrix given by integer-encoded columns."""
    pivots: Dict[int, int] = {}
    for original in columns:
        column = int(original)
        while column:
            pivot = column.bit_length() - 1
            if pivot in pivots:
                column ^= pivots[pivot]
            else:
                pivots[pivot] = column
                break
    return len(pivots)


def double_simplex_chain_betti(dimension: int) -> Dict[str, object]:
    """Compute F2 homology from the CW boundary matrices of D(Delta^d)."""
    if dimension < 0:
        raise ValueError("dimension must be non-negative")
    if dimension == 0:
        return {"cell_counts": (2,), "boundary_ranks": tuple(),
                "betti_f2": (2,)}
    vertices = tuple(range(dimension + 1))
    boundary_ranks = []
    for k in range(1, dimension):
        rows = tuple(frozenset(s) for s in combinations(vertices, k))
        row_index = {face: i for i, face in enumerate(rows)}
        columns = []
        for cell in combinations(vertices, k + 1):
            bits = 0
            for boundary_face in combinations(cell, k):
                bits ^= 1 << row_index[frozenset(boundary_face)]
            columns.append(bits)
        boundary_ranks.append(_gf2_rank(columns))
    top_boundary_bits = (1 << comb(dimension + 1, dimension)) - 1
    boundary_ranks.append(_gf2_rank((top_boundary_bits, top_boundary_bits)))
    cell_counts = tuple(comb(dimension + 1, k + 1)
                        for k in range(dimension)) + (2,)
    betti = []
    for k, count in enumerate(cell_counts):
        rank_dk = boundary_ranks[k - 1] if k > 0 else 0
        rank_next = boundary_ranks[k] if k < dimension else 0
        betti.append(count - rank_dk - rank_next)
    return {
        "cell_counts": cell_counts,
        "boundary_ranks": tuple(boundary_ranks),
        "betti_f2": tuple(betti),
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
        chain_data = {"cell_counts": tuple(), "boundary_ranks": tuple(),
                      "betti_f2": tuple()}
        euler = 0
        is_sphere_by_construction = True  # empty link is S^{-1} in the augmented convention
        homology_matches_sphere = None  # reduced H_{-1} is not stored in the ordinary chain tuple
    else:
        f_vector = ((2,) if d == 0 else
                    tuple(comb(d + 1, j + 1) for j in range(d)) + (2,))
        chain_data = double_simplex_chain_betti(d)
        euler = sum(((-1) ** j) * f for j, f in enumerate(f_vector))
        expected_betti = ((2,) if d == 0 else
                          tuple(1 if j in (0, d) else 0 for j in range(d + 1)))
        is_sphere_by_construction = True
        homology_matches_sphere = chain_data["betti_f2"] == expected_betti
    return {
        "dimension": d,
        "f_vector": f_vector,
        "cell_counts": chain_data["cell_counts"],
        "boundary_ranks_f2": chain_data["boundary_ranks"],
        "betti_f2": chain_data["betti_f2"],
        "euler_characteristic": euler,
        "is_sphere_by_construction": is_sphere_by_construction,
        "homology_matches_sphere_f2": homology_matches_sphere,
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


def _barycentric_boundary_f_vector(n_vertices: int) -> Tuple[int, ...]:
    """f-vector of sd(boundary of the (n_vertices-1)-simplex)."""
    if n_vertices < 2:
        raise ValueError("the boundary simplex needs at least two vertices")
    proper_faces = tuple(
        frozenset(choice)
        for size in range(1, n_vertices)
        for choice in combinations(range(n_vertices), size)
    )
    counts = [0] * (n_vertices - 1)

    def extend(chain_length: int, last: frozenset) -> None:
        counts[chain_length - 1] += 1
        for candidate in proper_faces:
            if len(candidate) > len(last) and last < candidate:
                extend(chain_length + 1, candidate)

    for face in proper_faces:
        extend(1, face)
    return tuple(counts)


def barycentric_double_link_f_vector(dimension: int) -> Tuple[int, ...]:
    """f-vector of the barycentric subdivision of D(Delta^dimension).

    D(Delta^d) is the suspension of sd(boundary Delta^d). Its vertices
    have a balanced coloring by face rank 1,...,d and the two apexes.
    """
    if dimension < 0:
        raise ValueError("dimension must be non-negative")
    if dimension == 0:
        return (2,)
    boundary_f = _barycentric_boundary_f_vector(dimension + 1)
    result = []
    for j in range(dimension + 1):
        current = boundary_f[j] if j < len(boundary_f) else 0
        previous = 1 if j == 0 else boundary_f[j - 1]
        result.append(current + 2 * previous)
    return tuple(result)


def h_vector_from_f_vector(f_vector: Tuple[int, ...]) -> Tuple[int, ...]:
    """Compute the h-vector of a pure simplicial complex from its f-vector."""
    if not f_vector:
        raise ValueError("f-vector must include at least f_0")
    dimension = len(f_vector) - 1
    h = []
    for i in range(dimension + 2):
        value = 0
        for j in range(i + 1):
            f_j_minus_1 = 1 if j == 0 else f_vector[j - 1]
            value += ((-1) ** (i - j)) * comb(dimension + 1 - j, i - j) * f_j_minus_1
        h.append(value)
    return tuple(h)


def barycentric_double_link_data(dimension: int) -> Dict[str, object]:
    """Return exact face-ring input data for a simplicial sphere link."""
    f_vector = barycentric_double_link_f_vector(dimension)
    h_vector = h_vector_from_f_vector(f_vector)
    # Rank coloring: a barycenter of an r-face has color r; the two
    # top-cell barycenters are the two vertices of the final color.
    color_classes = tuple(comb(dimension + 1, r)
                          for r in range(1, dimension + 1)) + (2,)
    return {
        "dimension": dimension,
        "f_vector": f_vector,
        "h_vector": h_vector,
        "balanced_color_class_sizes": color_classes,
        "maximal_facets": 2 * factorial(dimension + 1),
        "h_symmetric": h_vector == tuple(reversed(h_vector)),
        "h_nonnegative": all(value >= 0 for value in h_vector),
        "h_unimodal": all(h_vector[i] <= h_vector[i + 1]
                          for i in range((len(h_vector) - 1) // 2)),
        "l_sop_candidate": "one sum of vertex variables for each rank color",
        "lefschetz_element": "generic linear form; not fixed or rank-tested here",
    }


def certify_lefschetz_candidates() -> Dict[str, object]:
    """Certify combinatorial inputs, not the Hard Lefschetz maps themselves."""
    expected_h = {
        0: (1, 1),
        1: (1, 2, 1),
        2: (1, 5, 5, 1),
        3: (1, 12, 22, 12, 1),
        4: (1, 27, 92, 92, 27, 1),
        5: (1, 58, 359, 604, 359, 58, 1),
    }
    records = []
    for dimension in range(6):
        data = barycentric_double_link_data(dimension)
        if data["h_vector"] != expected_h[dimension]:
            raise AssertionError("unexpected h-vector for barycentric double link")
        if not data["h_symmetric"] or not data["h_nonnegative"] or not data["h_unimodal"]:
            raise AssertionError("h-vector failed the sphere symmetry/positivity checks")
        if sum(data["balanced_color_class_sizes"]) != data["f_vector"][0]:
            raise AssertionError("rank coloring does not account for every vertex")
        records.append(data)
    return {
        "dimensions_checked": tuple(range(6)),
        "records": tuple(records),
        "balanced_l_sop_candidates": True,
        "hard_lefschetz_maps_tested": False,
        "reason": "the graded face-ring quotient and a specific Lefschetz element still need an exact algebraic rank certificate",
    }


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
        if expected_dim >= 0 and not doubled["homology_matches_sphere_f2"]:
            raise AssertionError("doubled link does not have the computed sphere homology")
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
