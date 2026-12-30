"""Exact sparse symmetric-indefinite block LDL^T inertia over QQ.

Uses a symmetric minimum-degree ordering, exact 1x1/2x2 pivots, and an
independent exact reconstruction check of P*A*P.T = L*D*L.T.
No floating-point arithmetic is used.
"""
from __future__ import annotations
import heapq
import sympy as sp


def _minimum_degree_order(rows):
    n = len(rows)
    graph = [set(j for j, v in row.items() if j != i and v)
             for i, row in enumerate(rows)]
    heap = [(len(graph[i]), i) for i in range(n)]
    heapq.heapify(heap)
    active = set(range(n))
    order = []
    while active:
        while True:
            degree, v = heapq.heappop(heap)
            if v in active and degree == len(graph[v] & active):
                break
        neighbors = sorted(graph[v] & active)
        order.append(v)
        active.remove(v)
        for pos, a in enumerate(neighbors):
            graph[a].discard(v)
            for b in neighbors[pos + 1:]:
                if b not in graph[a]:
                    graph[a].add(b)
                    graph[b].add(a)
            heapq.heappush(heap, (len(graph[a] & active), a))
        graph[v].clear()
    return order


def _add(rows, i, j, value):
    if value:
        rows[i][j] = rows[i].get(j, sp.S.Zero) + value
        if not rows[i][j]:
            del rows[i][j]


def _sign(x):
    return 1 if x > 0 else (-1 if x < 0 else 0)


def exact_block_ldlt_inertia(matrix, progress_interval=100):
    """Return exact inertia and a replayable 1x1/2x2 pivot-block ledger."""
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

    order = _minimum_degree_order(source)
    inverse_order = {old: new for new, old in enumerate(order)}
    # The symbolic minimum-degree order must drive numeric elimination too.
    # Previously it was computed but then discarded: pivots were reselected by
    # current numerical degree, defeating the fill-reducing ordering.
    rows = [dict() for _ in range(n)]
    for old_i, row in enumerate(source):
        i = inverse_order[old_i]
        for old_j, value in row.items():
            rows[i][inverse_order[old_j]] = value
    original = [dict(row) for row in rows]
    active = set(range(n))
    order_position = {new: pos for pos, new in enumerate(range(n))}
    blocks, factors = [], []
    positive = negative = zero = 0

    while active:
        diagonal = [i for i in active if rows[i].get(i, 0)]
        if diagonal:
            p = min(diagonal, key=lambda i: (order_position[i], i))
            d = rows[p][p]
            neighbors = sorted(j for j, v in rows[p].items()
                               if j in active and j != p and v)
            lrows = {i: [rows[i][p] / d] for i in neighbors}
            for pos, i in enumerate(neighbors):
                for j in neighbors[pos:]:
                    _add(rows, i, j, -lrows[i][0] * d * lrows[j][0])
                    if i != j:
                        rows[j][i] = rows[i].get(j, sp.S.Zero)
            for i in neighbors:
                rows[i].pop(p, None)
            rows[p].clear()
            active.remove(p)
            s = _sign(d)
            positive += int(s > 0)
            negative += int(s < 0)
            block = [[d]]
            blocks.append({"size": 1, "indices": [order[p]],
                           "D": [[str(d)]]})
            factors.append(([p], neighbors, lrows, block))
        else:
            pairs = [(i, j) for i in sorted(active)
                     for j, v in rows[i].items()
                     if j in active and j > i and v]
            if not pairs:
                zero += len(active)
                for i in sorted(active):
                    blocks.append({"size": 1, "indices": [order[i]],
                                   "D": [["0"]]})
                active.clear()
                break
            p, q = min(pairs, key=lambda ij: (
                max(order_position[ij[0]], order_position[ij[1]]),
                order_position[ij[0]], order_position[ij[1]]))
            a, b, c = rows[p].get(p, 0), rows[p].get(q, 0), rows[q].get(q, 0)
            det = a*c - b*b
            if det == 0:
                raise ArithmeticError("selected 2x2 pivot is singular")
            neighbors = sorted((set(rows[p]) | set(rows[q])) & (active - {p, q}))
            lrows = {}
            for i in neighbors:
                x, y = rows[i].get(p, 0), rows[i].get(q, 0)
                lrows[i] = [(x*c-y*b)/det, (y*a-x*b)/det]
            block = [[a, b], [b, c]]
            for pos, i in enumerate(neighbors):
                li0, li1 = lrows[i]
                for j in neighbors[pos:]:
                    lj0, lj1 = lrows[j]
                    correction = li0*(a*lj0+b*lj1) + li1*(b*lj0+c*lj1)
                    _add(rows, i, j, -correction)
                    if i != j:
                        rows[j][i] = rows[i].get(j, sp.S.Zero)
            for i in neighbors:
                rows[i].pop(p, None)
                rows[i].pop(q, None)
            rows[p].clear()
            rows[q].clear()
            active.remove(p)
            active.remove(q)
            if det < 0:
                positive += 1
                negative += 1
            else:
                s = _sign(a+c)
                if s == 0:
                    raise ArithmeticError("positive determinant with zero trace")
                positive += 2 if s > 0 else 0
                negative += 2 if s < 0 else 0
            blocks.append({"size": 2, "indices": [order[p], order[q]],
                           "D": [[str(a), str(b)], [str(b), str(c)]]})
            factors.append(([p, q], neighbors, lrows, block))

        if progress_interval and len(blocks) % progress_interval == 0:
            print(f"block LDL pivots={len(blocks)}; active={len(active)}; "
                  f"nnz={sum(len(r) for r in rows)}", flush=True)

    # Reconstruct P*A*P.T from the recorded block columns, using exact QQ.
    reconstructed = [dict() for _ in range(n)]
    for piv, neighbors, lrows, dblock in factors:
        local = {}
        for k, p in enumerate(piv):
            local[p] = [sp.S.One if k == j else sp.S.Zero
                        for j in range(len(piv))]
        local.update(lrows)
        indices = piv + neighbors
        for pos, i in enumerate(indices):
            vi = local[i]
            for j in indices[pos:]:
                vj = local[j]
                value = sum(vi[r] * dblock[r][s] * vj[s]
                            for r in range(len(piv))
                            for s in range(len(piv)))
                _add(reconstructed, i, j, value)
                if i != j:
                    reconstructed[j][i] = reconstructed[i].get(j, sp.S.Zero)
    for i in range(n):
        keys = set(reconstructed[i]) | set(original[i])
        for j in keys:
            if reconstructed[i].get(j, 0) != original[i].get(j, 0):
                raise ArithmeticError(
                    f"exact LDL reconstruction mismatch at permuted entry ({i},{j})")

    return {
        "positive": int(positive), "negative": int(negative), "zero": int(zero),
        "pivot_count": len(blocks), "block_sizes": [b["size"] for b in blocks],
        "permutation_new_to_old": order, "pivot_blocks": blocks,
        "method": "exact sparse symmetric block LDL^T over QQ; minimum-degree ordering",
        "factorization_identity_verified_exactly": True,
    }
