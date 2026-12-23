#!/usr/bin/env python3
"""Exact algebraic binary-octahedral / Spin(3) lift of the T306–T312 S4.

All quaternion coordinates lie in Q(sqrt(2)); arithmetic is exact using
pairs a+b*sqrt(2) with Fraction coefficients. The 48 unit quaternions map
onto the 24 proper cube rotations with kernel {+1,-1}. A deterministic
section S4 -> 2O yields the central sign 2-cocycle epsilon.
"""
from fractions import Fraction as F
from itertools import permutations, product

# Exact element a+b*sqrt(2), represented by (a,b).
ZERO, ONE = (F(0), F(0)), (F(1), F(0))
def A(a=0, b=0): return (F(a), F(b))
def add(x, y): return (x[0]+y[0], x[1]+y[1])
def neg(x): return (-x[0], -x[1])
def sub(x, y): return add(x, neg(y))
def mul(x, y):
    return (x[0]*y[0]+2*x[1]*y[1], x[0]*y[1]+x[1]*y[0])
def scale(x, c): return (x[0]*c, x[1]*c)
def conj_scalar(x): return x

def qadd(x, y): return tuple(add(a,b) for a,b in zip(x,y))
def qneg(x): return tuple(neg(a) for a in x)
def qconj(q): return (q[0], neg(q[1]), neg(q[2]), neg(q[3]))
def qmul(x, y):
    a,b,c,d=x; e,f,g,h=y
    return (
      sub(sub(sub(mul(a,e),mul(b,f)),mul(c,g)),mul(d,h)),
      sub(add(add(mul(a,f),mul(b,e)),mul(c,h)),mul(d,g)),
      add(add(sub(mul(a,g),mul(b,h)),mul(c,e)),mul(d,f)),
      add(add(sub(mul(a,h),mul(c,f)),mul(b,g)),mul(d,e)))
def qnorm(q):
    total=ZERO
    for x in q: total=add(total,mul(x,x))
    return total

def quaternion_units():
    out=set()
    basis=range(4)
    # Eight units +/-1, +/-i, +/-j, +/-k.
    for i in basis:
        for s in (-1,1):
            q=[ZERO]*4; q[i]=A(s); out.add(tuple(q))
    # Sixteen Hurwitz units ( +/-1 +/-i +/-j +/-k )/2.
    for signs in product((-1,1), repeat=4):
        out.add(tuple(A(F(s,2)) for s in signs))
    # Twenty-four units ( +/-e_i +/-e_j )/sqrt(2).
    for i in basis:
        for j in range(i+1,4):
            for si,sj in product((-1,1), repeat=2):
                q=[ZERO]*4
                q[i]=A(0,F(si,2)); q[j]=A(0,F(sj,2))
                out.add(tuple(q))
    return out

def rotate_basis(q, e):
    pure=(ZERO,)+tuple(A(int(i==e)) for i in range(3))
    v=qmul(qmul(q,pure),qconj(q))
    assert v[0]==ZERO
    return tuple(v[i+1] for i in range(3))

def q_matrix(q):
    cols=[rotate_basis(q,j) for j in range(3)]
    m=tuple(tuple(cols[j][i] for j in range(3)) for i in range(3))
    out=[]
    for row in m:
        r=[]
        for x in row:
            assert x[1] == 0 and x[0].denominator == 1
            r.append(int(x[0]))
        out.append(tuple(r))
    return tuple(out)

TETRA=((1,1,1),(1,-1,-1),(-1,1,-1),(-1,-1,1))
PHASE={(2,0):0,(1,3):1,(-1,3):2,(-2,0):3,(-1,-3):4,(1,-3):5}

def parity(p):
    inv=sum(p[i]>p[j] for i in range(4) for j in range(i+1,4))
    return -1 if inv%2 else 1

def matmul(a,b):
    return tuple(tuple(sum(a[i][k]*b[k][j] for k in range(3))
                       for j in range(3)) for i in range(3))

def inv3(a):
    aug=[[F(a[i][j]) for j in range(3)]+[F(int(i==j)) for j in range(3)]
         for i in range(3)]
    for k in range(3):
        pivot=next(i for i in range(k,3) if aug[i][k])
        aug[k],aug[pivot]=aug[pivot],aug[k]
        z=aug[k][k]; aug[k]=[x/z for x in aug[k]]
        for i in range(3):
            if i!=k:
                z=aug[i][k]
                aug[i]=[aug[i][j]-z*aug[k][j] for j in range(6)]
    return tuple(tuple(aug[i][j+3] for j in range(3)) for i in range(3))

def rho(p, basis_inverse):
    w=tuple(tuple(TETRA[p[j]][i] for j in range(3)) for i in range(3))
    q=matmul(w,basis_inverse)
    return tuple(tuple(parity(p)*x for x in row) for row in q)

def matvec(m,v):
    return tuple(sum(m[i][j]*v[j] for j in range(3)) for i in range(3))

def phase(m,u):
    up=matvec(m,u)
    e1=(-u[1],u[0],0)
    e1p=(-up[1],up[0],0)
    e2p=(-up[2]*up[0],-up[2]*up[1],2)
    moved=matvec(m,e1)
    c=sum(x*y for x,y in zip(moved,e1p))
    s=sum(x*y for x,y in zip(moved,e2p))
    return up,PHASE[(c,s)]

def canonical(q):
    # Select one of q and -q deterministically.
    return min(q,qneg(q))

def audit():
    units=quaternion_units()
    assert len(units)==48
    assert all(qnorm(q)==ONE for q in units)
    closure_checks=0
    for x in units:
        for y in units:
            assert qmul(x,y) in units
            closure_checks+=1
    assert all(qconj(q) in units for q in units)
    matrices={q_matrix(q) for q in units}
    assert len(matrices)==24

    perms=tuple(permutations(range(4)))
    basis=tuple(tuple(TETRA[j][i] for j in range(3)) for i in range(3))
    basis_inverse=inv3(basis)
    rotations={p:rho(p,basis_inverse) for p in perms}
    assert len(set(rotations.values()))==24
    assert set(rotations.values())==matrices

    fibres={m:[] for m in matrices}
    for q in units: fibres[q_matrix(q)].append(q)
    assert all(len(fibres[m])==2 for m in matrices)
    assert all(set(fibres[m])=={fibres[m][0],qneg(fibres[m][0])}
               for m in matrices)

    # A section of the double cover. Its failure to be a homomorphism
    # is exactly the central sign-valued 2-cocycle epsilon.
    lift={p:canonical(fibres[rotations[p]][0]) for p in perms}
    epsilon={}
    for p in perms:
        for q in perms:
            pq=tuple(p[q[i]] for i in range(4))
            product_q=qmul(lift[p],lift[q])
            target=lift[pq]
            if product_q==target: eps=1
            elif product_q==qneg(target): eps=-1
            else: raise AssertionError("lift product left the double-cover fibre")
            epsilon[p,q]=eps

    # A transposition in S4 maps to a pi-rotation in SO(3).
    # Both Spin preimages therefore square to the central element -1;
    # this proves the double cover has no homomorphic section.
    minus_one=(neg(ONE),ZERO,ZERO,ZERO)
    transpositions=[]
    for i in range(4):
        for j in range(i+1,4):
            p=list(range(4)); p[i],p[j]=p[j],p[i]; p=tuple(p)
            transpositions.append(p)
            assert matmul(rotations[p],rotations[p]) == ((1,0,0),(0,1,0),(0,0,1))
            assert qmul(lift[p],lift[p]) == minus_one
    assert len(transpositions)==6

    # Associativity is the normalized group 2-cocycle identity.
    cocycle_checks=0
    for p in perms:
        for q in perms:
            for r in perms:
                pq=tuple(p[q[i]] for i in range(4))
                qr=tuple(q[r[i]] for i in range(4))
                assert epsilon[p,q]*epsilon[pq,r] == epsilon[q,r]*epsilon[p,qr]
                cocycle_checks+=1

    # The Spin lift projects to exactly the same SO(3) action that
    # induces the already-certified Z/6 moving-frame phase cocycle.
    phase_checks=0
    for p in perms:
        for q in perms:
            pq=tuple(p[q[i]] for i in range(4))
            for u in TETRA:
                hu,tq=phase(rotations[q],u)
                p_hu,tp=phase(rotations[p],hu)
                direct,td=phase(rotations[pq],u)
                assert direct==p_hu and td==(tp+tq)%6
                phase_checks+=1

    # Central element -1 projects to the identity rotation, but a 2*pi
    # path in Spin(3) ends at -1, whereas a 4*pi path returns to +1.
    assert q_matrix((ONE,ZERO,ZERO,ZERO))==q_matrix(minus_one)
    return {
      "status":"PASS",
      "binary_octahedral_group_order":len(units),
      "proper_cube_rotation_group_order":len(matrices),
      "binary_group_closure_checks":closure_checks,\n      "projection_fibre_size":2,
      "kernel":["+1","-1"],
      "same_T306_T312_SO3_image":True,
      "deterministic_section_defined":len(lift)==24,
      "central_sign_2_cocycle_checks":cocycle_checks,\n      "transposition_lifts_square_to_minus_one":len(transpositions),\n      "double_cover_is_nonsplit":True,
      "Fano_Jitterbug_phase_cocycle_checks":phase_checks,
      "phase_modulus":6,
      "interpretation":"The local S4 rotation action lifts to the binary octahedral group 2O in Spin(3). The Z/6 frame-phase cocycle is preserved under projection; the additional Spin datum is the central sign 2-cocycle epsilon.",
      "epistemic_boundary":{
        "binary_octahedral_double_cover":"EXACT_CERTIFICATE",
        "central_sign_2_cocycle":"EXACT_CERTIFICATE",
        "local_S4_spin_lift":"EXACT_CERTIFICATE",
        "global_GL_3_2_to_Spin_3_lift":"NOT_CLAIMED",
        "physical_720_degree_linkage_cycle":"OPEN"
      }
    }

if __name__=="__main__":
    result=audit()
    print("T312 T306–Jitterbug binary-octahedral Spin lift: PASS")
    for k,v in result.items(): print(f"{k}: {v}")
