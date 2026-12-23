#!/usr/bin/env python3
"""Exact GF(2) audit of the factor-swap twist on the archived 36D block.

This computes Hom_G(W, W^S) from the four archived W generator matrices,
where S exchanges the two GL(3,2) factors. It compares the unique invertible
intertwiner with the tensor flip transported through Q6_P.

This does NOT prove that the embedded 36D subspace inside Q is S-stable.
"""
from __future__ import annotations
import json
import re
from pathlib import Path

CHECKER_DIR = Path(__file__).resolve().parent
AUDIT_DIR = CHECKER_DIR.parent
DATA = CHECKER_DIR / "data" / "Q6_REP_001_generators.json"
P_FILE = AUDIT_DIR / "scripts" / "Q6_REP_001_intertwiner_P.g"


def rank_gf2(a):
    m = [row[:] for row in a]
    if not m:
        return 0
    r = 0
    for c in range(len(m[0])):
        pivot = next((i for i in range(r, len(m)) if m[i][c]), None)
        if pivot is None:
            continue
        m[r], m[pivot] = m[pivot], m[r]
        for i in range(len(m)):
            if i != r and m[i][c]:
                for j in range(c, len(m[i])):
                    m[i][j] ^= m[r][j]
        r += 1
        if r == len(m):
            break
    return r


def mm(a, b):
    bt = list(zip(*b))
    return [[sum(x & y for x, y in zip(row, col)) & 1 for col in bt] for row in a]


def identity(n):
    return [[int(i == j) for j in range(n)] for i in range(n)]


def parse_p():
    raw = P_FILE.read_text(encoding="utf-8")
    if not re.search(r"\bQ6_P\s*:=\s*\[", raw) or not re.search(r"\]\s*;;\s*$", raw):
        raise ValueError("not a complete archived Q6_P assignment")
    tokens = re.findall(r"Z\(2\)\s*\^\s*0|0\s*\*\s*Z\(2\)", raw)
    if len(tokens) != 36 * 36:
        raise ValueError(f"expected 1296 entries in Q6_P, found {len(tokens)}")
    bits = [int("^" in token) for token in tokens]
    return [bits[i:i + 36] for i in range(0, len(bits), 36)]


def solve_swap_intertwiner(rho):
    """Solve rho(g) T = T rho(Sg) over GF(2), row-action convention."""
    n, nvars = 36, 36 * 36
    factor_swap = (2, 3, 0, 1)
    pivots = {}
    for g in range(4):
        h = factor_swap[g]
        for i in range(n):
            for j in range(n):
                row = 0
                for a in range(n):
                    if rho[g][i][a]:
                        row ^= 1 << (a * n + j)
                for b in range(n):
                    if rho[h][b][j]:
                        row ^= 1 << (i * n + b)
                while row:
                    pivot = (row & -row).bit_length() - 1
                    if pivot in pivots:
                        row ^= pivots[pivot]
                    else:
                        pivots[pivot] = row
                        break
    free = [c for c in range(nvars) if c not in pivots]
    if len(free) != 1:
        return len(free), []
    vector = 1 << free[0]
    for pivot in range(nvars - 1, -1, -1):
        if pivot in pivots:
            rest = pivots[pivot] ^ (1 << pivot)
            if (rest & vector).bit_count() & 1:
                vector ^= 1 << pivot
    t = [[(vector >> (i * n + j)) & 1 for j in range(n)] for i in range(n)]
    return len(free), t


def tensor_flip(d=6):
    n = d * d
    f = [[0] * n for _ in range(n)]
    for a in range(d):
        for b in range(d):
            f[a * d + b][b * d + a] = 1
    return f


def audit():
    data = json.loads(DATA.read_text(encoding="utf-8"))
    rho = data["rho_W"]
    if len(rho) != 4 or any(len(m) != 36 or any(len(row) != 36 for row in m) for m in rho):
        raise ValueError("rho_W must contain four 36x36 matrices")
    hom_dim, t = solve_swap_intertwiner(rho)
    if not t:
        raise ValueError(f"Hom dimension is {hom_dim}, expected one")
    p, f = parse_p(), tensor_flip()
    return {
        "hom_dimension": hom_dim,
        "intertwiner_rank": rank_gf2(t),
        "square_is_identity": mm(t, t) == identity(36),
        "archived_P_rank": rank_gf2(p),
        "transported_tensor_flip_identity": mm(t, p) == mm(p, f),
        "tensor_flip_minus_identity_rank": rank_gf2(
            [[f[i][j] ^ int(i == j) for j in range(36)] for i in range(36)]
        ),
    }


if __name__ == "__main__":
    result = audit()
    for key, value in result.items():
        print(f"{key}={value}")
    if not (
        result["hom_dimension"] == 1
        and result["intertwiner_rank"] == 36
        and result["square_is_identity"]
        and result["archived_P_rank"] == 36
        and result["transported_tensor_flip_identity"]
        and result["tensor_flip_minus_identity_rank"] == 15
    ):
        raise SystemExit("FAIL: factor-swap intertwiner certificate")
    print("status=PASS_ABSTRACT_W36_SWAP_INTERTWINER")
