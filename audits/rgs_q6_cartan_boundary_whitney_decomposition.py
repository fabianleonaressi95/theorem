"""Independent cubical weak-form and boundary-chain audit for Q6 Palatini.

The script computes three objects independently:
  (i) the exact analytic link derivative of the implemented action;
  (ii) the Whitney volume pairing <D_A(E wedge_h E), delta A>;
  (iii) the boundary pairing <E wedge_h E, delta A> on the actual
       boundary chain of the 60 positively oriented coordinate 4-cubes.

It deliberately reports the remaining quadrature/assembly discrepancy rather
than defining that discrepancy to be zero. No continuum identity is presumed.
"""
from __future__ import annotations

import itertools
import json
from collections import Counter

from audits import rgs_q6_link_cartan_feec as q
from audits import rgs_q6_cartan_analytic_variation as av
from audits import rgs_q6_cubical_cartan_3cochain as c


def boundary_coefficients():
    """Exact cubical boundary coefficients of the selected 4-chain."""
    out = Counter()
    for free, base in q.q6_four_cells():
        for r, normal in enumerate(free):
            tangent = tuple(axis for axis in free if axis != normal)
            sign = (-1) ** r
            for side in (0, 1):
                face_base = base | ((1 << normal) if side else 0)
                out[(face_base, tangent)] += sign * (1 if side else -1)
    return dict(out)


def expected_boundary_coefficient(base, axes):
    """Closed formula: sum over the three fixed axes of each incident 4-cube."""
    fixed = tuple(i for i in range(6) if i not in axes)
    value = 0
    for normal in fixed:
        side = 1 if base & (1 << normal) else 0
        value += (-1) ** sum(axis < normal for axis in axes) * (2 * side - 1)
    return value


def epsilon_pair(B, X):
    """The same internal epsilon/eta contraction used in the action."""
    total = 0.0
    for a, b, d0, d1 in itertools.permutations(range(4)):
        total += (q.epsilon((a, b, d0, d1)) * B[a][b]
                  * X[d0][d1] / q.ETA[d1])
    # The stored face cochain is the raw antisymmetric wedge A^[a B^b]
    # (without 1/2). The implemented action sums only p<q and contracts
    # e_p^a e_q^b, so the matching bivector pairing carries this 1/2.
    return 0.5 * total


def path_to_vertex(base, target, axes, links):
    path = [base]
    current = base
    for axis in axes:
        if target & (1 << axis):
            current |= 1 << axis
            path.append(current)
    if current != target:
        raise ValueError("target is not in the cubical cell")
    return q.path_transport(path, links)


def transported_generator(base, edge_start, axes, links, X):
    P = path_to_vertex(base, edge_start, axes, links)
    Pinv = q.inv(P)
    return q.mm(q.mm(P, X), Pinv)


def bulk_whitney_pairing(links, db_data, varied_key, X):
    """4D Whitney integral of D_A B_h wedge delta A, over all 60 cubes."""
    total = 0.0
    for free, base in q.q6_four_cells():
        for r, normal in enumerate(free):
            tangent = tuple(axis for axis in free if axis != normal)
            orientation = (-1) ** (3 - r)
            transverse = tuple(axis for axis in free if axis != normal)
            for side in (0, 1):
                face_base = base | ((1 << normal) if side else 0)
                B = db_data[(face_base, tangent)]
                if side:
                    Pface = path_to_vertex(base, face_base, free, links)
                    B = c.transport_bivector(Pface, B)
                for bits in itertools.product((0, 1), repeat=3):
                    start = base | sum(bit << axis
                                       for bit, axis in zip(bits, transverse))
                    key = q.edge_key(start, start | (1 << normal))[:2]
                    if key != varied_key:
                        continue
                    A = transported_generator(base, start, free, links, X)
                    total += orientation * (1.0 / 16.0) * epsilon_pair(B, q.lorentz_generator_from_sl2(A))
    return total


def boundary_whitney_pairing(links, face_data, coeffs, varied_key, X):
    """3D boundary integral of B_h wedge delta A on the actual boundary chain."""
    total = 0.0
    for (base, axes), incidence in coeffs.items():
        if incidence == 0:
            continue
        for r, normal in enumerate(axes):
            tangent = tuple(axis for axis in axes if axis != normal)
            orientation = (-1) ** (2 - r)
            transverse = tangent
            for side in (0, 1):
                face_base = base | ((1 << normal) if side else 0)
                B = face_data[(face_base, tangent[0], tangent[1])]
                if side:
                    Pface = path_to_vertex(base, face_base, axes, links)
                    B = c.transport_bivector(Pface, B)
                for bits in itertools.product((0, 1), repeat=2):
                    start = base | sum(bit << axis
                                       for bit, axis in zip(bits, transverse))
                    key = q.edge_key(start, start | (1 << normal))[:2]
                    if key != varied_key:
                        continue
                    A = transported_generator(base, start, axes, links, X)
                    total += (incidence * orientation / 8.0
                              * epsilon_pair(B, q.lorentz_generator_from_sl2(A)))
    return total


def audit_background(links, label, max_links=None, generator_indices=None):
    face_data = c.all_face_wedge_coframes(links, q.EDGE_COFRAMES)
    db_data = c.all_covariant_three_cell_residuals(links, q.EDGE_COFRAMES)
    coeffs = boundary_coefficients()
    edges = q.q6_edges()
    if max_links is not None:
        edges = edges[:max_links]
    basis = q.lorentz_sl2_basis()
    if generator_indices is None:
        generator_indices = range(len(basis))
    rows = []
    for u, v, _direction in edges:
        key = (u, v)
        for gi in generator_indices:
            X = basis[gi]
            split = av.action_directional_derivative_split(
                links, q.EDGE_COFRAMES, varied_link=key, X=X)
            bulk = bulk_whitney_pairing(links, db_data, key, X)
            boundary = boundary_whitney_pairing(
                links, face_data, coeffs, key, X)
            # Fixed continuum sign: delta S = boundary - integral(D_A B wedge delta A).
            predicted_without_quadrature = boundary - bulk
            discrepancy = split["total"] - predicted_without_quadrature
            rows.append({
                "edge": [u, v],
                "generator": gi,
                "action_total": split["total"],
                "action_coframe_sector": split["coframe_sector"],
                "action_curvature_sector": split["curvature_sector"],
                "boundary_pairing": boundary,
                "bulk_DA_B_pairing": bulk,
                "boundary_minus_bulk": predicted_without_quadrature,
                "unexplained_quadrature_assembly_difference": discrepancy,
            })
    discrepancies = [abs(row["unexplained_quadrature_assembly_difference"])
                     for row in rows]
    return {
        "background": label,
        "links_tested": len(edges),
        "directions_tested": len(rows),
        "three_cells": len(db_data),
        "square_faces": len(face_data),
        "four_cubes": len(q.q6_four_cells()),
        "boundary_incidence_distribution": {
            str(k): v for k, v in sorted(Counter(coeffs.values()).items())
        },
        "max_abs_unexplained_quadrature_assembly_difference":
            max(discrepancies, default=0.0),
        "mean_abs_unexplained_quadrature_assembly_difference":
            sum(discrepancies) / len(discrepancies) if discrepancies else 0.0,
        "rows": rows,
        "status": "COMPUTED_DECOMPOSITION_NOT_AN_IDENTIFICATION_THEOREM",
    }


def run(max_links=None, generator_indices=None):
    flat = {(u, v): q.I2 for u, v, _ in q.q6_edges()}
    return {
        "boundary_incidence_formula_matches_enumeration": all(
            boundary_coefficients()[key] == expected_boundary_coefficient(*key)
            for key in boundary_coefficients()
        ),
        "flat": audit_background(flat, "flat_identity", max_links, generator_indices),
        "nonflat": audit_background(q.LINKS, "existing_nonflat", max_links, generator_indices),
        "conventions": {
            "bulk_sign": -1,
            "boundary_sign": 1,
            "bulk_whitney_weight": "1/16",
            "boundary_whitney_weight": "1/8",
            "logarithm": "80-term polynomial; exact derivative of implemented polynomial",
            "quadrature_difference": "reported as a measured discrepancy; not fitted or set to zero",
        },
    }


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-links", type=int, default=None,
                        help="debug subset; omit for all 192 links")
    parser.add_argument("--generator-indices", type=int, nargs="*", default=None,
                        help="optional subset of the six real generator indices")
    args = parser.parse_args()
    print(json.dumps(run(args.max_links, args.generator_indices), indent=2))
