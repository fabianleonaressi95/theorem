"""Exact obstruction to a positive diagonal metric for the fixed split adjoint.

For the quotient pullback P and the section retraction R, the split-Hodge
construction requires G P = R^T (standard metric on Q3). If G is diagonal
with strictly positive diagonal entries, then row i of this identity reads
g_i P[i,j] = R^T[i,j]. A single pair (i,j) with P[i,j] != 0 and
R^T[i,j] == 0 forces g_i=0, a contradiction.

The script finds such exact integer witnesses in each cochain degree.
"""
from __future__ import annotations

from q6_split_hodge_transfer import pullback_matrix, retraction_matrix, transpose


def diagonal_metric_obstruction(degree: int) -> dict[str, object]:
    p = pullback_matrix(degree)
    rt = transpose(retraction_matrix(degree))
    if p[:2] != rt[:2]:
        raise AssertionError("P and R^T must have matching dimensions")

    witnesses = []
    obstructed_rows = set()
    for (i, j), value in p[2].items():
        if rt[2].get((i, j), 0) == 0:
            witnesses.append({
                "source_cell_index": i,
                "base_cell_index": j,
                "pullback_entry": value,
                "retraction_transpose_entry": 0,
            })
            obstructed_rows.add(i)

    return {
        "degree": degree,
        "source_dimension": p[0],
        "base_dimension": p[1],
        "nonzero_pullback_entries": len(p[2]),
        "diagonal_metric_obstruction_witnesses": len(witnesses),
        "distinct_forced_zero_diagonal_rows": len(obstructed_rows),
        "first_witness": witnesses[0] if witnesses else None,
        "positive_diagonal_metric_with_fixed_adjoint_exists": not witnesses,
    }


def audit_diagonal_metric_obstruction() -> dict[str, object]:
    degrees = {k: diagonal_metric_obstruction(k) for k in range(3)}
    return {
        "degrees": degrees,
        "no_positive_diagonal_metric_in_any_degree": all(
            not result["positive_diagonal_metric_with_fixed_adjoint_exists"]
            for result in degrees.values()
        ),
        "scope": (
            "For the fixed quotient pullback P, fixed section retraction R, "
            "and requirement P*=R; this does not exclude other transfer maps "
            "or non-diagonal positive metrics."
        ),
    }


if __name__ == "__main__":
    from pprint import pprint
    pprint(audit_diagonal_metric_obstruction())
