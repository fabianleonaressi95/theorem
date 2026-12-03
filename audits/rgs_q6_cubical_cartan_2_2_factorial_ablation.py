"""Controlled 2^4 ablation of the Q6 cubical 2+2 / Palatini F-sector gap.

Factors:
  P: Alexander-Whitney (lower B / upper F) vs symmetric placement
     (mean of lower-B/upper-F and upper-B/lower-F).
  A: one placement-selected complementary face vs all four parallel faces.
  B: Whitney face bivector vs half-antisymmetrized cell-averaged coframes.
  T: frozen base transport vs full derivative of P Omega P^{-1}.

All contractions use the action's orientation, epsilon and 1/eta[d]
conventions. The exact matched corner (AW, 4face, cell, full) is checked
against the implemented Palatini curvature-sector derivative.
"""
from __future__ import annotations

import itertools
import json
import math

from audits import rgs_q6_link_cartan_feec as q
from audits import rgs_q6_cubical_cartan_3cochain as c
from audits import rgs_q6_cartan_analytic_variation as av

PLACEMENTS = ("aw", "symmetric")
SAMPLINGS = ("single", "four_face")
BIVECTORS = ("whitney", "cell")
TRANSPORTS = ("frozen", "full")


def representative_links():
    edges = q.q6_edges()
    result = []
    for direction in range(6):
        other = [b for b in range(6) if b != direction]
        for weight in (0, 1, 2, 5):
            base = sum(1 << b for b in other[:weight])
            key = next((u, v) for u, v, d in edges
                       if d == direction and u == base)
            result.append((key, weight))
    return tuple(result)


def incident_cells(key):
    u, v = key
    direction = (u ^ v).bit_length() - 1
    selected = []
    for axes, base in q.q6_four_cells():
        mask = sum(1 << b for b in axes)
        if direction in axes and (u & ~mask) == base and (v & ~mask) == base:
            selected.append((axes, base))
    return tuple(selected)


def _path_to(base, target, axes):
    path = [base]
    current = base
    for axis in axes:
        if target & (1 << axis):
            current |= 1 << axis
            path.append(current)
    if current != target:
        raise ValueError("target is outside cell")
    return path


def _transported_face_variation(free, base, face_base, i, j, links,
                                varied_link, X, transport_mode, cache=None):
    """Return based dF and metadata for one oriented face."""
    cache_key = (tuple(free), base, face_base, i, j, transport_mode)
    if cache is not None and cache_key in cache:
        return cache[cache_key]
    path = _path_to(base, face_base, free)
    P, dP = av.path_and_derivative(path, links, varied_link, X)
    face = (face_base, face_base | (1 << i),
            face_base | (1 << i) | (1 << j), face_base | (1 << j))
    H, dH = av.face_holonomy_and_derivative(
        face, links, varied_key=varied_link, X=X)
    Omega, dOmega = av.log_series_and_derivative(H, dH)
    Pinv = q.inv(P)
    based_dOmega = q.mm(q.mm(P, dOmega), Pinv)
    if transport_mode == "full":
        dPinv = av.inverse_derivative(P, dP)
        based_dOmega = q.madd(
            q.madd(q.mm(q.mm(dP, Omega), Pinv), based_dOmega),
            q.mm(q.mm(P, Omega), dPinv))
    result = (q.lorentz_generator_from_sl2(based_dOmega), face, P)
    if cache is not None:
        cache[cache_key] = result
    return result


def _face_average(free, base, I, J, links, varied_link, X, transport_mode,
                  cache=None):
    transverse = tuple(I)
    total = [[0.0] * 4 for _ in range(4)]
    keys = []
    for bits in itertools.product((0, 1), repeat=2):
        face_base = base | sum(bit << axis for bit, axis in zip(bits, transverse))
        dF, face, _ = _transported_face_variation(
            free, base, face_base, J[0], J[1], links,
            varied_link, X, transport_mode, cache)
        keys.append((face_base, J[0], J[1]))
        for a in range(4):
            for b in range(4):
                total[a][b] += dF[a][b] / 4.0
    return tuple(tuple(row) for row in total), tuple(keys)


def _single_face(free, base, I, J, placement, links,
                 varied_link, X, transport_mode, cache=None):
    if placement == "aw":
        face_base = base | sum(1 << axis for axis in I)
    else:
        face_base = base
    dF, face, _ = _transported_face_variation(
        free, base, face_base, J[0], J[1], links,
        varied_link, X, transport_mode, cache)
    return dF, ((face_base, J[0], J[1]),)


def _bivector(free, base, p, r, I, placement, mode,
              links, edge_values, e_cell, cache=None):
    cache_key = (tuple(free), base, p, r, placement, mode)
    if cache is not None and cache_key in cache:
        return cache[cache_key]
    if mode == "cell":
        A, B = e_cell[p], e_cell[r]
        result = tuple(tuple(
            0.5 * (A[a] * B[b] - A[b] * B[a])
            for b in range(4)) for a in range(4))
        if cache is not None:
            cache[cache_key] = result
        return result
    if placement == "aw":
        face_base = base
    else:
        # The complementary placement moves the I-face to the upper
        # complementary (J) boundary, not along its own free I axes.
        face_base = base | sum(
            1 << axis for axis in free if axis not in I)
    Bface = c.face_wedge_coframe(
        face_base, I[0], I[1], links, edge_values)
    if face_base != base:
        P = q.path_transport(_path_to(base, face_base, free), links)
        Bface = c.transport_bivector(P, Bface)
    result = tuple(tuple(0.5 * Bface[a][b] for b in range(4))
                   for a in range(4))
    if cache is not None:
        cache[cache_key] = result
    return result


def _contract(B, dF, orientation):
    total = 0.0
    for a, b, cc, d in itertools.permutations(range(4)):
        total += (orientation * q.epsilon((a, b, cc, d))
                  * B[a][b] * dF[cc][d] / q.ETA[d])
    return total


def pairing_cell(free, base, links, edge_values, varied_link, X,
                 placement, sampling, bivector_mode, transport_mode,
                 cache=None, e_cache=None):
    e_key = (tuple(free), base)
    if e_cache is not None and e_key in e_cache:
        e_cell = e_cache[e_key]
    else:
        e_cell, _ = av.cell_coframe_and_derivative(
            free, base, links, edge_values, varied_link, X)
        if e_cache is not None:
            e_cache[e_key] = e_cell
    total = 0.0
    split_records = []
    for p, r in itertools.combinations(range(4), 2):
        I = (free[p], free[r])
        J = tuple(axis for axis in free if axis not in I)
        orientation = q.epsilon(
            (p, r, free.index(J[0]), free.index(J[1])))
        placements = ("aw",) if placement == "aw" else ("aw", "reverse")
        placement_values = []
        for pos in placements:
            B = _bivector(
                free, base, p, r, I, pos, bivector_mode,
                links, edge_values, e_cell, cache)
            if sampling == "single":
                dF, face_keys = _single_face(
                    free, base, I, J, pos, links, varied_link, X,
                    transport_mode, cache)
            else:
                dF, face_keys = _face_average(
                    free, base, I, J, links, varied_link, X,
                    transport_mode, cache)
            value = _contract(B, dF, orientation)
            placement_values.append(value)
            split_records.append({
                "I": I, "J": J, "placement": pos,
                "faces": face_keys, "value": value,
            })
        total += sum(placement_values) / len(placement_values)
    return total, split_records


def evaluate_configuration(links, edge_values, varied_link, X, cells,
                           placement, sampling, bivector_mode,
                           transport_mode, target=None, cache=None,
                           e_cache=None):
    value = 0.0
    cell_records = {}
    for free, base in cells:
        cell_value, splits = pairing_cell(
            free, base, links, edge_values, varied_link, X,
            placement, sampling, bivector_mode, transport_mode,
            cache, e_cache)
        value += cell_value
        cell_records[(tuple(free), base)] = {
            "value": cell_value, "splits": splits,
        }
    if target is None:
        target = av.action_directional_derivative_split(
            links, edge_values, varied_link, X, cells=cells)
    return {
        "pairing": value,
        "palatini_curvature_sector": target["curvature_sector"],
        "residual": target["curvature_sector"] - value,
        "absolute_residual": abs(target["curvature_sector"] - value),
        "coframe_sector": target["coframe_sector"],
        "total_derivative": target["total"],
        "cells_compared": len(cells),
        "cell_records": cell_records,
    }


def run_factorial_matrix(links=q.LINKS, edge_values=q.EDGE_COFRAMES):
    basis = q.lorentz_sl2_basis()
    configurations = list(itertools.product(
        PLACEMENTS, SAMPLINGS, BIVECTORS, TRANSPORTS))
    records = []
    for key, weight in representative_links():
        cells = incident_cells(key)
        if len(cells) != 10:
            raise AssertionError(f"{key}: expected 10 incident cells")
        for generator_index, X in enumerate(basis):
            target = av.action_directional_derivative_split(
                links, edge_values, key, X, cells=cells)
            cache, e_cache = {}, {}
            for P, A, B, T in configurations:
                result = evaluate_configuration(
                    links, edge_values, key, X, cells, P, A, B, T,
                    target=target, cache=cache, e_cache=e_cache)
                records.append({
                    "link": key, "hamming_weight": weight,
                    "generator": generator_index,
                    "placement": P, "sampling": A,
                    "bivector": B, "transport": T,
                    **{k: result[k] for k in (
                        "pairing", "palatini_curvature_sector", "residual",
                        "absolute_residual", "coframe_sector",
                        "total_derivative", "cells_compared")},
                })
    summaries = []
    for config in configurations:
        rows = [r for r in records if (
            r["placement"], r["sampling"], r["bivector"], r["transport"]
        ) == config]
        residuals = [r["absolute_residual"] for r in rows]
        summaries.append({
            "placement": config[0], "sampling": config[1],
            "bivector": config[2], "transport": config[3],
            "cases": len(rows),
            "zero_residual_cases": sum(x <= 1e-10 for x in residuals),
            "max_abs_residual": max(residuals, default=0.0),
            "mean_abs_residual": sum(residuals) / max(1, len(residuals)),
        })
    return {
        "cases": len(records), "configurations": len(configurations),
        "links": len(representative_links()), "generators_per_link": len(basis),
        "cells_per_link": 10, "summaries": summaries, "records": records,
        "matched_corner": {
            "placement": "aw", "sampling": "four_face",
            "bivector": "cell", "transport": "full",
            "expected_identity": "equals implemented Palatini curvature-sector derivative",
        },
        "scope": (
            "16 configurations x 144 link-generator cases; fixed non-flat "
            "background; exact directional derivative of the implemented "
            "80-term Log polynomial up to floating-point arithmetic"
        ),
    }


def matched_corner_identity_gate():
    cell = ((0, 1, 2, 3), 0)
    key, X = (0, 1), q.lorentz_sl2_basis()[0]
    result = evaluate_configuration(
        q.LINKS, q.EDGE_COFRAMES, key, X, (cell,),
        "aw", "four_face", "cell", "full")
    return result


if __name__ == "__main__":
    result = run_factorial_matrix()
    # Full per-case records are retained in the returned object for programmatic
    # analysis; CI prints the compact factorial summaries only.
    print(json.dumps({k: v for k, v in result.items() if k != "records"},
                     indent=2))
