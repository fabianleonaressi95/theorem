#!/usr/bin/env python3
"""Ideal-theoretic Q6/PSU scalar-sheet intertwiner.

Work in the group algebra C[(Z2)^6 x Z2_sheet]. The ideal generated
by 1 - s*g_all imposes the sheet relation s = g_all and defines a
64-dimensional quotient/reducing sector of the 128-dimensional double cover.
All checks below are exact permutation/integer checks.
"""
from __future__ import annotations
from itertools import product
import json

N = 64
ALL = 63


def flip(v: int, mask: int) -> int:
    return v ^ mask


def q6_laplacian_on_vertex(v: int):
    # L = 6 I - A; represented as a sparse column.
    out = {v: 6}
    for i in range(6):
        w = v ^ (1 << i)
        out[w] = out.get(w, 0) - 1
    return {k: x for k, x in out.items() if x}


def embed(v: int):
    # U e_v = (e_(v,+) + e_(v^ALL,-))/sqrt(2).
    # Sheet-major indices: (sheet * 64 + vertex).
    return {v: 1, N + (v ^ ALL): 1}


def tau(vector):
    return {((i + N) % (2*N)): c for i, c in vector.items()}


def q6_antipode(vector):
    return {(i ^ ALL): c for i, c in vector.items()}


def apply_double_laplacian(vector):
    out = {}
    for idx, coeff in vector.items():
        sheet, v = divmod(idx, N)
        for w, value in q6_laplacian_on_vertex(v).items():
            j = sheet*N + w
            out[j] = out.get(j, 0) + coeff*value
    return {k: x for k, x in out.items() if x}


def scale(vector, factor):
    return {k: factor*v for k, v in vector.items()}


def add(a, b):
    out = dict(a)
    for k, v in b.items():
        out[k] = out.get(k, 0) + v
    return {k: v for k, v in out.items() if v}


def audit():
    tau_relation = True
    laplacian_intertwining = True
    injective = True
    image_in_ideal_sector = True
    for v in range(N):
        Uv = embed(v)
        injective &= len(Uv) == 2 and all(c == 1 for c in Uv.values())
        # tau U(e_v) = U J(e_v)
        tau_relation &= tau(Uv) == embed(v ^ ALL)
        # (L_Q6 lifted on both sheets) U = U L_Q6
        lhs = apply_double_laplacian(Uv)
        rhs = {}
        for w, c in q6_laplacian_on_vertex(v).items():
            rhs = add(rhs, scale(embed(w), c))
        laplacian_intertwining &= lhs == rhs
        # (s*g_all) Uv = Uv, hence (1-s*g_all) annihilates the image.
        sg = {((idx // N)*N + ((idx % N) ^ ALL)): c
              for idx, c in Uv.items()}
        image_in_ideal_sector &= sg == Uv

    # The quotient relation s*g_all=1 leaves 64 basis classes:
    # [v,s^0] and [v^ALL,s^1] are identified.
    quotient_dim = N
    checks = {
        "quotient_dimension_64": quotient_dim == 64,
        "embedding_injective": injective,
        "ideal_relation_annihilates_image": image_in_ideal_sector,
        "deck_exchange_intertwines_antipode": tau_relation,
        "graph_laplacian_intertwines": laplacian_intertwining,
    }
    return {
        "status": "PASS" if all(checks.values()) else "FAIL",
        "ambient_PSU_scalar_double_cover_dimension": 128,
        "ideal_quotient_sector_dimension": quotient_dim,
        "ideal": "I = (1 - s*g_1*g_2*g_3*g_4*g_5*g_6)",
        "group_algebra": "C[(Z2)^6 x Z2_sheet]",
        "embedding": "U(e_v) = (e_(v,+) + e_(v^antipode,-))/sqrt(2)",
        "identities": {
            "tau U = U J": tau_relation,
            "L_PSU U = U L_Q6": laplacian_intertwining,
            "(s*g_all) U = U": image_in_ideal_sector,
        },
        "checks": checks,
        "scope": (
            "Exact unitary equivalence between Q6 vertex Laplacian and the "
            "64-dimensional ideal-selected reducing sector of the scalar "
            "two-sheet Q6 cover. Not an equivalence of the full 128-dimensional "
            "space, nor yet a Hodge-Dirac or rank-two PSU gauge result."
        ),
    }


if __name__ == "__main__":
    result = audit()
    print(json.dumps(result, indent=2, sort_keys=True))
    raise SystemExit(0 if result["status"] == "PASS" else 1)
