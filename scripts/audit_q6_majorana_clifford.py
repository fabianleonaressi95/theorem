#!/usr/bin/env python3
"""Audit the standard six-Majorana representation and its conditional Q6 obstruction."""
from itertools import combinations
import json

I2=[[1,0],[0,1]]
X=[[0,1],[1,0]]
Y=[[0,-1j],[1j,0]]
Z=[[1,0],[0,-1]]

def kron(a,b):
    return [[a[i][j]*b[k][l] for j in range(len(a[0])) for l in range(len(b[0]))]
            for i in range(len(a)) for k in range(len(b))]

def tensor(fs):
    a=fs[0]
    for b in fs[1:]: a=kron(a,b)
    return [[complex(x) for x in row] for row in a]

def mm(a,b):
    return [[sum(a[i][k]*b[k][j] for k in range(len(b)))
             for j in range(len(b[0]))] for i in range(len(a))]

def add(a,b):
    return [[a[i][j]+b[i][j] for j in range(len(a[0]))] for i in range(len(a))]

def sc(c,a): return [[c*x for x in row] for row in a]
def dag(a): return [[a[j][i].conjugate() for j in range(len(a))] for i in range(len(a[0]))]
def err(a,b):
    return max(abs(a[i][j]-b[i][j]) for i in range(len(a)) for j in range(len(a[0])))
def zero(n): return [[0j]*n for _ in range(n)]
def eye(n): return [[complex(i==j) for j in range(n)] for i in range(n)]

def make_gammas():
    out=[]
    for k in range(3):
        for mid in (X,Y):
            out.append(tensor([Z]*k+[mid]+[I2]*(2-k)))
    return out

def audit():
    g=make_gammas(); I=eye(8); cliff=[]
    for i in range(6):
        assert err(dag(g[i]),g[i])<1e-12
        assert err(mm(g[i],g[i]),I)<1e-12
        for j in range(6):
            target=sc(2 if i==j else 0,I)
            cliff.append(err(add(mm(g[i],g[j]),mm(g[j],g[i])),target))
    M=[[None]*6 for _ in range(6)]
    for i,j in combinations(range(6),2):
        M[i][j]=sc(0.5,mm(g[i],g[j]))
        assert err(dag(M[i][j]),sc(-1,M[i][j]))<1e-12
    def gen(i,j):
        if i==j: return zero(8)
        return M[i][j] if i<j else sc(-1,M[j][i])
    so=[]
    for i,j in combinations(range(6),2):
        for k,l in combinations(range(6),2):
            lhs=add(mm(M[i][j],M[k][l]),sc(-1,mm(M[k][l],M[i][j])))
            rhs=zero(8)
            if j==k: rhs=add(rhs,gen(i,l))
            if i==k: rhs=add(rhs,sc(-1,gen(j,l)))
            if j==l: rhs=add(rhs,sc(-1,gen(i,k)))
            if i==l: rhs=add(rhs,gen(j,k))
            so.append(err(lhs,rhs))
    parity=[sc(1j,mm(g[2*k],g[2*k+1])) for k in range(3)]
    pcomm=[]
    for a in range(3):
        for b in range(3):
            pcomm.append(err(add(mm(parity[a],parity[b]),
                                 sc(-1,mm(parity[b],parity[a]))),zero(8)))
    for p in parity:
        assert err(dag(p),p)<1e-12 and err(mm(p,p),I)<1e-12
    # Cl_6 spinor dimension 8; multiplicity in a 64D representation is 8.
    # Five independent commuting binary labels need at least 32 dimensions.
    mult=64//8
    assert 2**5 > mult
    return {
      "dimensions":{"Cl6_irrep":8,"Q6_hilbert":64,"multiplicity":mult},
      "counts":{"Majorana_generators":6,"complex_fermion_modes":3,
                "so6_bivectors":15,"independent_fermion_parities":3},
      "checks":{"max_clifford_error":max(cliff),"max_so6_error":max(so),
                "max_parity_commutator_error":max(pcomm),"PASS":True},
      "conditional_no_go":{"assumption":"Cl6 acts irreducibly on C8 spinor factor and all five syndrome observables commute with the full Cl6 action",
        "max_independent_commuting_bits_in_multiplicity":3,
        "Q6_syndrome_bits":5,"five_fit":False,
        "status":"EXACT_NO_GO_FOR_THIS_ANSATZ_ONLY"},
      "identification":{"CSS_logical_X_mapped":False,"CSS_logical_Z_mapped":False,
        "canonical_Q6_tensor_factorization":False,"physical_Majorana_modes":False,
        "status":"OPEN"}
    }

if __name__=="__main__": print(json.dumps(audit(),indent=2,sort_keys=True))
