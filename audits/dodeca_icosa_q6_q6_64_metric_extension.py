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
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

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
    edge, nonedge, antipode = reynolds_pair_squared_distances(t)
    h_values = np.asarray([0.0, 2.0, 4.0, 6.0])
    y_values = np.asarray([0.0, edge, nonedge, antipode])
    vandermonde = np.vander(h_values, 4, increasing=True)
    coefficients = np.linalg.solve(vandermonde, y_values)
    matrix = np.asarray(
        [[np.polynomial.polynomial.polyval(hamming(i, j), coefficients)
          for j in q6_vertices()] for i in q6_vertices()],
        dtype=float,
    )
    return matrix, {f"c{k}": float(value) for k, value in enumerate(coefficients)}


def audit_q6_64_vertex_extension(t: float = PSI_SG):
    """Audit the exact radial obstruction and the full signed-A5 square action."""
    from audits.dodeca_icosa_q6_count_bridge import (
        icosahedral_signed_axis_group,
        q6_square_faces,
    )
    from audits.dodeca_icosa_q6_a5_vertex_lift import a5_equivariant_q6_codes

    edge, nonedge, antipode = reynolds_pair_squared_distances(t)
    gap = antipode - 3.0 * edge
    matrix, coefficients = radial_interpolant_matrix(t)
    centering = np.eye(64) - np.ones((64, 64)) / 64.0
    gram = -0.5 * centering @ matrix @ centering
    gram = 0.5 * (gram + gram.T)
    min_eigenvalue = float(np.linalg.eigvalsh(gram).min())

    squares = q6_square_faces()
    group = tuple(sorted(icosahedral_signed_axis_group()))
    images = set()
    preserves = True
    for varying, fixed in squares:
        for permutation, signs in group:
            image_varying = frozenset(permutation[axis] for axis in varying)
            image_fixed = tuple(sorted(
                (permutation[axis],
                 bit if signs[axis] == 1 else 1 - bit)
                for axis, bit in fixed
            ))
            image = (image_varying, image_fixed)
            images.add(image)
            preserves = preserves and image in squares

    codes = tuple(a5_equivariant_q6_codes())
    hamming_two_edges = sum(
        1 for i, j in combinations(range(12), 2)
        if hamming(codes[i], codes[j]) == 2
    )
    return {
        "q6_vertex_count": 64,
        "signed_a5_order": len(group),
        "radial_extension_impossible": bool(gap > 0.0),
        "radial_extension_obstruction_gap": float(gap),
        "radial_squared_distances_h2_h4_h6": (float(edge), float(nonedge), float(antipode)),
        "radial_interpolant_coefficients": coefficients,
        "64x64_interpolant_shape": tuple(matrix.shape),
        "64x64_centered_gram_min_eigenvalue": min_eigenvalue,
        "64x64_interpolant_is_not_squared_euclidean": bool(min_eigenvalue < -1e-6),
        "q6_square_count": len(squares),
        "q6_square_boundary_edge_count": 4 * len(squares),
        "signed_a5_images_of_q6_squares": len(images),
        "signed_a5_preserves_all_240_squares": bool(preserves and images == squares),
        "icosahedral_hamming_two_edge_count": hamming_two_edges,
        "checks": {
            "radial_inequality_violated": bool(gap > 0.0),
            "interpolant_gram_indefinite": bool(min_eigenvalue < -1e-6),
            "all_square_cells_preserved_by_signed_a5": bool(preserves and images == squares),
            "icosahedral_edge_graph_has_30_hamming_two_pairs": hamming_two_edges == 30,
        },
    }
