"""Sector-resolved comparison of the Q6 Palatini derivative with 2+2.

The 2+2 pairing consumes a face bivector cochain and a face curvature-
variation cochain. This audit supplies the latter with the local derivative
of the oriented face-log polynomial, then compares the result with the
curvature sector of the implemented cell action. It intentionally does not
identify the two discretizations.
"""
from __future__ import annotations

from audits import rgs_q6_link_cartan_feec as q
from audits import rgs_q6_cubical_cartan_3cochain as c
from audits import rgs_q6_cubical_cartan_2_2_pairing as p22
from audits import rgs_q6_cartan_analytic_variation as av


def face_log_variation_cochain(links=q.LINKS, varied_link=None, X=None,
                               faces=None):
    """Return local-frame d(Log_80 H_f) as a bivector-valued face cochain.

    The variation is left-trivialized on one canonical link:
        U_e(t) = exp(t X) U_e.
    Face orientation is the same positive coordinate orientation used by
    the cubical 2+2 pairing.
    """
    selected = c.q6_face_indices() if faces is None else tuple(faces)
    result = {}
    for base, i, j in selected:
        face = (base, base | (1 << i),
                base | (1 << i) | (1 << j), base | (1 << j))
        H, dH = av.face_holonomy_and_derivative(
            face, links, varied_key=varied_link, X=X)
        _, dOmega = av.log_series_and_derivative(H, dH)
        result[(base, i, j)] = q.lorentz_generator_from_sl2(dOmega)
    return result


def compare_2_2_to_curvature_sector(
        links=q.LINKS, edge_values=q.EDGE_COFRAMES,
        varied_link=None, X=None, cells=None, faces=None):
    """Compare the 2+2 holonomy-only pairing with the Palatini F-sector.

    B is the repository's cubical Whitney face coframe wedge. deltaF is the
    local-frame derivative of each face's implemented Log_80 holonomy.
    The 2+2 pairing transports deltaF to each cell base using the background
    links. The Palatini curvature sector additionally differentiates the
    cell-base-to-face transports and uses its own four-face cell average.

    The returned gap is diagnostic, not an asserted error bound or theorem.
    """
    selected = q.q6_four_cells() if cells is None else tuple(cells)
    B = c.all_face_wedge_coframes(links, edge_values)
    deltaF = face_log_variation_cochain(
        links, varied_link=varied_link, X=X, faces=faces)
    candidate_2_2 = p22.pairing_2_2(
        B, deltaF, links=links, cells=selected)
    split = av.action_directional_derivative_split(
        links, edge_values, varied_link=varied_link, X=X, cells=selected)
    return {
        "pairing_2_2_holonomy_only": candidate_2_2,
        "palatini_curvature_sector": split["curvature_sector"],
        "curvature_sector_gap": (
            split["curvature_sector"] - candidate_2_2),
        "palatini_coframe_transport_sector": split["coframe_sector"],
        "palatini_total_link_derivative": split["total"],
        "cells_compared": len(selected),
        "interpretation": (
            "diagnostic comparison only: 2+2 uses Whitney face B and one "
            "complementary upper-face dLog; Palatini uses averaged cell "
            "coframes/curvatures and differentiates base transports"
        ),
    }


if __name__ == "__main__":
    import json
    key = (0, 1)
    result = compare_2_2_to_curvature_sector(
        varied_link=key, X=q.lorentz_sl2_basis()[0])
    print(json.dumps(result, indent=2))
