"""64-vertex Q6 obstruction audit for extending the A5 Reynolds metric radially.

The 12-vertex A5-invariant metric has three prescribed squared distances
according to Hamming distances 2, 4, and 6.  This module tests whether those
values extend to a squared-Euclidean metric on all 64 Q6 vertices that depends
only on Hamming distance.  The answer is an exact NO: every radial
squared-Euclidean kernel on Q6 satisfies d^2(6) <= 3 d^2(2), while the
psi-Reynolds data violate that inequality.

The 240 square 2-cells are separately enumerated and checked as the standard
cubical Q6 incidence complex.  This is a combinatorial cell audit, not a
claim that a non-radial metric or Cartan filling has been constructed.
"""
from __future__ import annotations

from itertools import combinations, product
from math import comb

import numpy as np

from audits.dodeca_icosa_q6_count_bridge import (
    icosahedral_signed_axis_group,
    q6_square_faces,
)
from audits.dodeca_icosa_q6_a5_vertex_lift import (
    a5_equivariant_q6_codes,
    act_q6_vertex,
)

PSI_SG = 1.465571231876768


def reynolds_pair_squared_distances(t: float = PSI_SG):
    return (
        (12.0 + 8.0*t*t - 8.0*t) / 5.0,
        (8.0 + 12.0*t*t + 8.0*t) / 5.0,
        4.0 * (1.0 + t*t),
    )


def q6_vertices():
    return tuple(range(64))


def hamming(a: int, b: int) -> int:
    return (a ^ b).bit_count()


def radial_interpolant_matrix(t: float = PSI_SG):
    """64x64 radial squared-distance interpolant through h=0,2,4,6.

    A cubic in h is the unique degree<=3 interpolant through the four
    prescribed even-distance values.  Odd-distance values are merely the
    polynomial continuation; they are not fitted data.
    """
    import sympy as sp

    h = sp.symbols("h")
    c = sp.symbols("c0:4")
    polynomial = sum(c[k] * h**k for k in range(4))
    edge, nonedge, antipode = reynolds_pair_squared_distances(t)
    solution = sp.solve(
        [
            polynomial.subs(h, 0),
            polynomial.subs(h, 2) - edge,
            polynomial.subs(h, 4) - nonedge,
            polynomial.subs(h, 6) - antipode,
        ],
        c,
        dict=True,
    )[0]
    f = sp.lambdify(h, polynomial.subs(solution), "numpy")
    vertices = q6_vertices()
    return np.asarray(
        [[float(f(hamming(i, j))) for j in vertices] for i in vertices],
        dtype=float,
    ), {str(k): float(v) for k, v in solution.items()}


def centered_gram(distance_squared: np.ndarray):
    n = distance_squared.shape[0]
    center = np.eye(n) - np.ones((n, n)) / n
    gram = -0.5 * center @ distance_squared @ center
    return 0.5 * (gram + gram.T)


def audit_q6_64_vertex_extension(t: float = PSI_SG) -> dict:
    edge, nonedge, antipode = reynolds_pair_squared_distances(t)
    # Exact negative-type obstruction from the Hamming association scheme:
    # each radial squared-Euclidean kernel has nonnegative Krawtchouk
    # coefficients, and its h=6 value is at most 3 times its h=2 value.
    obstruction_gap = antipode - 3.0 * edge

    matrix, coefficients = radial_interpolant_matrix(t)
    eigenvalues = np.linalg.eigvalsh(centered_gram(matrix))

    faces = q6_square_faces()
    group = tuple(sorted(icosahedral_signed_axis_group()))
    codes = a5_equivariant_q6_codes()
    code_edge_pairs = {
        (i, j)
        for i, j in combinations(range(12), 2)
        if hamming(codes[i], codes[j]) == 2
    }

    # Every square is a unique pair of varying axes and an assignment of
    # the remaining four fixed coordinates. Its four boundary edges have
    # Hamming length one and its four vertices are distinct.
    square_boundary_count = 0
    for varying, fixed in faces:
        fixed_map = dict(fixed)
        corners = []
        for bits in product((0, 1), repeat=2):
            vertex = sum(bit << axis for axis, bit in fixed_map.items())
            for axis, bit in zip(sorted(varying), bits):
                vertex |= bit << axis
            corners.append(vertex)
        if len(set(corners)) != 4:
            raise AssertionError("Q6 square does not have four distinct vertices")
        edges = {
            tuple(sorted((corners[k], corners[(k + 1) % 4])))
            for k in range(4)
        }
        if len(edges) != 4 or any(hamming(a, b) != 1 for a, b in edges):
            raise AssertionError("Q6 square boundary is not a four-edge cubical cycle")
        square_boundary_count += len(edges)

    # Signed A5 acts on all 64 vertices and hence permutes the 240 square cells.
    square_images = set()
    for varying, fixed in faces:
        for permutation, signs in group[:1]:
            pass
        # The full action is checked by mapping each square's four vertices
        # and recovering its two varying coordinates/four fixed bits.
        for permutation, signs in group:
            corners = []
            fixed_map = dict(fixed)
            for bits in product((0, 1), repeat=2):
                vertex = sum(bit << axis for axis, bit in fixed_map.items())
                for axis, bit in zip(sorted(varying), bits):
                    vertex |= bit << axis
                corners.append(act_q6_vertex(vertex, permutation, signs))
            varying_image = frozenset(
                axis for axis in range(6)
                if len({(v >> axis) & 1 for v in corners}) == 2
            )
            fixed_image = tuple(sorted(
                (axis, (corners[0] >> axis) & 1)
                for axis in range(6) if axis not in varying_image
            ))
            square_images.add((varying_image, fixed_image))

    return {
        "q6_vertex_count": 64,
        "pair_distance_classes_from_12_orbit": {
            "hamming_2_squared_distance": edge,
            "hamming_4_squared_distance": nonedge,
            "hamming_6_squared_distance": antipode,
        },
        "radial_squared_euclidean_necessary_inequality": "d2(6) <= 3*d2(2)",
        "radial_extension_obstruction_gap": obstruction_gap,
        "radial_extension_impossible": obstruction_gap > 1e-10,
        "64x64_interpolant_shape": tuple(matrix.shape),
        "64x64_centered_gram_min_eigenvalue": float(eigenvalues.min()),
        "64x64_centered_gram_negative_eigenvalue_count": int(np.count_nonzero(eigenvalues < -1e-9)),
        "64x64_interpolant_is_not_squared_euclidean": bool(eigenvalues.min() < -1e-9),
        "cubic_interpolant_coefficients": coefficients,
        "q6_square_count": len(faces),
        "q6_square_boundary_edge_count": square_boundary_count,
        "signed_a5_order": len(group),
        "signed_a5_images_of_q6_squares": len(square_images),
        "signed_a5_preserves_all_240_squares": len(square_images) == len(faces),
        "icosahedral_hamming_two_edge_count": len(code_edge_pairs),
        "interpretation": (
            "No A5-invariant Hamming-radial squared-Euclidean extension of the "
            "12-point Reynolds metric to all 64 Q6 vertices; the cubical "
            "240-square incidence complex remains exactly A5-stable. A "
            "non-radial cell-dependent metric remains open."
        ),
    }


if __name__ == "__main__":
    import json
    print(json.dumps(audit_q6_64_vertex_extension(), indent=2, sort_keys=True))
