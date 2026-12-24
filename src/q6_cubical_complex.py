"""Complete 3-skeleton cubical complex Q6^(3) and exact Hodge/symmetry operators.

Reuses the canonical cell enumerations from:
- ``src.q6_sheaf_vision.q6_edges`` (192 canonical edges u < v)
- ``src.q6_sheaf_vision.q6_squares`` (240 canonical squares (b, b|i, b|i|j, b|j), i < j)
- ``src.q6_cubical_bianchi.q6_cubes`` (160 elementary 3-cubes (b, (a, b1, c)), a < b1 < c)

Explicitly distinguishes the 2-skeleton Q6^(2) (Betti numbers 1, 0, 111)
from the 3-skeleton Q6^(3) (Betti numbers 1, 0, 0, 49).
"""
from __future__ import annotations

from typing import Sequence
import numpy as np
import sympy as sp

from src.q6_sheaf_vision import q6_edges, q6_squares
from src.q6_cubical_bianchi import q6_cubes


def q6_cell_counts() -> dict[str, int]:
    """Exact f-vector of Q6 through dimension 3."""
    return {
        "vertices": 64,
        "edges": len(q6_edges()),
        "squares": len(q6_squares()),
        "cubes": len(q6_cubes()),
    }


def cubical_coboundaries_exact() -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Return exact integer matrices D0 (192x64), D1 (240x192), D2 (160x240).

    Conventions:
    - D0: (D0 f)(u, v) = f(v) - f(u) for canonical edge u < v.
    - D1: for square (v0, v1, v2, v3) with i < j,
          (D1 w)(f) = w(v0,v1) + w(v1,v2) - w(v3,v2) - w(v0,v3).
    - D2: for 3-cube (base, (a, b, c)) with a < b < c,
          (D2 eta)(cube) = (F_{0,1} - F_{0,0}) - (F_{1,1} - F_{1,0}) + (F_{2,1} - F_{2,0}),
          where F_{k,eps} is the opposite-pair square with axis_k fixed to eps.
    """
    edges = q6_edges()
    edge_idx = {(u, v): idx for idx, (u, v, _) in enumerate(edges)}
    squares = q6_squares()
    square_idx = {sq: idx for idx, sq in enumerate(squares)}
    cubes = q6_cubes()

    d0 = np.zeros((len(edges), 64), dtype=np.int64)
    for ei, (u, v, _) in enumerate(edges):
        d0[ei, u] = -1
        d0[ei, v] = 1

    d1 = np.zeros((len(squares), len(edges)), dtype=np.int64)
    for fi, (v0, v1, v2, v3) in enumerate(squares):
        d1[fi, edge_idx[(v0, v1)]] += 1
        d1[fi, edge_idx[(v1, v2)]] += 1
        d1[fi, edge_idx[(v3, v2)]] -= 1
        d1[fi, edge_idx[(v0, v3)]] -= 1

    def _square_tuple(base: int, i: int, j: int) -> tuple[int, int, int, int]:
        return (base, base | (1 << i), base | (1 << i) | (1 << j), base | (1 << j))

    d2 = np.zeros((len(cubes), len(squares)), dtype=np.int64)
    for ci, (base, (a, b, c)) in enumerate(cubes):
        # k = 0: fixed axis a, square axes (b, c)
        d2[ci, square_idx[_square_tuple(base | (1 << a), b, c)]] += 1
        d2[ci, square_idx[_square_tuple(base, b, c)]] -= 1
        # k = 1: fixed axis b, square axes (a, c)
        d2[ci, square_idx[_square_tuple(base | (1 << b), a, c)]] -= 1
        d2[ci, square_idx[_square_tuple(base, a, c)]] += 1
        # k = 2: fixed axis c, square axes (a, b)
        d2[ci, square_idx[_square_tuple(base | (1 << c), a, b)]] += 1
        d2[ci, square_idx[_square_tuple(base, a, b)]] -= 1

    return d0, d1, d2


def exact_ranks_and_betti() -> dict[str, object]:
    """Compute exact rational ranks of D0, D1, D2 and Betti numbers of Q6^(2) and Q6^(3)."""
    d0, d1, d2 = cubical_coboundaries_exact()
    r0 = int(sp.Matrix(d0.tolist()).rank())
    r1 = int(sp.Matrix(d1.tolist()).rank())
    r2 = int(sp.Matrix(d2.tolist()).rank())
    return {
        "ranks_over_Q": {"D0": r0, "D1": r1, "D2": r2},
        "cochain_identities": {
            "D1_D0_zero": bool(np.array_equal(d1 @ d0, np.zeros((240, 64), dtype=np.int64))),
            "D2_D1_zero": bool(np.array_equal(d2 @ d1, np.zeros((160, 192), dtype=np.int64))),
        },
        "betti_Q6_2_skeleton": {
            "b0": 64 - r0,
            "b1": 192 - r0 - r1,
            "b2": 240 - r1,
        },
        "betti_Q6_3_skeleton": {
            "b0": 64 - r0,
            "b1": 192 - r0 - r1,
            "b2": 240 - r1 - r2,
            "b3": 160 - r2,
        },
    }


def hodge_laplacians(include_3_cells: bool = True) -> dict[int, np.ndarray]:
    """Return exact integer Hodge Laplacians L_0, L_1, L_2 (and L_3 if include_3_cells)."""
    d0, d1, d2 = cubical_coboundaries_exact()
    l0 = d0.T @ d0
    l1 = d0 @ d0.T + d1.T @ d1
    if include_3_cells:
        l2 = d1 @ d1.T + d2.T @ d2
        l3 = d2 @ d2.T
        return {0: l0, 1: l1, 2: l2, 3: l3}
    l2 = d1 @ d1.T
    return {0: l0, 1: l1, 2: l2}


def hodge_decompose(
    degree: int,
    cochain: np.ndarray,
    include_3_cells: bool = True,
) -> dict[str, np.ndarray]:
    """Orthogonal Hodge decomposition x = exact + coexact + harmonic in C^k(Q6).

    exact   = d_{k-1} alpha   in im(d_{k-1})
    coexact = d_k^T beta      in im(d_k^T)
    harmonic                  in ker(L_k) = ker(d_{k-1}^T) cap ker(d_k)
    """
    d0, d1, d2 = (m.astype(float) for m in cubical_coboundaries_exact())
    x = np.asarray(cochain, dtype=float)
    if degree == 0:
        if x.shape != (64,):
            raise ValueError("degree-0 cochain must have shape (64,)")
        exact = np.zeros_like(x)
        beta, *_ = np.linalg.lstsq(d0.T, x, rcond=None)
        coexact = d0.T @ beta
        harmonic = x - coexact
    elif degree == 1:
        if x.shape != (192,):
            raise ValueError("degree-1 cochain must have shape (192,)")
        alpha, *_ = np.linalg.lstsq(d0, x, rcond=None)
        exact = d0 @ alpha
        beta, *_ = np.linalg.lstsq(d1.T, x, rcond=None)
        coexact = d1.T @ beta
        harmonic = x - exact - coexact
    elif degree == 2:
        if x.shape != (240,):
            raise ValueError("degree-2 cochain must have shape (240,)")
        alpha, *_ = np.linalg.lstsq(d1, x, rcond=None)
        exact = d1 @ alpha
        if include_3_cells:
            beta, *_ = np.linalg.lstsq(d2.T, x, rcond=None)
            coexact = d2.T @ beta
        else:
            coexact = np.zeros_like(x)
        harmonic = x - exact - coexact
    elif degree == 3:
        if not include_3_cells:
            raise ValueError("degree 3 requires include_3_cells=True")
        if x.shape != (160,):
            raise ValueError("degree-3 cochain must have shape (160,)")
        alpha, *_ = np.linalg.lstsq(d2, x, rcond=None)
        exact = d2 @ alpha
        coexact = np.zeros_like(x)
        harmonic = x - exact
    else:
        raise ValueError("degree must be in {0, 1, 2, 3}")

    return {"exact": exact, "coexact": coexact, "harmonic": harmonic}


def b6_cell_actions(
    permutation: Sequence[int],
    flips: Sequence[int] = (0, 0, 0, 0, 0, 0),
) -> tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray]:
    """Exact signed cochain action matrices (P0, P1, P2, P3) for g in B6 = (Z2)^6 rtimes S6.

    Vertex map: (g . v)_{perm[a]} = v_a XOR flips[a].
    Wait: we apply permutation first, then bit-flip on the target axes, or
    equivalently flips[a] in {0,1} specifies whether axis a is flipped before/after.
    Specifically: bit_new[perm[a]] = bit[a] ^ flips[a], so the induced orientation
    sign along axis a is (-1)^{flips[a]}, and permutation sign on (i,j) or (a,b,c)
    is the sign of sorting the target axes.
    """
    perm = tuple(permutation)
    fl = tuple(int(f) & 1 for f in flips)
    if sorted(perm) != list(range(6)) or len(fl) != 6:
        raise ValueError("permutation must be in S6 and flips must have length 6")

    def act_vertex(v: int) -> int:
        out = 0
        for a in range(6):
            bit = ((v >> a) & 1) ^ fl[a]
            if bit:
                out |= 1 << perm[a]
        return out

    def axis_sign(a: int) -> int:
        return -1 if fl[a] else 1

    def perm_sign(seq: Sequence[int]) -> int:
        inv = 0
        for i in range(len(seq)):
            for j in range(i + 1, len(seq)):
                if seq[i] > seq[j]:
                    inv += 1
        return -1 if (inv % 2) else 1

    edges = q6_edges()
    edge_idx = {(u, v): idx for idx, (u, v, _) in enumerate(edges)}
    squares = q6_squares()
    square_idx = {sq: idx for idx, sq in enumerate(squares)}
    cubes = q6_cubes()
    cube_idx = {cb: idx for idx, cb in enumerate(cubes)}

    p0 = np.zeros((64, 64), dtype=np.int64)
    for v in range(64):
        p0[act_vertex(v), v] = 1

    p1 = np.zeros((192, 192), dtype=np.int64)
    for ei, (u, v, axis) in enumerate(edges):
        gu, gv = act_vertex(u), act_vertex(v)
        lo, hi = (gu, gv) if gu < gv else (gv, gu)
        p1[edge_idx[(lo, hi)], ei] = axis_sign(axis)

    p2 = np.zeros((240, 240), dtype=np.int64)
    for fi, (v0, v1, v2, v3) in enumerate(squares):
        # Extract base and axes i < j
        diff1 = v0 ^ v1
        diff2 = v0 ^ v3
        i = next(a for a in range(6) if (diff1 >> a) & 1)
        j = next(a for a in range(6) if (diff2 >> a) & 1)
        gv_all = [act_vertex(v) for v in (v0, v1, v2, v3)]
        g_base = min(gv_all)
        gi, gj = perm[i], perm[j]
        a_lo, a_hi = (gi, gj) if gi < gj else (gj, gi)
        target_sq = (
            g_base,
            g_base | (1 << a_lo),
            g_base | (1 << a_lo) | (1 << a_hi),
            g_base | (1 << a_hi),
        )
        sign = axis_sign(i) * axis_sign(j) * perm_sign((gi, gj))
        p2[square_idx[target_sq], fi] = sign

    p3 = np.zeros((160, 160), dtype=np.int64)
    for ci, (base, (a, b, c)) in enumerate(cubes):
        # Lower vertex of image cube is min over the 8 image vertices
        corners = [
            base
            | (e0 << a)
            | (e1 << b)
            | (e2 << c)
            for e0 in (0, 1)
            for e1 in (0, 1)
            for e2 in (0, 1)
        ]
        g_base = min(act_vertex(v) for v in corners)
        ga, gb, gc = perm[a], perm[b], perm[c]
        target_axes = tuple(sorted((ga, gb, gc)))
        sign = axis_sign(a) * axis_sign(b) * axis_sign(c) * perm_sign((ga, gb, gc))
        p3[cube_idx[(g_base, target_axes)], ci] = sign

    return p0, p1, p2, p3
