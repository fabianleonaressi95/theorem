"""Fraction-free exact symmetric inertia over Q via Bareiss congruence.

A positive common denominator converts the input to an integer symmetric
matrix. Symmetric pivoting is used throughout. If every active diagonal is
zero but an off-diagonal entry is nonzero, the unimodular shear
e_i <- e_i + e_j creates the nonzero diagonal 2*a_ij; this avoids a
singular 1x1 pivot without resorting to floating point.

The Bareiss update is (p*S_kl - S_ki*S_il)/p_previous. Every division is
checked to be exact. The effective LDL pivot is p/p_previous, so its sign
gives the corresponding inertia contribution. The original rational
1x1/2x2 LDLT remains an independent reference implementation.
"""
from __future__ import annotations

import math
import sympy as sp


def _set(rows, i, j, value):
    if value:
        rows[i][j] = int(value)
    else:
        rows[i].pop(j, None)


def _get(rows, i, j):
    return rows[i].get(j, 0)


def _sign(x):
    return 1 if x > 0 else (-1 if x < 0 else 0)


def exact_fraction_free_inertia(matrix, progress_interval=100):
    n, m = matrix.shape
    if n != m:
        raise ValueError("matrix must be square")

    rational = {}
    denominator = 1
    for (i, j), value in matrix.todok().items():
        q = sp.Rational(value)
        if q:
            rational[(i, j)] = q
            denominator = math.lcm(denominator, int(q.q))

    rows = [dict() for _ in range(n)]
    for (i, j), q in rational.items():
        rows[i][j] = int(q.p) * (denominator // int(q.q))

    for i in range(n):
        for j, value in rows[i].items():
            if _get(rows, j, i) != value:
                raise ValueError("matrix is not exactly symmetric")

    active = set(range(n))
    previous_pivot = 1
    positive = negative = zero = 0
    pivots = []
    shears = []
    exact_divisions = 0

    while active:
        diagonal = [i for i in active if _get(rows, i, i) != 0]
        shear = None
        if diagonal:
            pivot_index = min(
                diagonal,
                key=lambda i: (sum(1 for j, v in rows[i].items()
                                   if j in active and j != i and v), i))
        else:
            edges = [(i, j) for i in active for j, v in rows[i].items()
                     if j in active and j > i and v]
            if not edges:
                zero += len(active)
                for i in sorted(active):
                    pivots.append({
                        "index": i, "pivot": "0", "previous_pivot": str(previous_pivot),
                        "effective_pivot": "0", "sign": 0, "null_pivot": True,
                    })
                active.clear()
                break

            i, j = min(edges, key=lambda ij: (
                sum(1 for k, v in rows[ij[0]].items()
                    if k in active and k != ij[0] and v) +
                sum(1 for k, v in rows[ij[1]].items()
                    if k in active and k != ij[1] and v),
                ij[0], ij[1]))
            old_i = dict(rows[i])
            old_j = dict(rows[j])
            for k in active:
                if k == i:
                    continue
                value = old_i.get(k, 0) + old_j.get(k, 0)
                _set(rows, i, k, value)
                _set(rows, k, i, value)
            new_ii = old_i.get(i, 0) + 2 * old_i.get(j, 0) + old_j.get(j, 0)
            _set(rows, i, i, new_ii)
            new_ij = old_i.get(j, 0) + old_j.get(j, 0)
            _set(rows, i, j, new_ij)
            _set(rows, j, i, new_ij)
            pivot_index = i
            shear = (i, j)
            shears.append({"replace_basis_vector": i, "add_basis_vector": j,
                           "unimodular": True, "determinant": 1})

        p = _get(rows, pivot_index, pivot_index)
        if p == 0:
            raise ArithmeticError("fraction-free pivot unexpectedly zero")
        neighbors = [j for j in active if j != pivot_index
                     and _get(rows, pivot_index, j) != 0]
        old_column = {j: _get(rows, j, pivot_index) for j in neighbors}
        remaining = active - {pivot_index}
        update_pairs = set()
        for i in remaining:
            for j, value in rows[i].items():
                if j in remaining and j >= i and value:
                    update_pairs.add((i, j))
        ordered_neighbors = sorted(neighbors)
        for pos, i in enumerate(ordered_neighbors):
            for j in ordered_neighbors[pos:]:
                update_pairs.add((i, j))
        for i, j in sorted(update_pairs):
            numerator = p * _get(rows, i, j) - old_column.get(i, 0) * old_column.get(j, 0)
            quotient, remainder = divmod(numerator, previous_pivot)
            if remainder:
                raise ArithmeticError(
                    f"non-exact Bareiss division at ({i},{j}): "
                    f"{numerator}/{previous_pivot}")
            exact_divisions += 1
            _set(rows, i, j, quotient)
            if i != j:
                _set(rows, j, i, quotient)

        effective = sp.Rational(p, previous_pivot)
        sign = _sign(effective)
        positive += int(sign > 0)
        negative += int(sign < 0)
        pivots.append({
            "index": pivot_index,
            "pivot": str(p),
            "previous_pivot": str(previous_pivot),
            "effective_pivot": str(effective),
            "sign": sign,
            "shear": list(shear) if shear else None,
            "null_pivot": False,
        })
        for i in active:
            rows[i].pop(pivot_index, None)
        rows[pivot_index].clear()
        active.remove(pivot_index)
        previous_pivot = p

        if progress_interval and len(pivots) % progress_interval == 0:
            print(f"fraction-free pivots={len(pivots)} active={len(active)} "
                  f"nnz={sum(len(r) for r in rows)}", flush=True)

    if positive + negative + zero != n:
        raise ArithmeticError("inertia count does not sum to matrix dimension")
    return {
        "positive": positive,
        "negative": negative,
        "zero": zero,
        "dimension": n,
        "positive_denominator_scale": str(denominator),
        "pivot_count": len(pivots),
        "pivot_ledger": pivots,
        "unimodular_shears": shears,
        "exact_bareiss_divisions": exact_divisions,
        "all_bareiss_divisions_exact": True,
        "method": "fraction-free symmetric Bareiss congruence over Z",
    }
