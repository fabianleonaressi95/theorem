#!/usr/bin/env python3
"""Exact A/B cellular-sheaf audit on the Freudenthal-triangulated Q6 3-skeleton."""
from __future__ import annotations
import itertools, json
from collections import Counter
from pathlib import Path
import sympy as sp
from sympy.polys.matrices import DomainMatrix

N = 6
VERTICES = list(itertools.product((0, 1), repeat=N))
A = [(1,0,0),(0,1,0),(0,0,1),(1,1,0),(0,1,1),(1,2,1)]
B = A[:5] + [(1,1,1)]

def enumerate_simplices():
    levels = [set() for _ in range(4)]
    for directions in itertools.combinations(range(N), 3):
        for origin in VERTICES:
            if any(origin[k] for k in directions): continue
            for permutation in itertools.permutations(directions):
                chain = [origin]; current = origin
                for k in permutation:
                    current = tuple(1 if j == k else current[j] for j in range(N))
                    chain.append(current)
                for size in range(1, 5):
                    for face in itertools.combinations(chain, size):
                        levels[size-1].add(tuple(sorted(face)))
    return [sorted(level) for level in levels]

SIMPLICES = enumerate_simplices()

def support(simplex):
    return tuple(k for k in range(N) if len({v[k] for v in simplex}) > 1)

def local_basis(vectors, directions):
    columns = [sp.Matrix([1,0,0,0])]
    columns.extend(sp.Matrix([0,*vectors[k]]) for k in directions)
    basis = sp.zeros(4,0); rank = 0
    for column in columns:
        candidate = basis.row_join(column); new_rank = candidate.rank()
        if new_rank > rank: basis, rank = candidate, new_rank
    return basis

def inclusion(vectors, face_directions, coface_directions, cache):
    key = (face_directions, coface_directions)
    if key not in cache:
        F = local_basis(vectors, face_directions)
        C = local_basis(vectors, coface_directions)
        pivot_rows = list(C.T.rref()[1])
        X = C[pivot_rows,:].inv() * F[pivot_rows,:]
        assert C * X == F
        cache[key] = X
    return cache[key]

def build_one(vectors):
    index = [{s:i for i,s in enumerate(level)} for level in SIMPLICES]
    bases = [[local_basis(vectors,support(s)) for s in level] for level in SIMPLICES]
    dimensions = [sum(M.cols for M in level) for level in bases]
    offsets = []
    for level in bases:
        current=[]; offset=0
        for M in level: current.append(offset); offset += M.cols
        offsets.append(current)
    cache={}; deltas=[]
    for degree in range(1,4):
        entries={}
        for ci, coface in enumerate(SIMPLICES[degree]):
            ro=offsets[degree][ci]; Ic=support(coface)
            for omitted in range(degree+1):
                face=coface[:omitted]+coface[omitted+1:]
                fi=index[degree-1][face]; co=offsets[degree-1][fi]
                X=inclusion(vectors,support(face),Ic,cache); sign=(-1)**omitted
                for i in range(X.rows):
                    for j in range(X.cols):
                        value=sign*X[i,j]
                        if value:
                            key=(ro+i,co+j); entries[key]=entries.get(key,0)+value
        entries={k:v for k,v in entries.items() if v}
        deltas.append(sp.SparseMatrix(dimensions[degree],dimensions[degree-1],entries))
    assert (deltas[1]*deltas[0]).nnz()==0
    assert (deltas[2]*deltas[1]).nnz()==0
    ranks=[DomainMatrix.from_Matrix(D).convert_to(sp.QQ).rank() for D in deltas]
    betti=[dimensions[0]-ranks[0],
           dimensions[1]-ranks[0]-ranks[1],
           dimensions[2]-ranks[1]-ranks[2],
           dimensions[3]-ranks[2]]
    modular={}
    for p in (101,103,107):
        modular[str(p)]=[DomainMatrix.from_Matrix(D).convert_to(sp.GF(p)).rank() for D in deltas]
        assert modular[str(p)]==ranks
    hist=[]
    for level in bases:
        counts=Counter(M.cols for M in level)
        hist.append({str(k):counts[k] for k in sorted(counts)})
    return {"cochain_dimensions":dimensions,"coboundary_shapes":[list(D.shape) for D in deltas],
            "coboundary_ranks_over_Q":ranks,"betti_numbers":betti,
            "stalk_dimension_histograms":hist,
            "identities":{"delta1_delta0_zero_over_Q":True,"delta2_delta1_zero_over_Q":True},
            "modular_rank_checks":modular}

def triple_dependencies(vectors):
    return [list(I) for I in itertools.combinations(range(N),3)
            if sp.Matrix.hstack(*(sp.Matrix(vectors[k]) for k in I)).det()==0]

def main():
    counts=[len(level) for level in SIMPLICES]
    assert counts==[64,592,1440,960]
    result={"status":"EXACT_CERTIFICATE","carrier":"Freudenthal triangulation of the Q6 3-skeleton",
            "simplex_counts_by_dimension":counts,"coefficient_field":"Q",
            "stalk_rule":"W_I = span_Q(e0, v_i for i in support(simplex))",
            "restriction_maps":"canonical subspace inclusions",
            "A":{"vectors":[list(v) for v in A],"dependent_direction_triples":triple_dependencies(A),**build_one(A)},
            "B":{"vectors":[list(v) for v in B],"dependent_direction_triples":triple_dependencies(B),**build_one(B)}}
    assert result["A"]["cochain_dimensions"]==[64,1720,5136,3696]
    assert result["B"]["cochain_dimensions"]==[64,1712,5088,3648]
    assert result["A"]["coboundary_ranks_over_Q"]==[63,1651,3482]
    assert result["B"]["coboundary_ranks_over_Q"]==[63,1643,3441]
    assert result["A"]["betti_numbers"]==[1,6,3,214]
    assert result["B"]["betti_numbers"]==[1,6,4,207]
    out=Path("audits/Q6_FREUDENTHAL_AB_EXACT.json")
    out.parent.mkdir(parents=True,exist_ok=True)
    out.write_text(json.dumps(result,indent=2)+"\\n",encoding="utf-8")
    print(json.dumps(result,indent=2))

if __name__=="__main__": main()
