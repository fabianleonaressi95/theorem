#!/usr/bin/env python3
"""T303c: exact obstruction to an SO(3)-equivariant axis choice at angle pi.

A half-turn determines an unoriented axis line, not an oriented unit axis.
This audit gives an exact stabilizer witness: a half-turn U and a second
half-turn g commute, while g reverses either unit vector on the axis of U.
Therefore no rule depending only on U can choose an oriented axis
SO(3)-equivariantly. Extra data (a seed orientation, path tangent, or
additional geometric structure) is necessary.
"""
from __future__ import annotations
import json

I = ((1,0,0),(0,1,0),(0,0,1))
U = ((-1,0,0),(0,-1,0),(0,0,1))  # pi about the z-axis
G = ((1,0,0),(0,-1,0),(0,0,-1))  # pi about the x-axis
EZ = (0,0,1)

def transpose(A):
    return tuple(tuple(A[j][i] for j in range(3)) for i in range(3))

def matmul(A,B):
    return tuple(tuple(sum(A[i][k]*B[k][j] for k in range(3))
                       for j in range(3)) for i in range(3))

def matvec(A,v):
    return tuple(sum(A[i][j]*v[j] for j in range(3)) for i in range(3))

def add(A,B):
    return tuple(tuple(A[i][j]+B[i][j] for j in range(3)) for i in range(3))

def scale(c,A):
    return tuple(tuple(c*A[i][j] for j in range(3)) for i in range(3))

def trace(A):
    return sum(A[i][i] for i in range(3))

def audit():
    Ut=transpose(U)
    conjugate=matmul(matmul(G,U),transpose(G))
    # For a pi rotation, P=(I+U)/2 is the rank-one projector nn^T.
    P=scale(1,add(I,U))
    projector_is_integral_twice=True
    P2=matmul(P,P)
    checks={
      "U_is_orthogonal":matmul(U,Ut)==I,
      "U_is_half_turn":U!=I and matmul(U,U)==I and trace(U)==-1,
      "G_stabilizes_U_by_conjugation":conjugate==U,
      "G_reverses_the_axis_vector":matvec(G,EZ)==(0,0,-1),
      "axis_projector_is_rank_one":P==((0,0,0),(0,0,0),(0,0,2)) and trace(P)==2,
      "twice_projector_is_idempotent_up_to_factor":P2==scale(2,P),
    }
    # P here is I+U = 2 nn^T, so P^2=2P; this avoids fractions.
    return {
      "audit":"T303C_PI_AXIS_EQUIVARIANT_ORIENTATION_OBSTRUCTION",
      "status":"PASS" if all(checks.values()) else "FAIL",
      "checks":checks,
      "exact_witness":{"half_turn_U":U,"stabilizer_G":G,
                       "G_U_Gtranspose":conjugate,"axis_line_projector_twice":P,
                       "chosen_axis_reversed":matvec(G,EZ)},
      "theorem":"If an SO(3)-equivariant rule assigned an oriented unit axis n(U) to every half-turn U using U alone, then GUG^T=U would imply n(U)=G n(U)=-n(U), impossible.",
      "consequence":"A pi-rotation matrix canonically determines the unoriented axis line [n] (equivalently nn^T), but not an oriented vector n.",
      "continuous_transport":"Along an interval, an initial orientation of the axis line can be continued when the line varies continuously; the two initial choices remain globally opposite. A path alone does not remove this global Z2 choice unless extra endpoint, tangent, or frame data fixes it.",
      "epistemic":{"stabilizer_obstruction":"EXACT","canonical_unoriented_axis_line":"EXACT","canonical_oriented_axis_from_rotation_alone":"IMPOSSIBLE","T303b_four_cycle_spin_signs":"OPEN_UNTIL_EXTRA_ORIENTATION_DATA_IS_SPECIFIED","physical_spinor_assignment":"OPEN"}
    }

if __name__=="__main__":
    report=audit()
    print(json.dumps(report,indent=2,sort_keys=True))
    raise SystemExit(0 if report["status"]=="PASS" else 1)
