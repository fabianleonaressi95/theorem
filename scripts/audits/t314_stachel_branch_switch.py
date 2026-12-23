#!/usr/bin/env python3
"""Exact trace-space audit of the Stachel M_O <-> M_T involution.

Uses rational arithmetic only. It proves that S(a,b)=(-b,-a) is an
isometric reflection of the triangular trace metric, identifies its fixed
points on Q(a,b)=1, and checks that the two lifted branch curves meet
transversely in R^4 rather than sharing a tangent direction.
This is not a 3-D linkage continuation or a DAP-preserving reconfiguration.
"""
from fractions import Fraction as F

G = ((F(1), F(-1, 2)), (F(-1, 2), F(1)))
S = ((F(0), F(-1)), (F(-1), F(0)))


def matmul(A, B):
    return tuple(tuple(sum(A[i][k] * B[k][j] for k in range(len(B)))
                       for j in range(len(B[0]))) for i in range(len(A)))


def transpose(A):
    return tuple(tuple(A[j][i] for j in range(len(A))) for i in range(len(A[0])))


def det2(A):
    return A[0][0] * A[1][1] - A[0][1] * A[1][0]


def q(x):
    a, b = x
    return a*a - a*b + b*b


def apply(A, x):
    return tuple(sum(A[i][j] * x[j] for j in range(2)) for i in range(2))


def dot(x, y):
    return sum(a*b for a, b in zip(x, y))


def audit():
    I = ((F(1), F(0)), (F(0), F(1)))
    assert matmul(S, S) == I
    assert det2(S) == -1
    assert matmul(matmul(transpose(S), G), S) == G
    assert apply(S, (F(2), F(5))) == (F(-5), F(-2))
    assert q(apply(S, (F(2), F(5)))) == q((F(2), F(5)))

    # Fixed line a=-b meets Q=1 at +/- (1,-1)/sqrt(3).
    # Squared coordinates and products give an exact rational certificate.
    a2, ab, b2 = F(1, 3), F(-1, 3), F(1, 3)
    assert a2 - ab + b2 == 1
    assert a2 == b2 and ab == -a2

    # At either fixed point, tangent to Q=1 is parallel to v=(1,1).
    # Lift the tangent to R^4 along C_O(x)=(x,x), C_T(x)=(x,Sx).
    v = (F(1), F(1))
    Sv = apply(S, v)
    tangent_mo = v + v
    tangent_mt = v + Sv
    assert Sv == (F(-1), F(-1))
    assert tangent_mo == (F(1), F(1), F(1), F(1))
    assert tangent_mt == (F(1), F(1), F(-1), F(-1))
    assert dot(tangent_mo, tangent_mt) == 0
    assert dot(tangent_mo, tangent_mo) == 4
    assert dot(tangent_mt, tangent_mt) == 4
    minor = tangent_mo[0] * tangent_mt[2] - tangent_mo[2] * tangent_mt[0]
    assert minor == -2

    return {
        "status": "PASS",
        "transformation": "S(a,b)=(-b,-a)",
        "S_squared": "I",
        "determinant": -1,
        "triangular_trace_metric": "Q=a^2-a*b+b^2",
        "metric_preservation": "S^T G S = G exactly",
        "fixed_locus": "a=-b",
        "fixed_points_on_Q_equals_1": "(a,b)=±(1,-1)/sqrt(3)",
        "lifted_MO_tangent": [1, 1, 1, 1],
        "lifted_MT_tangent": [1, 1, -1, -1],
        "tangent_dot_product": 0,
        "tangent_rank_minor": -2,
        "branch_intersection_type": "TRANSVERSE_IN_TRACE_SPACE (not a shared-tangent branch switch)",
        "physical_MT_interval": "0<=r<=1/2; a,b>=0",
        "physical_intersection": "EMPTY",
        "DAP_preserving_3D_reconfiguration": "OPEN",
        "continuous_20_body_MO_to_MT_path": "OPEN",
        "global_SU2_holonomy": "OPEN",
        "epistemic_status": "EXACT_TRACE_SPACE_CERTIFICATE_ONLY",
    }


if __name__ == "__main__":
    print(audit())
