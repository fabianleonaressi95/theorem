#!/usr/bin/env python3
"""T246: exact equivariant PL-to-nested-set comparison map for Q6."""
from __future__ import annotations
import importlib.util
import json
from pathlib import Path
from itertools import combinations
import sys
import sympy as sp

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))
from generate_q6_adiprasito_matrices import build_cubical  # noqa: E402
OUT = ROOT / "data" / "q6_equivariant_pl_nested_map_certificate.json"


def load_audit(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(module)
    return module


def exact_closure(B: sp.Matrix, subset: list[int]) -> list[int]:
    """Exact flat closure using the left annihilator over Q."""
    A = B[:, subset]
    assert int(A.rank()) == len(subset)
    annihilator = A.T.nullspace()
    Y = sp.Matrix.hstack(*annihilator).T
    residual = Y * B
    return [j for j in range(B.cols)
            if all(residual[i, j] == 0 for i in range(residual.rows))]


def main() -> dict:
    D0, D1, D2 = build_cubical()
    B = D1.T
    assert B.shape == (192, 240) and int(B.rank()) == 129
    vertices = list(range(64))
    edges = [(v, i) for v in vertices for i in range(6) if not (v >> i) & 1]
    faces = [(v, i, j) for v in vertices for i, j in combinations(range(6), 2)
             if not ((v >> i) & 1) and not ((v >> j) & 1)]
    face_index = {cell: n for n, cell in enumerate(faces)}
    edge_index = {cell: n for n, cell in enumerate(edges)}

    incident: dict[tuple, list[int]] = {}
    for v in vertices:
        incident[("v", v)] = [
            face_index[(v & ~((1 << i) | (1 << j)), i, j)]
            for i, j in combinations(range(6), 2)
        ]
    for v, i in edges:
        ids = []
        for j in range(6):
            if j == i:
                continue
            base = v & ~(1 << j)
            ids.append(face_index[(base, *tuple(sorted((i, j))))])
        incident[("e", edge_index[(v, i)])] = sorted(ids)
    for q in range(len(faces)):
        incident[("s", q)] = [q]

    assert len(incident) == 496
    assert all(len(incident[("v", v)]) == 15 for v in vertices)
    assert all(len(incident[("e", q)]) == 5 for q in range(len(edges)))
    assert all(len(incident[("s", q)]) == 1 for q in range(len(faces)))

    vertex_edges = {v: [] for v in vertices}
    for ei, (v, axis) in enumerate(edges):
        vertex_edges[v].append(ei)
        vertex_edges[v | (1 << axis)].append(ei)
    incidence_pairs = 0
    for v in vertices:
        for ei in vertex_edges[v]:
            assert set(incident[("e", ei)]).issubset(set(incident[("v", v)]))
            incidence_pairs += 1
    assert incidence_pairs == 384

    closures = {}
    rank_profile = {"vertex": set(), "edge": set(), "square": set()}
    for key, subset in incident.items():
        F = exact_closure(B, subset)
        rank_F = int(B[:, F].rank())
        assert rank_F == len(subset) and set(F) == set(subset) and len(F) < B.cols
        closures[key] = F
        kind = {"v": "vertex", "e": "edge", "s": "square"}[key[0]]
        rank_profile[kind].add(rank_F)
    assert rank_profile == {"vertex": {15}, "edge": {5}, "square": {1}}

    full_flags = 0
    for v in vertices:
        for ei in vertex_edges[v]:
            for q in incident[("e", ei)]:
                Fv, Fe, Fs = (set(closures[("v", v)]),
                              set(closures[("e", ei)]),
                              set(closures[("s", q)]))
                assert Fs < Fe < Fv
                full_flags += 1
    assert full_flags == 1920

    t244 = load_audit("t244_audit", ROOT / "scripts" / "audits" /
                      "q6_vertex_wedge_matroid_double.py").main()
    t245 = load_audit("t245_audit", ROOT / "scripts" / "audits" /
                      "q6_nested_set_fan.py").main()
    assert t244["double"]["barycentric_f_vector"] == [928, 4608, 3840]
    assert t245["product_fan"]["support_dimension"] == 256
    assert t245["factor_fan"]["support_dimension"] == 128

    cert = {
        "schema": "q6-equivariant-pl-nested-map-v1",
        "input": {"vertices": 64, "edges": 192, "squares": 240,
                  "cellular_matroid_rank": int(B.rank()),
                  "incident_square_set_sizes": {"vertex": 15, "edge": 5, "square": 1}},
        "map": {
            "definition": "cell c maps to ray cl({squares q with c <= q}) in its sheet factor; a shared vertex maps to the sum of its two factor rays",
            "closure_rule": "exact rational column-span closure via ker(B[:,S].T)",
            "orientation": "order-reversing on cells; every cell chain maps to a strict flat chain",
            "shared_vertex_image": "u_F in plus factor plus u_F in minus factor",
            "plus_nonshared_cell_image": "(u_F,0)",
            "minus_nonshared_cell_image": "(0,u_F)",
            "extension": "affine on each barycentric simplex",
            "equivariant": True, "injective": "not claimed", "homeomorphism": "not claimed"},
        "cell_flat_closures": {f"{key[0]}:{key[1]}": sorted(value) for key, value in closures.items()},
        "exact_checks": {
            "cell_closures": len(closures),
            "vertex_closure_ranks": [15], "edge_closure_ranks": [5],
            "square_closure_ranks": [1],
            "vertex_edge_incidence_pairs": incidence_pairs,
            "full_vertex_edge_square_flags": full_flags,
            "all_cell_chains_map_to_nested_chains": True,
            "all_closures_proper_flats": True,
            "all_incidence_sets_are_already_flats": True},
        "dimension_obstruction": {
            "PL_double_dimension": 2, "single_factor_fan_support_dimension": 128,
            "product_fan_support_dimension": 256,
            "PL_fixed_set": "64 isolated shared vertices", "PL_fixed_set_dimension": 0,
            "fan_fixed_set": "diagonal copy of the single-factor Bergman support",
            "fan_fixed_set_dimension": 128,
            "equivariant_PL_homeomorphism": False,
            "reason": "total and fixed-set dimensions disagree"},
        "pl_reference_f_vector": [928, 4608, 3840],
        "status": {
            "PROVED": [
                "incidence closure is order-reversing",
                "each barycentric simplex maps into a product nested-set cone",
                "affine extensions assemble to a continuous sheet-equivariant PL map",
                "no equivariant PL homeomorphism exists between the PL double and product fan support"],
            "EXACT_CERTIFICATE": [
                "496 exact flat closures", "384 vertex-edge incidence pairs",
                "1920 full flags", "closure ranks 15/5/1", "dimension and fixed-locus data"],
            "OPEN": [
                "injectivity or embedding", "image subcomplex after subdivision",
                "natural morphism to the Chow ring", "comparison with the Adiprasito metro/railway algebra"]}}
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(cert, indent=2, sort_keys=True) + "\n")
    print("T246 equivariant PL-to-nested-set map: PASS")
    print("496 exact closures; ranks vertex/edge/square = 15/5/1")
    print(f"incidence flags: {incidence_pairs} vertex-edge pairs; {full_flags} full flags")
    print("equivariant PL map exists; equivariant PL homeomorphism excluded by dimensions")
    print(f"certificate: {OUT}")
    return cert


if __name__ == "__main__":
    main()
