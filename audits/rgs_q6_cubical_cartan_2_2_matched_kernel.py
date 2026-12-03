"""Cell-local matched 2+2 contraction for the implemented Palatini F-sector.

This is an algebraic assembly cross-check: it contracts the exact
cell-averaged coframe factors with the fully differentiated, four-face
averaged curvature used by the action. It is not an independent proof of a
discrete Stokes theorem and does not implement the other 15 ablation variants.
"""
from __future__ import annotations

import itertools

from audits import rgs_q6_link_cartan_feec as q
from audits import rgs_q6_cartan_analytic_variation as av


def matched_curvature_sector_cell(
        free, base, links=q.LINKS, edge_values=q.EDGE_COFRAMES,
        varied_link=None, X=None):
    """Assemble dF-sector of one action cell with the action's exact conventions."""
    e, _de = av.cell_coframe_and_derivative(
        free, base, links, edge_values, varied_link, X)
    value = 0.0
    contributions = []
    for p in range(4):
        for r in range(p + 1, 4):
            i, j = free[p], free[r]
            k, l = [axis for axis in free if axis not in (i, j)]
            _F, dF = av.cell_face_curvature_and_derivative(
                free, base, k, l, links, varied_link, X)
            orientation = q.epsilon(
                (p, r, free.index(k), free.index(l)))
            term = 0.0
            for a, b, c, d in itertools.permutations(range(4)):
                term += (
                    orientation * q.epsilon((a, b, c, d)) / q.ETA[d]
                    * e[p][a] * e[r][b] * dF[c][d]
                )
            value += term
            contributions.append({
                "coframe_pair": (p, r),
                "curvature_pair": (k, l),
                "orientation": orientation,
                "value": term,
            })
    return {"value": value, "contributions": contributions}


def matched_curvature_sector(
        links=q.LINKS, edge_values=q.EDGE_COFRAMES,
        varied_link=None, X=None, cells=None):
    selected = q.q6_four_cells() if cells is None else tuple(cells)
    per_cell = {
        (tuple(free), base): matched_curvature_sector_cell(
            free, base, links, edge_values, varied_link, X)
        for free, base in selected
    }
    return {
        "value": sum(item["value"] for item in per_cell.values()),
        "cells": per_cell,
    }


def identity_gate(links=q.LINKS, edge_values=q.EDGE_COFRAMES,
                  varied_link=None, X=None, cells=None):
    """Compare independently assembled cell sum with the action's F-sector."""
    selected = q.q6_four_cells() if cells is None else tuple(cells)
    matched = matched_curvature_sector(
        links, edge_values, varied_link, X, selected)
    split = av.action_directional_derivative_split(
        links, edge_values, varied_link, X, cells=selected)
    return {
        "matched_pairing": matched["value"],
        "palatini_curvature_sector": split["curvature_sector"],
        "residual": matched["value"] - split["curvature_sector"],
        "coframe_sector": split["coframe_sector"],
        "total_derivative": split["total"],
        "cells_compared": len(selected),
        "cell_contributions": matched["cells"],
        "status": "assembly identity check only; not an independent cochain-map theorem",
    }


if __name__ == "__main__":
    import json
    cell = ((0, 1, 2, 3), 0)
    result = identity_gate(
        varied_link=(0, 1), X=q.lorentz_sl2_basis()[0],
        cells=(cell,))
    result["cell_contributions"] = {
        str(key): value for key, value in result["cell_contributions"].items()
    }
    print(json.dumps(result, indent=2))
