"""T357: explicit fibre variables and radius-one cellular boundary on Q6.

The auxiliary variables are the individual source cells, grouped by their
image under Q6 -> Q3. No averaging or fibre collapse is performed.
The audit certifies exact fibre dimensions, d^2=0, and one-step boundary
support. This is a local *resolved* model, not a compressed Hodge
intertwiner or a Q6-to-bipyramid map.
"""
from __future__ import annotations

from collections import Counter
from q6_cubical_chain_map import (
    cubical_cells, cubical_boundary, quotient_cell, push_boundary,
    boundary_of_image,
)

def fibre_decomposition(degree: int):
    """Return target-cell -> tuple of source-cell auxiliary variables."""
    groups = {}
    for cell in cubical_cells(6, degree):
        image, sign = quotient_cell(cell)
        if image is not None:
            groups.setdefault(image, []).append((cell, sign))
    return {key: tuple(value) for key, value in groups.items()}

def boundary_squared_zero(degree: int) -> bool:
    if degree < 2:
        return True
    for cell in cubical_cells(6, degree):
        twice = Counter()
        for face, coefficient in cubical_boundary(cell).items():
            for subface, subcoefficient in cubical_boundary(face).items():
                twice[subface] += coefficient * subcoefficient
        if any(twice.values()):
            return False
    return True

def audit_fibre_resolution() -> dict[str, object]:
    expected = {0: (8, 8), 1: (12, 16), 2: (6, 32)}
    dimensions = {}
    balanced = {}
    for degree, (target_count, fibre_size) in expected.items():
        fibres = fibre_decomposition(degree)
        dimensions[degree] = {
            "target_cells": len(fibres),
            "fibre_sizes": sorted(Counter(map(len, fibres.values())).items()),
            "auxiliary_variables": sum(map(len, fibres.values())),
        }
        balanced[degree] = (
            len(fibres) == target_count
            and set(map(len, fibres.values())) == {fibre_size}
        )

    degenerate = sum(
        quotient_cell(cell)[0] is None for cell in cubical_cells(6, 2)
    )
    boundary_local = all(
        face in cubical_cells(6, degree - 1)
        for degree in (1, 2)
        for cell in cubical_cells(6, degree)
        for face in cubical_boundary(cell)
    )
    chain_map = all(
        push_boundary(cell) == boundary_of_image(cell)
        for degree in (1, 2)
        for cell in cubical_cells(6, degree)
    )
    d_squared = {degree: boundary_squared_zero(degree) for degree in (2,)}
    return {
        "fibre_dimensions": dimensions,
        "uniform_non_degenerate_fibres": balanced,
        "degenerate_square_auxiliary_variables": degenerate,
        "total_degree_two_variables_including_degenerate": 240,
        "boundary_has_radius_one_cell_support": boundary_local,
        "cellular_boundary_squared_zero": d_squared,
        "quotient_is_chain_map": chain_map,
        "all_exact_checks_pass": all(balanced.values())
        and degenerate == 48
        and boundary_local and all(d_squared.values()) and chain_map,
    }

if __name__ == "__main__":
    from pprint import pprint
    pprint(audit_fibre_resolution())
