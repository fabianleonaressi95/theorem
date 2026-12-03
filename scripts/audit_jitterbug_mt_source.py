"""Exact source-level consistency audit for Stachel's tetrahedral M_T branch.

No panel-coordinate curve or screw Jacobian is fabricated here. The audit
checks the algebraic relations and angle/plane data stated in Stachel (1991).
"""
from __future__ import annotations

from fractions import Fraction


def audit() -> dict[str, object]:
    # tan(phi/2)^2 = 2, hence cos(phi) = (1-2)/(1+2).
    tan_half_phi_squared = 2
    cos_phi = Fraction(1 - tan_half_phi_squared, 1 + tan_half_phi_squared)
    cos_tetrahedral_dihedral = -cos_phi

    # Work in coefficient vectors for affine forms c_a*a1 + c_d*d.
    a1 = (1, 0)
    d = (0, 1)
    b1 = tuple(x - y for x, y in zip(a1, d))
    a2 = tuple(-x for x in b1)
    b2 = tuple(x - y for x, y in zip(a2, d))
    neg_b1 = tuple(-x for x in b1)
    neg_a1 = tuple(-x for x in a1)

    opposite_plane_pairs = ((1, 8), (2, 7), (3, 6), (4, 5))
    covered_planes = sorted({i for pair in opposite_plane_pairs for i in pair})
    orientation_pattern = ("out", "in", "out", "in", "out", "in", "out", "in")

    return {
        "source": "H. Stachel, The HEUREKA-Polyhedron (1991), pp. 456-457",
        "branch": "M_T",
        "tan_half_phi_squared": tan_half_phi_squared,
        "cos_phi_exact": cos_phi,
        "cos_tetrahedral_dihedral_exact": cos_tetrahedral_dihedral,
        "opposite_plane_pairs": opposite_plane_pairs,
        "all_eight_planes_paired_once": covered_planes == list(range(1, 9)),
        "oriented_normal_pattern_as_reported": orientation_pattern,
        "second_solution_relations_exact": a2 == neg_b1 and b2 == neg_a1,
        "reported_intermediate_edge_ratio": (1, 2),
        "reported_endpoint_edge_ratios": ((0, 1), (1, 1)),
        "source_theorem": "Stachel states M_O and M_T are constrained motions of H",
        "panel_coordinate_curve": "NOT_RECONSTRUCTED",
        "screw_jacobian_rank": "OPEN",
        "kinematic_status": "SOURCE_ALGEBRA_CHECKED; INDEPENDENT_JACOBIAN_OPEN",
    }


if __name__ == "__main__":
    report = audit()
    for key, value in report.items():
        print(f"{key}: {value}")
    if report["cos_phi_exact"] != Fraction(-1, 3):
        raise SystemExit("Unexpected octahedral dihedral cosine")
    if report["cos_tetrahedral_dihedral_exact"] != Fraction(1, 3):
        raise SystemExit("Unexpected tetrahedral dihedral cosine")
    if not report["all_eight_planes_paired_once"]:
        raise SystemExit("Opposite-plane pairing is not a partition")
    if not report["second_solution_relations_exact"]:
        raise SystemExit("Stachel's second-solution relations failed")
