#!/usr/bin/env python3
"""Exact arithmetic audit of published 64-TG source constraints.

The source claims are encoded as reported constraints, not silently treated as
a verified coordinate model. All volume arithmetic is performed in the
coefficient field Q*sqrt(2), with the reference edge a kept symbolic.
"""
from fractions import Fraction


Q = Fraction


def source_volume_audit():
    # Every value below is the rational coefficient multiplying sqrt(2)*a^3.
    tetra_a_over_2 = Q(1, 96)
    octa_a_over_2 = Q(1, 24)
    square_pyramid_a_over_2 = Q(1, 48)

    cuboctahedron_a = Q(5, 3)
    tetrahedra_56 = 56 * tetra_a_over_2
    tetrahedra_64 = 64 * tetra_a_over_2
    square_pyramids_24 = 24 * square_pyramid_a_over_2
    octahedra_14 = 14 * octa_a_over_2
    octahedra_6 = 6 * octa_a_over_2

    # The cuboctahedron is decomposed into 56 tetrahedra, 24 pyramidal voids,
    # and 14 octahedral cavities.
    cuboctahedron_decomposition = (
        tetrahedra_56 + square_pyramids_24 + octahedra_14
    )

    # The reported 64-TG volume is the 64 tetrahedra plus the 14 octahedral
    # cavities; equivalently, eight stellated-octahedron units plus six
    # central half-edge octahedra.
    grid_volume_from_cells = tetrahedra_64 + octahedra_14
    grid_volume_from_nested_solids = Q(1, 1) + octahedra_6

    return {
        "coefficient_field": "Q * sqrt(2) * a^3",
        "cuboctahedron_a": cuboctahedron_a,
        "56_tetrahedra_a_over_2": tetrahedra_56,
        "64_tetrahedra_a_over_2": tetrahedra_64,
        "24_square_pyramids_a_over_2": square_pyramids_24,
        "14_octahedra_a_over_2": octahedra_14,
        "6_octahedra_a_over_2": octahedra_6,
        "cuboctahedron_volume_identity": (
            cuboctahedron_decomposition == cuboctahedron_a
        ),
        "64tg_volume_from_tetrahedra_plus_14_voids": grid_volume_from_cells,
        "64tg_volume_from_8_stellated_octahedra_plus_6_octahedra": (
            grid_volume_from_nested_solids
        ),
        "two_64tg_volume_decompositions_agree": (
            grid_volume_from_cells == grid_volume_from_nested_solids
        ),
        "64tg_volume_coefficient": grid_volume_from_cells,
        "tetrahedral_packing_fraction_64tg": (
            tetrahedra_64 / grid_volume_from_cells
        ),
        "tetrahedral_packing_fraction_cuboctahedron": (
            tetrahedra_56 / cuboctahedron_a
        ),
    }


def source_count_audit():
    return {
        "reported_40_plus_24_equals_64": 40 + 24 == 64,
        "reported_8_stars_times_8_tetrahedra_equals_64": 8 * 8 == 64,
        "reported_octahedral_cavities": 14,
        "reported_cavities_nested_in_8_stellated_octahedra": 8,
        "reported_cavities_in_central_octahedron": 6,
        "cavity_face_incidence_count": 14 * 8,
        "reported_total_tetrahedron_face_incidences": 64 * 4,
        "reported_bare_triangular_faces": 64 * 4 - 14 * 8,
        "reported_graph_vertices": 63,
        "reported_graph_segments": 240,
        "reported_connected_graph_cycle_rank": 240 - 63 + 1,
    }


def compare_with_connected_q6_chain():
    # Exact output of the connected Q6-indexed construction in the companion
    # audit: eight octahedral stars joined in a path and coned into 64 tets.
    candidate = {
        "tetrahedra": 64,
        "vertices": 35,
        "edges": 123,
        "unique_triangular_faces": 153,
        "boundary_triangles": 50,
        "tetrahedron_edge_squared_lengths": {"1": 3, "2": 3},
    }
    source_reported = {
        "tetrahedra": 64,
        "vertices": 63,
        "edges": 240,
        "bare_triangular_faces": 144,
        "regular_tetrahedron_edge_squared_lengths": "one value, all six equal",
    }
    return {
        "candidate": candidate,
        "source_reported": source_reported,
        "same_tetrahedron_count": True,
        "same_vertex_count": candidate["vertices"] == source_reported["vertices"],
        "same_edge_count": candidate["edges"] == source_reported["edges"],
        "same_bare_face_count": (
            candidate["boundary_triangles"] == source_reported["bare_triangular_faces"]
        ),
        "candidate_tetrahedra_are_regular": False,
        "source_tetrahedra_reported_as_regular_edge_a_over_2": True,
        "is_same_geometric_model": False,
    }


def audit():
    volumes = source_volume_audit()
    counts = source_count_audit()
    comparison = compare_with_connected_q6_chain()
    return {
        "volume_audit": {
            key: str(value) if isinstance(value, Fraction) else value
            for key, value in volumes.items()
        },
        "count_audit": counts,
        "comparison_with_q6_chain": comparison,
        "epistemic_status": (
            "exact arithmetic consequences of reported source counts and formulas; "
            "not a reconstruction or validation of the source geometry"
        ),
    }


if __name__ == "__main__":
    import json
    print(json.dumps(audit(), indent=2, sort_keys=True))
