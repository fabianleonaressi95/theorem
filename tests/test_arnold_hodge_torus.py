#!/usr/bin/env python3
"""Tests for Arnold cubical Hodge star on the closed torus T^n."""
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from scripts.arnold_hodge_torus import (
    check_leibniz_M, check_stokes, coboundary_t, cup_fundamental,
    orientation_signs, torus_cells,
)


def _setup(n):
    cells = torus_cells(n)
    eps = orientation_signs(cells)
    return cells, eps


@pytest.mark.parametrize("n", [2, 3])
def test_torus_stokes(n):
    cells, eps = _setup(n)
    assert check_stokes(cells, eps, n) < 1e-12


@pytest.mark.parametrize("n", [2, 3])
def test_torus_lemma_pairing(n):
    """Lemma 3.3.2 in pairing form on closed T^n (all p)."""
    cells, eps = _setup(n)
    for p in range(n):
        assert check_leibniz_M(cells, eps, n, p, seed=p) < 1e-12


def test_cube_boundary_obstruction():
    """On the single cube (dM != 0) the lemma pairing residual equals
    the boundary term (d(alpha cup beta))[M] — documented obstruction."""
    from scripts.arnold_cubical_cup_product import (
        coboundary, cube_complex, cup_cochain,
    )
    from scripts.arnold_hodge_star_cubical import star_apply
    import numpy as np
    n, p = 2, 0
    cells = cube_complex(n)
    rng = np.random.default_rng(1)
    alpha = {c: float(rng.normal()) for c in cells[p]}
    beta = {c: float(rng.normal()) for c in cells[n - p - 1]}
    lhs = star_apply(coboundary(alpha, cells, p), n, p + 1)
    s = star_apply(alpha, n, p)
    db = coboundary(beta, cells, n - p - 1)
    rhs_sign = (-1) ** (p + 1)
    ab = cup_cochain(alpha, beta, cells, p, n - p - 1)
    dab = coboundary(ab, cells, n - 1)
    boundary_term = sum(dab.get(t, 0.0) for t in cells[n])
    # <star da, b> - (-1)^{p+1} <star a, db> = (d(a cup b))[M]
    lhs_pair = sum(lhs.get(c, 0.0) * beta.get(c, 0.0)
                   for c in cells[n - p - 1])
    star_a_db = sum(s.get(c, 0.0) * db.get(c, 0.0) for c in cells[n - p])
    assert abs(lhs_pair - rhs_sign * star_a_db - boundary_term) < 1e-10


def test_t6_betti_poincare():
    """Betti numbers of T^6 equal binomial coefficients (slow)."""
    import numpy as np
    n = 6
    cells = torus_cells(n)
    ranks = []
    for p in range(n):
        tgt, src = cells[p + 1], cells[p]
        tidx = {c: i for i, c in enumerate(tgt)}
        D = np.zeros((len(tgt), len(src)))
        for j, c in enumerate(src):
            for t, v in coboundary_t({c: 1.0}, cells, p).items():
                D[tidx[t], j] = v
        ranks.append(int(np.linalg.matrix_rank(D, tol=1e-9)))
    dims = [len(cells[p]) for p in range(n + 1)]
    betti = [dims[p] - (ranks[p - 1] if p else 0)
             - (ranks[p] if p < n else 0) for p in range(n + 1)]
    import math
    assert betti == [math.comb(6, k) for k in range(7)]
