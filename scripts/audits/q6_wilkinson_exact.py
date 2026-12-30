"""Exact sparse Wilkinson inertia prototype over QQ.

Implements the stabilized row-elimination variant of Druinsky-Carlebach-Toledo
(2015). This is an experimental kernel, not yet the Q6 endpoint certificate.
The Sturm-sign method requires every leading principal minor in the chosen
symmetric ordering to be nonzero; otherwise it raises ZeroLeadingMinor.
"""
from __future__ import annotations

import heapq
import sympy as sp


class ZeroLeadingMinor(ArithmeticError):
    """The selected ordering produced a zero leading principal minor."""


def _amd_on_ata(rows):
    """Minimum-degree ordering of the structural graph of A.T*A."""
    n = len(rows)
    graph = [set() for _ in range(n)]
    # Column indices occurring together in a row form a clique in A.T*A.
    for row in rows:
        cols = [j for j, value in row.items() if value]
        for p, a in enumerate(cols):
            for b in cols[p + 1:]:
                if a != b:
                    graph[a].add(b)
                    graph[b].add(a)
    active = set(range(n))
    heap = [(len(graph[v]), v) for v in range(n)]
    heapq.heapify(heap)
    order = []
    while active:
        while True:
            degree, v = heapq.heappop(heap)
            if v in active and degree == len(graph[v] & active):
                break
        nbrs = sorted(graph[v] & active)
        order.append(v)
        active.remove(v)
        for p, a in enumerate(nbrs):
            graph[a].discard(v)
            for b in nbrs[p + 1:]:
                if b not in graph[a]:
                    graph[a].add(b)
                    graph[b].add(a)
            heapq.heappush(heap, (len(graph[a] & active), a))
        graph[v].clear()
    return order


def _sign(x):
    return 1 if x > 0 else (-1 if x < 0 else 0)


def exact_wilkinson_inertia(matrix, progress_interval=0):
    """Compute inertia exactly over QQ using sparse Wilkinson elimination.

    Returns the exact negative index and diagnostics. The matrix is symmetrically
    permuted using an approximate minimum-degree ordering of its A.T*A graph.
    Row operations are exact rational elementary stabilized transformations.
    """
    n, m = matrix.shape
    if n != m:
        raise ValueError("matrix must be square")
    source = [dict() for _ in range(n)]
    for (i, j), value in matrix.todok().items():
        q = sp.Rational(value)
        if q:
            source[i][j] = q
    for i in range(n):
        for j, value in source[i].items():
            if source[j].get(i, sp.S.Zero) != value:
                raise ValueError("matrix is not exactly symmetric")

    order = _amd_on_ata(source)
    inv = {old: new for new, old in enumerate(order)}
    rows = [dict() for _ in range(n)]
    for old_i, row in enumerate(source):
        i = inv[old_i]
        for old_j, value in row.items():
            rows[i][inv[old_j]] = value

    negative = 0
    swaps = 0
    max_nnz = sum(len(row) for row in rows)
    operations = 0
    for i in range(n):
        parity = 0
        # Re-fetch the leftmost active entry after every transformation.
        # A row interchange can expose fill entries that were not in the
        # original row's lower-triangular pattern.
        while True:
            lower = [j for j, value in rows[i].items() if j < i and value]
            if not lower:
                break
            j = min(lower)
            aij = rows[i].get(j, sp.S.Zero)
            ajj = rows[j].get(j, sp.S.Zero)
            if abs(ajj) < abs(aij):
                rows[i], rows[j] = rows[j], rows[i]
                parity += 1
                swaps += 1
                if _sign(ajj) != _sign(aij):
                    parity += 1
                ajj = rows[j].get(j, sp.S.Zero)
                aij = rows[i].get(j, sp.S.Zero)
            if not ajj:
                raise ZeroLeadingMinor(
                    f"zero pivot at row {j}, before processing row {i}")
            factor = aij / ajj
            if factor:
                pivot_row = rows[j]
                current = rows[i]
                for col, value in pivot_row.items():
                    new_value = current.get(col, sp.S.Zero) - factor * value
                    if new_value:
                        current[col] = new_value
                    else:
                        current.pop(col, None)
                current.pop(j, None)
                operations += len(pivot_row)
            max_nnz = max(max_nnz, sum(len(row) for row in rows))
        diag = rows[i].get(i, sp.S.Zero)
        if not diag:
            raise ZeroLeadingMinor(
                f"zero final diagonal at step {i}; Sturm sequence contains zero")
        if diag < 0:
            parity += 1
        if parity & 1:
            negative += 1
        if progress_interval and (i + 1) % progress_interval == 0:
            print(f"WILKINSON rows={i+1}/{n} negative={negative} "
                  f"nnz={sum(len(row) for row in rows)}", flush=True)

    return {
        "positive": n - negative,
        "negative": negative,
        "zero": 0,
        "dimension": n,
        "initial_nnz": sum(len(row) for row in source),
        "final_nnz": sum(len(row) for row in rows),
        "max_nnz": max_nnz,
        "row_operations": operations,
        "row_swaps": swaps,
        "ordering": "minimum-degree on structural graph of A.T*A",
        "method": "exact sparse Wilkinson stabilized row elimination over QQ",
        "zero_leading_minor": False,
    }
