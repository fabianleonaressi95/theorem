"""Cellwise boundary/bulk/action decomposition for the Q6 Palatini audit.

Each of the 60 positively oriented coordinate 4-cubes is kept separate.
The local boundary term uses that cube's own incidence signs (not the
already-aggregated coefficient of the global boundary chain). Summing the
60 local rows must reproduce the global boundary/bulk/action comparison.
"""
from __future__ import annotations

import itertools
import json

from audits import rgs_q6_link_cartan_feec as q
from audits import rgs_q6_cartan_analytic_variation as av
from audits import rgs_q6_cubical_cartan_3cochain as c
from audits import rgs_q6_cartan_boundary_whitney_decomposition as global_audit


def cell_bulk_pairing(links, db_data, cell, varied_key, X):
    free, base = cell
    total = 0.0
    for r, normal in enumerate(free):
        tangent = tuple(axis for axis in free if axis != normal)
        orientation = (-1) ** (3-r)
        for side in (0, 1):
            face_base = base | ((1 << normal) if side else 0)
            B = db_data[(face_base, tangent)]
            if side:
                Pface = global_audit.path_to_vertex(base, face_base, free, links)
                B = c.transport_bivector(Pface, B)
            transverse = tangent
            for bits in itertools.product((0, 1), repeat=3):
                start = base | sum(bit << axis for bit, axis in zip(bits, transverse))
                key = q.edge_key(start, start | (1 << normal))[:2]
                if key != varied_key:
                    continue
                A = global_audit.transported_generator(base, start, free, links, X)
                total += orientation / 16.0 * global_audit.epsilon_pair(
                    B, q.lorentz_generator_from_sl2(A))
    return total


def cell_boundary_pairing(links, face_data, cell, varied_key, X):
    """Boundary Whitney integral contributed by one oriented 4-cube."""
    free, base = cell
    total = 0.0
    for r, normal in enumerate(free):
        tangent = tuple(axis for axis in free if axis != normal)
        face_axes = tangent
        face_orientation = (-1) ** r
        for side in (0, 1):
            incidence = face_orientation * (1 if side else -1)
            face_base = base | ((1 << normal) if side else 0)
            for s, face_normal in enumerate(face_axes):
                square_axes = tuple(axis for axis in face_axes if axis != face_normal)
                square_orientation = (-1) ** (2-s)
                for face_side in (0, 1):
                    square_base = face_base | ((1 << face_normal) if face_side else 0)
                    B = face_data[(square_base, square_axes[0], square_axes[1])]
                    if face_side:
                        Pface = global_audit.path_to_vertex(
                            face_base, square_base, face_axes, links)
                        B = c.transport_bivector(Pface, B)
                    for bits in itertools.product((0, 1), repeat=2):
                        start = face_base | sum(bit << axis
                                                for bit, axis in zip(bits, square_axes))
                        key = q.edge_key(start, start | (1 << face_normal))[:2]
                        if key != varied_key:
                            continue
                        A = global_audit.transported_generator(
                            face_base, start, face_axes, links, X)
                        total += (incidence * square_orientation / 8.0
                                  * global_audit.epsilon_pair(
                                      B, q.lorentz_generator_from_sl2(A)))
    return total



def curvature_derivative_transport_split(free, base, links, varied_key, X):
    """Split dF into base-path transport and face-holonomy/log derivatives."""
    parts = {}
    for p in range(4):
        for r in range(p + 1, 4):
            i, j = free[p], free[r]
            k, l = [axis for axis in free if axis not in (i, j)]
            transverse = [axis for axis in free if axis not in (k, l)]
            transport_sum = [[0.0] * 4 for _ in range(4)]
            holonomy_sum = [[0.0] * 4 for _ in range(4)]
            for bits in itertools.product((0, 1), repeat=2):
                start = base | sum(bit << axis for bit, axis in zip(bits, transverse))
                face = (start, start | (1 << k),
                        start | (1 << k) | (1 << l), start | (1 << l))
                path = [base]
                current = base
                for axis in free:
                    if start & (1 << axis):
                        current |= 1 << axis
                        path.append(current)
                P, dP = av.path_and_derivative(path, links, varied_key, X)
                H, dH = av.face_holonomy_and_derivative(face, links, varied_key, X)
                Omega, dOmega = av.log_series_and_derivative(H, dH)
                Pinv = q.inv(P)
                dPinv = av.inverse_derivative(P, dP)
                d_based_transport = av.add(
                    av.mul(av.mul(dP, Omega), Pinv),
                    av.mul(av.mul(P, Omega), dPinv))
                d_based_holonomy = av.mul(av.mul(P, dOmega), Pinv)
                Ftransport = q.lorentz_generator_from_sl2(d_based_transport)
                Fholonomy = q.lorentz_generator_from_sl2(d_based_holonomy)
                for a in range(4):
                    for b in range(4):
                        transport_sum[a][b] += Ftransport[a][b] / 4.0
                        holonomy_sum[a][b] += Fholonomy[a][b] / 4.0
            parts[(p, r)] = (
                tuple(tuple(row) for row in transport_sum),
                tuple(tuple(row) for row in holonomy_sum))
    return parts


def cell_action_three_sector_split(links, cell, varied_key, X):
    """Exact action derivative split: coframe transport / curvature transport / log."""
    free, base = cell
    e, de = av.cell_coframe_and_derivative(
        free, base, links, q.EDGE_COFRAMES, varied_key, X)
    dF_parts = curvature_derivative_transport_split(
        free, base, links, varied_key, X)
    coframe_part = 0.0
    curvature_transport_part = 0.0
    curvature_holonomy_part = 0.0
    for p in range(4):
        for r in range(p + 1, 4):
            k, l = [axis for axis in free
                    if axis not in (free[p], free[r])]
            Ftransport, Fholonomy = dF_parts[(p, r)]
            F = q.cell_face_curvature(free, base, k, l, links)
            cell_sign = q.epsilon((p, r, free.index(k), free.index(l)))
            for a, b, c0, d in itertools.permutations(range(4)):
                prefactor = cell_sign * q.epsilon((a, b, c0, d)) / q.ETA[d]
                coframe_part += prefactor * (
                    de[p][a] * e[r][b] * F[c0][d]
                    + e[p][a] * de[r][b] * F[c0][d])
                curvature_transport_part += (
                    prefactor * e[p][a] * e[r][b] * Ftransport[c0][d])
                curvature_holonomy_part += (
                    prefactor * e[p][a] * e[r][b] * Fholonomy[c0][d])
    return {
        "coframe_transport_sector": coframe_part,
        "curvature_base_transport_sector": curvature_transport_part,
        "curvature_holonomy_log_sector": curvature_holonomy_part,
        "total": coframe_part + curvature_transport_part + curvature_holonomy_part,
    }


def incident_four_cells(varied_key):
    """Return only 4-cubes containing the varied positive coordinate edge."""
    u, v = varied_key
    axis = (u ^ v).bit_length() - 1
    return [
        (index, cell) for index, cell in enumerate(q.q6_four_cells())
        if axis in cell[0]
        and (cell[1] & (0b111111 ^ sum(1 << a for a in cell[0])))
            == (u & (0b111111 ^ sum(1 << a for a in cell[0])))
    ]


def decompose_direction(links, label, varied_key, generator_index,
                        face_data=None, db_data=None, include_cells=False,
                        reconcile_global=False):
    """Efficiently audit one link/generator using only its incident 4-cubes."""
    basis = q.lorentz_sl2_basis()
    X = basis[generator_index]
    if face_data is None:
        face_data = c.all_face_wedge_coframes(links, q.EDGE_COFRAMES)
    if db_data is None:
        db_data = c.all_covariant_three_cell_residuals(links, q.EDGE_COFRAMES)
    rows = []
    for index, cell in incident_four_cells(varied_key):
        split = av.action_directional_derivative_split(
            links, q.EDGE_COFRAMES, varied_link=varied_key, X=X, cells=(cell,))
        bulk = cell_bulk_pairing(links, db_data, cell, varied_key, X)
        boundary = cell_boundary_pairing(links, face_data, cell, varied_key, X)
        three_sector = cell_action_three_sector_split(links, cell, varied_key, X)
        rows.append({
            "cell_index": index,
            "free_axes": list(cell[0]),
            "base_vertex": cell[1],
            "action_total": split["total"],
            "action_coframe_sector": split["coframe_sector"],
            "action_curvature_sector": split["curvature_sector"],
            "coframe_transport_sector": three_sector["coframe_transport_sector"],
            "curvature_base_transport_sector": three_sector["curvature_base_transport_sector"],
            "curvature_holonomy_log_sector": three_sector["curvature_holonomy_log_sector"],
            "three_sector_total": three_sector["total"],
            "three_sector_reconciliation_error": three_sector["total"] - split["total"],
            "curvature_sector_reconciliation_error": (
                three_sector["curvature_base_transport_sector"]
                + three_sector["curvature_holonomy_log_sector"]
                - split["curvature_sector"]),
            "boundary_pairing": boundary,
            "bulk_DA_B_pairing": bulk,
            "boundary_minus_bulk": boundary - bulk,
            "cell_discrepancy": split["total"] - (boundary - bulk),
        })
    names = (
        "action_total", "action_coframe_sector", "action_curvature_sector",
        "coframe_transport_sector", "curvature_base_transport_sector",
        "curvature_holonomy_log_sector", "boundary_pairing",
        "bulk_DA_B_pairing", "boundary_minus_bulk", "cell_discrepancy",
        "three_sector_total")
    sums = {name: sum(row[name] for row in rows) for name in names}
    result = {
        "background": label,
        "varied_edge": list(varied_key),
        "generator_index": generator_index,
        "incident_four_cells": len(rows),
        "sums": sums,
        "max_abs_cell_discrepancy": max(
            (abs(row["cell_discrepancy"]) for row in rows), default=0.0),
        "max_abs_three_sector_reconciliation_error": max(
            (abs(row["three_sector_reconciliation_error"]) for row in rows), default=0.0),
        "max_abs_curvature_sector_reconciliation_error": max(
            (abs(row["curvature_sector_reconciliation_error"]) for row in rows), default=0.0),
    }
    if include_cells:
        result["cells"] = rows
    if reconcile_global:
        global_result = global_audit.audit_background(
            links, label, max_links=None, generator_indices=(generator_index,))
        global_row = next(row for row in global_result["rows"]
                          if row["edge"] == list(varied_key))
        result["global_reconciliation_abs_errors"] = {
            "action": abs(sums["action_total"] - global_row["action_total"]),
            "boundary": abs(sums["boundary_pairing"] - global_row["boundary_pairing"]),
            "bulk": abs(sums["bulk_DA_B_pairing"] - global_row["bulk_DA_B_pairing"]),
            "remainder": abs(
                sums["cell_discrepancy"]
                - global_row["unexplained_quadrature_assembly_difference"]),
        }
    return result


def sweep_nonflat(max_links=None, generator_indices=None, edge_indices=None):
    """Run a reproducible link/generator sweep on the existing non-flat field."""
    edges = q.q6_edges()
    if edge_indices is not None:
        edges = [edges[i] for i in edge_indices]
    elif max_links is not None:
        edges = edges[:max_links]
    basis = q.lorentz_sl2_basis()
    if generator_indices is None:
        generator_indices = range(len(basis))
    face_data = c.all_face_wedge_coframes(q.LINKS, q.EDGE_COFRAMES)
    db_data = c.all_covariant_three_cell_residuals(q.LINKS, q.EDGE_COFRAMES)
    rows = []
    for u, v, _direction in edges:
        for gi in generator_indices:
            rows.append(decompose_direction(
                q.LINKS, "existing_nonflat", (u, v), gi,
                face_data=face_data, db_data=db_data))
    residuals = [abs(row["sums"]["cell_discrepancy"]) for row in rows]
    transport = [
        row["sums"]["coframe_transport_sector"]
        + row["sums"]["curvature_base_transport_sector"] for row in rows]
    holonomy_gap = [
        row["sums"]["curvature_holonomy_log_sector"]
        - row["sums"]["boundary_minus_bulk"] for row in rows]
    return {
        "links_tested": len(edges),
        "generators_tested": len(tuple(generator_indices)),
        "directions_tested": len(rows),
        "max_abs_remainder": max(residuals, default=0.0),
        "mean_abs_remainder": sum(residuals) / len(residuals) if residuals else 0.0,
        "max_abs_transport_contribution": max((abs(x) for x in transport), default=0.0),
        "max_abs_holonomy_whitney_gap": max((abs(x) for x in holonomy_gap), default=0.0),
        "rows": rows,
        "status": "STRATIFIED_OR_FULL_NUMERICAL_AUDIT_NOT_A_GENERAL_IDENTITY",
    }


def decompose_background(links, label, varied_key=(0, 1), generator_index=0):
    basis = q.lorentz_sl2_basis()
    X = basis[generator_index]
    face_data = c.all_face_wedge_coframes(links, q.EDGE_COFRAMES)
    db_data = c.all_covariant_three_cell_residuals(links, q.EDGE_COFRAMES)
    rows = []
    for index, cell in enumerate(q.q6_four_cells()):
        split = av.action_directional_derivative_split(
            links, q.EDGE_COFRAMES, varied_link=varied_key, X=X, cells=(cell,))
        bulk = cell_bulk_pairing(links, db_data, cell, varied_key, X)
        boundary = cell_boundary_pairing(links, face_data, cell, varied_key, X)
        boundary_minus_bulk = boundary - bulk
        three_sector = cell_action_three_sector_split(links, cell, varied_key, X)
        rows.append({
            "cell_index": index,
            "free_axes": list(cell[0]),
            "base_vertex": cell[1],
            "action_total": split["total"],
            "action_coframe_sector": split["coframe_sector"],
            "action_curvature_sector": split["curvature_sector"],
            "coframe_transport_sector": three_sector["coframe_transport_sector"],
            "curvature_base_transport_sector": three_sector["curvature_base_transport_sector"],
            "curvature_holonomy_log_sector": three_sector["curvature_holonomy_log_sector"],
            "three_sector_total": three_sector["total"],
            "three_sector_reconciliation_error": three_sector["total"] - split["total"],
            "curvature_sector_reconciliation_error": (
                three_sector["curvature_base_transport_sector"]
                + three_sector["curvature_holonomy_log_sector"]
                - split["curvature_sector"]),
            "boundary_pairing": boundary,
            "bulk_DA_B_pairing": bulk,
            "boundary_minus_bulk": boundary_minus_bulk,
            "cell_discrepancy": split["total"] - boundary_minus_bulk,
        })
    sums = {
        name: sum(row[name] for row in rows)
        for name in ("action_total", "action_coframe_sector",
                     "action_curvature_sector", "boundary_pairing",
                     "bulk_DA_B_pairing", "boundary_minus_bulk",
                     "cell_discrepancy", "coframe_transport_sector",
                     "curvature_base_transport_sector",
                     "curvature_holonomy_log_sector", "three_sector_total")
    }
    # Independent global implementation: compare sums, not a fitted correction.
    global_result = global_audit.audit_background(
        links, label, max_links=1, generator_indices=(generator_index,))
    global_row = global_result["rows"][0]
    checks = {
        "action_sum_matches_global": abs(sums["action_total"]-global_row["action_total"]),
        "boundary_sum_matches_global": abs(sums["boundary_pairing"]-global_row["boundary_pairing"]),
        "bulk_sum_matches_global": abs(sums["bulk_DA_B_pairing"]-global_row["bulk_DA_B_pairing"]),
        "remainder_sum_matches_global": abs(
            sums["cell_discrepancy"]
            - global_row["unexplained_quadrature_assembly_difference"]),
    }
    return {
        "background": label,
        "varied_edge": list(varied_key),
        "generator_index": generator_index,
        "four_cells": len(rows),
        "sums": sums,
        "global_reconciliation_abs_errors": checks,
        "max_abs_cell_discrepancy": max(abs(row["cell_discrepancy"]) for row in rows),
        "top_10_cells_by_abs_discrepancy": sorted(
            rows, key=lambda row: abs(row["cell_discrepancy"]), reverse=True)[:10],
        "cells": rows,
        "status": "CELLWISE_NUMERICAL_DECOMPOSITION_NOT_A_GENERAL_IDENTITY",
    }


def run(varied_key=(0, 1), generator_index=0):
    flat = {(u, v): q.I2 for u, v, _ in q.q6_edges()}
    return {
        "flat": decompose_background(flat, "flat_identity", varied_key, generator_index),
        "nonflat": decompose_background(q.LINKS, "existing_nonflat", varied_key, generator_index),
        "method": {
            "action": "analytic derivative restricted to one 4-cube at a time",
            "bulk": "local 4D Whitney pairing, weight 1/16",
            "boundary": "sum of the six oriented 3-faces of each 4-cube, local incidence +/-1, square pairing weight 1/8",
            "aggregation": "sum all 60 local cell rows and reconcile against independent global implementation",
            "correction_fitted": False,
        },
    }


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("--edge", nargs=2, type=int, default=(0, 1))
    parser.add_argument("--generator-index", type=int, default=0)
    parser.add_argument("--sweep", action="store_true")
    parser.add_argument("--max-links", type=int, default=1)
    parser.add_argument("--generator-indices", type=int, nargs="*", default=[0])
    parser.add_argument("--edge-indices", type=int, nargs="*")
    args = parser.parse_args()
    if args.sweep:
        print(json.dumps(sweep_nonflat(
            max_links=args.max_links,
            generator_indices=args.generator_indices,
            edge_indices=args.edge_indices), indent=2))
    else:
        print(json.dumps(run(tuple(args.edge), args.generator_index), indent=2))
