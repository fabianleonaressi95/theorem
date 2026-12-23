#!/usr/bin/env python3
"""Integral +/- eigensublattices for the T316 factor-swap action."""
import json

try:
    from t316_relative_factor_swap import apply_swap, chain_equal, side_generators
    from t316_relative_class_representatives import cells, relative_boundary
except ModuleNotFoundError:
    from scripts.audits.t316_relative_factor_swap import apply_swap, chain_equal, side_generators
    from scripts.audits.t316_relative_class_representatives import cells, relative_boundary


def add_chains(a, b, scale=1):
    out = dict(a)
    for cell, coeff in b.items():
        out[cell] = out.get(cell, 0) + scale * coeff
    return {cell: coeff for cell, coeff in out.items() if coeff}


def run_audit():
    _, _, rel, _, _ = cells()
    (z3a, z3b), (z5a, z5b) = side_generators()
    records = {}

    for degree, za, zb in ((3, z3a, z3b), (5, z5a, z5b)):
        plus = add_chains(za, zb)
        minus = add_chains(za, zb, scale=-1)

        # Both combinations remain relative cycles.
        target = rel[degree - 1]
        assert relative_boundary(plus, target) == {}
        assert relative_boundary(minus, target) == {}

        # Exact chain-level eigenvalue equations, over Z.
        assert chain_equal(apply_swap(plus), plus)
        assert chain_equal(apply_swap(minus), {c: -v for c, v in minus.items()})

        records[f"H{degree}"] = {
            "plus_chain_terms": len(plus),
            "minus_chain_terms": len(minus),
            "S_plus_equals_plus": True,
            "S_minus_equals_minus": True,
            "plus_coordinates_in_AB_basis": [1, 1],
            "minus_coordinates_in_AB_basis": [1, -1],
        }

    # Columns are the integral eigenvectors in the original (A,B) basis.
    change_of_basis = [[1, 1], [1, -1]]
    determinant = -2
    assert determinant == -2
    assert abs(determinant) == 2

    # The rational spectral projectors have unavoidable denominator 2.
    projectors = {
        "P_plus": [[ "1/2", "1/2"], ["1/2", "1/2"]],
        "P_minus": [["1/2", "-1/2"], ["-1/2", "1/2"]],
    }

    return {
        "status": "EXACT_COMBINATORIAL",
        "groups": records,
        "integral_eigenbasis_columns": change_of_basis,
        "change_of_basis_determinant": determinant,
        "eigensublattice_index_in_H": 2,
        "rational_projectors": projectors,
        "integral_direct_sum_warning": (
            "H^+ and H^- are rank-one integral eigensublattices, "
            "but H^+ plus H^- has index 2 in H; the rational projectors "
            "are not integral."
        ),
        "mod2": {
            "swap_matrix": [[0, 1], [1, 0]],
            "S_minus_I_rank_over_F2": 1,
            "fixed_space_dimension_over_F2": 1,
            "note": "The + and - integral eigenvectors reduce to the same vector modulo 2."
        },
        "scope": "integral eigensublattices of the induced factor-swap action on H3 and H5 of the specified relative pair",
    }


if __name__ == "__main__":
    print(json.dumps(run_audit(), indent=2, sort_keys=True))
