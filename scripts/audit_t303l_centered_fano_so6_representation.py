#!/usr/bin/env python3
"""T303l: restrict the Fano seven-point permutation representation to 1^perp."""
from __future__ import annotations
import itertools, json
import numpy as np
BITS=(0,1)
ZERO=(0,0,0)
POINTS=[x for x in itertools.product(BITS,repeat=3) if x!=ZERO]
INDEX={v:i for i,v in enumerate(POINTS)}
def det2(m):
    total=0
    for p in itertools.permutations(range(3)):
        term=1
        for i in range(3): term &= m[i][p[i]]
        total ^= term
    return total
def gl32():
    out=[]
    for e in itertools.product(BITS,repeat=9):
        m=tuple(tuple(e[3*i+j] for j in range(3)) for i in range(3))
        if det2(m): out.append(m)
    return out
def act(m,v):
    return tuple(sum(m[i][j]*v[j] for j in range(3))%2 for i in range(3))
def permutation_matrix(m):
    p=[INDEX[act(m,v)] for v in POINTS]
    P=np.zeros((7,7),dtype=float)
    for j,i in enumerate(p): P[i,j]=1.0
    return P
def helmert_basis():
    B=np.zeros((7,6),dtype=float)
    for j in range(6):
        k=j+1
        scale=np.sqrt(k*(k+1))
        B[:k,j]=1.0/scale
        B[k,j]=-k/scale
    return B
def audit():
    G=gl32()
    B=helmert_basis()
    ones=np.ones(7)
    assert np.max(np.abs(B.T@B-np.eye(6))) < 1e-12
    assert np.max(np.abs(B.T@ones)) < 1e-12
    reps=[]
    orth_res=det_res=fix_res=0.0
    for g in G:
        P=permutation_matrix(g)
        R=B.T@P@B
        orth_res=max(orth_res,float(np.max(np.abs(R.T@R-np.eye(6)))))
        det_res=max(det_res,abs(float(np.linalg.det(R))-1.0))
        fix_res=max(fix_res,float(np.max(np.abs(P@ones-ones))))
        reps.append(R)
    keys={tuple(np.round(R,10).ravel()) for R in reps}
    assert len(G)==168 and len(keys)==168
    assert orth_res<1e-12 and det_res<1e-12 and fix_res==0.0
    rep_by_matrix={g:R for g,R in zip(G,reps)}
    multiplication_checks=0
    for a in G:
        for b in G:
            c=tuple(tuple(sum(a[i][k]*b[k][j] for k in range(3))%2
                          for j in range(3)) for i in range(3))
            assert np.max(np.abs(rep_by_matrix[a]@rep_by_matrix[b]-rep_by_matrix[c]))<2e-12
            multiplication_checks+=1
    assert multiplication_checks==28224
    return {
      "audit":"T303L_CENTERED_FANO_SO6_REPRESENTATION","status":"PASS",
      "exact_combinatorial":{
        "GL3_2_order":168,"Fano_points":7,"fixed_trivial_line_dimension":1,
        "orthogonal_complement_dimension":6,"distinct_restricted_representations":len(keys),
        "faithful_SO6_representation":len(keys)==168,
        "representation_law_pairs_checked":multiplication_checks},
      "numerical_checks":{
        "basis_orthonormal":True,"basis_perpendicular_to_ones":True,
        "max_orthogonality_residual":orth_res,
        "max_determinant_minus_one_residual":det_res,
        "max_fixed_vector_residual":fix_res,"tolerance":2e-12},
      "construction":{
        "basis":"Helmert basis of the zero-sum subspace in R^7",
        "restricted_matrix":"R(g)=B^T P(g) B",
        "decomposition":"R^7 = span(1) direct_sum 1_perp"},
      "epistemic":{
        "GL3_2_action_and_decomposition":"EXACT_LINEAR_ALGEBRA",
        "SO6_embedding":"EXACT_REPRESENTATION_THEOREM_WITH_NUMERICAL_MATRIX_AUDIT",
        "Jitterbug_to_SO6_intertwiner":"OPEN","physical_spin_interpretation":"OPEN"}}
if __name__=="__main__":
    print(json.dumps(audit(),indent=2,sort_keys=True))
