#!/usr/bin/env python3
"""T304: exact frame-gauge compatibility audit for the Q6 two-channel action.

This audit certifies the complementary-frame half-turn and the stabilizer of
a fixed pointwise correspondence between the two Fano copies. It does NOT
claim a continuous Jitterbug realization of arbitrary GL(3,2)^2 elements.
"""
from __future__ import annotations
import itertools
import json

BITS=(0,1)
V=list(itertools.product(BITS, repeat=3))
NZ=[x for x in V if x!=(0,0,0)]
I=((1,0,0),(0,1,0),(0,0,1))
H=((-1,0,0),(0,-1,0),(0,0,1))

def det2(m):
    return sum(((-1)**0)*0 for _ in ()) + (
        (m[0][0]*m[1][1]*m[2][2]) ^
        (m[0][0]*m[1][2]*m[2][1]) ^
        (m[0][1]*m[1][0]*m[2][2]) ^
        (m[0][1]*m[1][2]*m[2][0]) ^
        (m[0][2]*m[1][0]*m[2][1]) ^
        (m[0][2]*m[1][1]*m[2][0])
    ) % 2

def gl32():
    out=[]
    for a in itertools.product(BITS, repeat=9):
        m=tuple(tuple(a[3*i+j] for j in range(3)) for i in range(3))
        if det2(m): out.append(m)
    return out

def mv(m,x):
    return tuple(sum(m[i][j]*x[j] for j in range(3))%2 for i in range(3))

def act(gl,gr,state):
    u,v=state
    return (mv(gl,u),mv(gr,v))

def swap(state):
    u,v=state
    return (v,u)

def mm(a,b):
    return tuple(tuple(sum(a[i][k]*b[k][j] for k in range(3)) for j in range(3)) for i in range(3))

def transpose(a):
    return tuple(zip(*a))

def audit():
    G=gl32()
    assert len(G)==168
    # The complement relation in the ordered panel frame is R_- = R_+ H.
    assert mm(H,H)==((1,0,0),(0,1,0),(0,0,1))
    assert mm(H,transpose(H))==((1,0,0),(0,1,0),(0,0,1))
    assert H[0][0]*H[1][1]*H[2][2]==1
    assert sum(H[i][i] for i in range(3))==-1
    # H is the pi-rotation fixing the normal axis and reversing both
    # in-plane frame axes. Its Spin(3) lift is represented by +/- k.
    assert H==((-1,0,0),(0,-1,0),(0,0,1))

    # A fixed pointwise matching of the two Fano copies is the diagonal
    # relation {(x,x): x in F2^3, x != 0}. Its stabilizer in G x G
    # consists exactly of pairs acting identically on every Fano point.
    stabilizer=[]
    point_checks=0
    for gl in G:
        for gr in G:
            ok=True
            for x in NZ:
                point_checks+=1
                if mv(gl,x)!=mv(gr,x):
                    ok=False
                    break
            if ok: stabilizer.append((gl,gr))
    assert len(stabilizer)==168
    assert all(gl==gr for gl,gr in stabilizer)
    assert len(G)**2==28224
    assert len(G)**2//len(stabilizer)==168

    # Channel exchange conjugates the product factors, independently of
    # the fixed matching; it is not an element of the factor-preserving
    # product subgroup.
    exchange_checks=0
    for gl in G:
        for gr in G:
            for u in V:
                for v in V:
                    lhs=swap(act(gl,gr,swap((u,v))))
                    rhs=act(gr,gl,(u,v))
                    assert lhs==rhs
                    exchange_checks+=1
    return {
      "audit":"T304_COMPLEMENTARY_FRAME_HALF_TURN_AND_GAUGE_STABILIZER",
      "status":"PASS",
      "exact":{
        "GL3_2_order":len(G),
        "product_order":len(G)**2,
        "complement_frame_matrix":H,
        "half_turn_squared_identity":True,
        "half_turn_determinant":1,
        "half_turn_trace":-1,
        "pointwise_matching_stabilizer_order":len(stabilizer),
        "pointwise_matching_stabilizer":"diagonal GL(3,2)",
        "matching_checks_until_first_mismatch_or_success":point_checks,
        "product_index_over_matching_stabilizer":168,
        "channel_exchange_state_checks":exchange_checks
      },
      "interpretation":{
        "complementary_frame_relation":"R_complement = R H, H=diag(-1,-1,1)",
        "geometric_information":"the common normal is fixed; the two ordered in-plane axes reverse",
        "fixed_matching_constraint":"a shared pointwise Fano identification is preserved only by g_L=g_R",
        "exchange":"tau swaps the two factors and conjugates (g_L,g_R) to (g_R,g_L)"
      },
      "epistemic":{
        "half_turn_matrix_identity":"EXACT_CERTIFICATE",
        "diagonal_stabilizer_of_fixed_matching":"EXACT_FINITE_CERTIFICATE",
        "full_independent_product_on_abstract_Q6":"EXACT_FINITE_CERTIFICATE_FROM_T303H",
        "continuous_realization_by_Jitterbug_frame_field":"OPEN",
        "geometric_intertwiner_for_full_independent_product":"OPEN",
        "physical_spinor_or_actuator_interpretation":"OPEN"
      }
    }

if __name__=="__main__":
    print(json.dumps(audit(),indent=2,sort_keys=True))
