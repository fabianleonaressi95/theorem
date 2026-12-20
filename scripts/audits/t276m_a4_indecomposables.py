#!/usr/bin/env python3
"""Exact GF(2) indecomposable audit for the diagonal A4 permutation modules."""
from __future__ import annotations
import itertools, json

def compose(a, b):
    return tuple(a[b[i]] for i in range(4))

def parity(p):
    return sum(p[i] > p[j] for i in range(4) for j in range(i + 1, 4)) % 2

def rank_gf2(vectors):
    pivots = {}
    for value in vectors:
        x = value
        while x:
            p = x.bit_length() - 1
            if p in pivots: x ^= pivots[p]
            else:
                pivots[p] = x
                break
    return len(pivots)

def span_basis(vectors):
    pivots = {}
    for value in vectors:
        x = value
        while x:
            p = x.bit_length() - 1
            if p in pivots: x ^= pivots[p]
            else:
                pivots[p] = x
                break
    return list(pivots.values())

def group_data():
    identity = (0, 1, 2, 3)
    group = [p for p in itertools.permutations(range(4)) if parity(p) == 0]
    h = (1, 0, 3, 2)
    H = {identity, h}
    unseen, cosets = set(group), []
    while unseen:
        g = min(unseen)
        coset = frozenset(compose(g, x) for x in H)
        cosets.append(coset)
        unseen -= set(coset)
    return group, identity, cosets

def permutation_module_endomorphisms(group, cosets):
    n = len(cosets)
    actions = []
    for g in group:
        perm = []
        for coset in cosets:
            image = frozenset(compose(g, x) for x in coset)
            perm.append(cosets.index(image))
        actions.append([[int(perm[j] == i) for j in range(n)] for i in range(n)])
    equations = []
    for M in actions:
        for i in range(n):
            for j in range(n):
                row = 0
                for k in range(n):
                    if M[k][j]: row ^= 1 << (i*n+k)
                    if M[i][k]: row ^= 1 << (k*n+j)
                if row: equations.append(row)
    pivots, r = [], 0
    for col in range(n*n):
        pivot = next((i for i in range(r, len(equations)) if (equations[i] >> col) & 1), None)
        if pivot is None: continue
        equations[r], equations[pivot] = equations[pivot], equations[r]
        for i in range(len(equations)):
            if i != r and ((equations[i] >> col) & 1): equations[i] ^= equations[r]
        pivots.append(col); r += 1
        if r == len(equations): break
    free = [c for c in range(n*n) if c not in pivots]
    basis = []
    for f in free:
        x = 1 << f
        for ri, col in reversed(list(enumerate(pivots))):
            if (equations[ri] & x).bit_count() & 1: x |= 1 << col
        basis.append(x)
    def matrix(x): return [[(x >> (i*n+j)) & 1 for j in range(n)] for i in range(n)]
    def multiply(A, B):
        return [[sum(A[i][k]*B[k][j] for k in range(n)) & 1 for j in range(n)] for i in range(n)]
    idempotents = 0
    for mask in range(1 << len(basis)):
        x = 0
        for j, b in enumerate(basis):
            if (mask >> j) & 1: x ^= b
        A = matrix(x)
        if multiply(A, A) == A: idempotents += 1
    return len(basis), idempotents

def group_algebra_product(a, b, group, index):
    out = 0
    for i, g in enumerate(group):
        if (a >> i) & 1:
            for j, h in enumerate(group):
                if (b >> j) & 1: out ^= 1 << index[compose(g, h)]
    return out

def regular_primitive_idempotent_audit(group, identity):
    index = {g:i for i,g in enumerate(group)}
    c = (1, 2, 0, 3)
    c2 = compose(c, c)
    one = 1 << index[identity]
    e1 = (1 << index[identity]) ^ (1 << index[c]) ^ (1 << index[c2])
    e2 = (1 << index[c]) ^ (1 << index[c2])
    product = lambda a,b: group_algebra_product(a,b,group,index)
    assert product(e1,e1) == e1 and product(e2,e2) == e2
    assert product(e1,e2) == 0 and (e1 ^ e2) == one
    ranks, corner_dims, corner_idempotents = [], [], []
    for e in (e1,e2):
        terms = [identity,c,c2] if e == e1 else [c,c2]
        left_ideal = [sum(1 << index[compose(g,x)] for x in terms) for g in group]
        ranks.append(rank_gf2(left_ideal))
        corner = [product(product(e, 1 << index[g]), e) for g in group]
        basis = span_basis(corner)
        corner_dims.append(len(basis))
        ids = []
        for mask in range(1 << len(basis)):
            x = 0
            for j,b in enumerate(basis):
                if (mask >> j) & 1: x ^= b
            if product(x,x) == x: ids.append(x)
        assert set(ids) == {0,e}
        corner_idempotents.append(len(ids))
    assert ranks == [4,8] and corner_idempotents == [2,2]
    return ranks, corner_dims, corner_idempotents

def audit():
    group, identity, cosets = group_data()
    end_dim, idempotents = permutation_module_endomorphisms(group, cosets)
    assert len(group) == 12 and len(cosets) == 6
    assert end_dim == 4 and idempotents == 2
    ranks, corner_dims, corner_idempotents = regular_primitive_idempotent_audit(group, identity)
    assert ranks == [4,8]
    return {
      "status":"PASS_T276M_A4_INDECOMPOSABLE_DECOMPOSITION",
      "field":"GF(2)", "A4_order":12, "C2_order":2,
      "F2[A4/C2]":{"dimension":6,"endomorphism_algebra_dimension":end_dim,
                    "idempotents_in_endomorphism_algebra":idempotents,"indecomposable":True},
      "F2[A4]":{"dimension":12,"primitive_idempotent_left_ideal_dimensions":ranks,
                 "corner_algebra_dimensions":corner_dims,
                 "corner_idempotent_counts":corner_idempotents,
                 "indecomposable_summands":["P(1), dimension 4","P(2), dimension 8"]},
      "Q_GAP_restricted_A4":{"decomposition":[[6,"F2[A4/C2]"],[2,"F2[A4]"]],
                              "indecomposables":[[6,"M6=F2[A4/C2]"],[2,"P(1)"],[2,"P(2)"]]},
      "F2_C60_restricted_A4":{"decomposition":[[5,"F2[A4]"]],
                               "indecomposables":[[5,"P(1)"],[5,"P(2)"]]},
      "scope":"Exact finite-field permutation and group-algebra calculations; no geometric C60-Q6 identification is asserted."
    }

if __name__ == '__main__': print(json.dumps(audit(), indent=2, sort_keys=True))
