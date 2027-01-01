#!/usr/bin/env python3
"""Exact audit of the binocular frame's tetrahedral eye-swap permutation."""
V=((1,1,1),(1,-1,-1),(-1,1,-1),(-1,-1,1))
Q=((-1,0,0),(0,1,0),(0,0,-1))
EXPECTED=(2,3,0,1)

def dot(a,b): return sum(x*y for x,y in zip(a,b))
def matvec(a,v): return tuple(sum(a[i][j]*v[j] for j in range(3)) for i in range(3))
def det3(a):
    return (a[0][0]*(a[1][1]*a[2][2]-a[1][2]*a[2][1])
            -a[0][1]*(a[1][0]*a[2][2]-a[1][2]*a[2][0])
            +a[0][2]*(a[1][0]*a[2][1]-a[1][1]*a[2][0]))
def compose_perm(p,q): return tuple(p[q[i]] for i in range(4))
def parity(p):
    return sum(p[i]>p[j] for i in range(4) for j in range(i+1,4))%2

def audit():
    norms=[dot(v,v) for v in V]
    pair_dots=[dot(V[i],V[j]) for i in range(4) for j in range(i+1,4)]
    assert norms==[3]*4 and pair_dots==[-1]*6
    QtQ=tuple(tuple(sum(Q[k][i]*Q[k][j] for k in range(3)) for j in range(3)) for i in range(3))
    I=((1,0,0),(0,1,0),(0,0,1))
    assert QtQ==I and det3(Q)==1
    Q2=tuple(tuple(sum(Q[i][k]*Q[k][j] for k in range(3)) for j in range(3)) for i in range(3))
    assert Q2==I
    image=tuple(matvec(Q,v) for v in V)
    induced=tuple(V.index(w) for w in image)
    assert induced==EXPECTED and parity(induced)==0
    assert compose_perm(induced,induced)==(0,1,2,3)
    assert sum(induced[i]!=i for i in range(4))==4
    return {"status":"PASS","tetrahedron_vertex_squared_norms_unscaled":norms,
            "six_pairwise_dot_products_unscaled":pair_dots,
            "eye_swap_frame_matrix":[list(r) for r in Q],"determinant":det3(Q),
            "induced_permutation_one_based":[i+1 for i in induced],
            "cycle_type":"(1 3)(2 4)","permutation_parity":"even","order":2,
            "exact_integer_arithmetic":True}

if __name__=="__main__":
    import json
    print(json.dumps(audit(),indent=2,sort_keys=True))
