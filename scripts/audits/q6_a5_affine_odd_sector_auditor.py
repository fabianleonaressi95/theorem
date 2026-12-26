#!/usr/bin/env python3
"""Generic exact auditor for A5 affine actions on F2^5.

Input convention:
  x |-> b + x A
for row vectors x in F2^5. Supply the affine images (A_s,b_s),
(A_t,b_t) of generators s,t with s^2=t^3=(st)^5=1.

The script generates the finite affine group, checks that it has order 60
and the A5 element-order distribution, computes fixed points on all 32
affine points, and evaluates both ordinary 3D A5 character multiplicities
exactly in Q(sqrt(5)).
"""
from collections import Counter, defaultdict
from itertools import product

N = 5
MASK = (1 << N) - 1


def mat_vec(x, A):
    out = 0
    for j in range(N):
        bit = 0
        for i in range(N):
            bit ^= ((x >> i) & 1) & ((A[i] >> j) & 1)
        out |= bit << j
    return out


def mat_mul(A, B):
    return tuple(mat_vec(row, B) for row in A)


def mat_id():
    return tuple(1 << i for i in range(N))


def affine_id():
    return (0, mat_id())


def compose(g, h):
    """Apply g, then h: h(g(x))."""
    bg, Ag = g
    bh, Ah = h
    return (bh ^ mat_vec(bg, Ah), mat_mul(Ag, Ah))


def inverse(g):
    # Invert the linear part by row reduction on [A | I].
    b, A = g
    rows = [A[i] | (1 << (N + i)) for i in range(N)]
    for col in range(N):
        pivot = next((r for r in range(col, N)
                      if (rows[r] >> col) & 1), None)
        if pivot is None:
            raise ValueError("singular linear part")
        rows[col], rows[pivot] = rows[pivot], rows[col]
        for r in range(N):
            if r != col and ((rows[r] >> col) & 1):
                rows[r] ^= rows[col]
    invA = tuple((rows[i] >> N) & MASK for i in range(N))
    invb = mat_vec(b, invA)
    return (invb, invA)


def power(g, n):
    out = affine_id()
    for _ in range(n):
        out = compose(out, g)
    return out


def order(g):
    x = affine_id()
    for k in range(1, 121):
        x = compose(x, g)
        if x == affine_id():
            return k
    raise AssertionError("element order exceeds expected bound")


def generated_group(gens):
    identity = affine_id()
    seen, queue = {identity}, [identity]
    while queue:
        x = queue.pop()
        for g in gens:
            y = compose(x, g)
            if y not in seen:
                seen.add(y)
                queue.append(y)
    return seen


def conjugacy_classes(group):
    remaining = set(group)
    classes = []
    invs = {g: inverse(g) for g in group}
    while remaining:
        g = next(iter(remaining))
        cls = {compose(compose(h, g), invs[h]) for h in group}
        classes.append(cls)
        remaining -= cls
    return classes


def fixed_affine_points(g):
    b, A = g
    return sum(1 for x in range(1 << N)
               if (b ^ mat_vec(x, A)) == x)


def validate_a5(group, s, t):
    assert len(group) == 60, f"generated order is {len(group)}, not 60"
    assert power(s, 2) == affine_id()
    assert power(t, 3) == affine_id()
    assert power(compose(s, t), 5) == affine_id()
    order_counts = Counter(order(g) for g in group)
    assert order_counts == Counter({1: 1, 2: 15, 3: 20, 5: 24}), order_counts
    sizes = sorted(len(c) for c in conjugacy_classes(group))
    assert sizes == [1, 12, 12, 15, 20], sizes


def character_multiplicities(group):
    classes = conjugacy_classes(group)
    rows = []
    for cls in classes:
        representative = next(iter(cls))
        o = order(representative)
        theta = fixed_affine_points(representative)
        rows.append((o, len(cls), theta))
    by_order = defaultdict(list)
    for o, size, theta in rows:
        by_order[o].append((size, theta))
    assert by_order[1] == [(1, 32)]
    assert len(by_order[2]) == len(by_order[3]) == 1
    assert len(by_order[5]) == 2

    theta2 = by_order[2][0][1]
    theta5a, theta5b = sorted(theta for _, theta in by_order[5])
    # m3 = (R + S*sqrt(5))/60; m3'=(R-S*sqrt(5))/60.
    R = 96 - 15 * theta2 + 6 * (theta5a + theta5b)
    S = 6 * (theta5a - theta5b)
    assert S == 0, (
        "irrational part did not cancel; class or representation data "
        "are inconsistent with an integral character multiplicity"
    )
    assert R % 60 == 0, f"nonintegral multiplicity numerator {R}"
    m = R // 60
    assert m >= 0
    print("class data (order, size, fixed points):", sorted(rows))
    print("exact multiplicities: m3 =", m, ", m3' =", m)
    return m, m


def from_rows(rows, b):
    assert len(rows) == N and len(b) == N
    A = tuple(sum((int(bit) & 1) << j for j, bit in enumerate(row))
              for row in rows)
    bv = sum((int(bit) & 1) << i for i, bit in enumerate(b))
    return (bv, A)


def main():
    # Replace these placeholders with the two affine generator images.
    # Matrices are listed as five binary rows; b is a five-bit row vector.
    raise SystemExit(
        "Edit main() with generator data using from_rows(A_rows, b), "
        "then run. This generic checker is intentionally not a guessed "
        "classification of all affine A5 actions."
    )


if __name__ == "__main__":
    main()
