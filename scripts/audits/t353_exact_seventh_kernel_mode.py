#!/usr/bin/env python3
"""T353: exact seventh kernel mode for the T352 modular Jacobian certificate.

All arithmetic before the final specialization is exact in Q(sqrt(2),sqrt(3)).
The displayed tangent has entries a+b*sqrt(2), with integral a,b.  Its
coordinates are ordered by sorted (body_id, twist_component), exactly as T352.
"""
from __future__ import annotations

import json
from fractions import Fraction
from itertools import combinations, product

P = 1009
R2 = 439
R3 = 149
R6 = R2 * R3 % P

# Each pair (a,b) represents a + b*sqrt(2), in sorted body/twist order.
TANGENT_COEFFS = (
    (0,-1),(0,1),(0,0),(0,0),(0,0),(0,0),
    (0,-1),(0,-1),(0,0),(0,0),(0,0),(0,0),
    (0,1),(0,1),(0,0),(0,0),(0,0),(0,0),
    (0,1),(0,-1),(0,0),(0,0),(0,0),(0,0),
    (0,1),(0,0),(0,-1),(0,0),(0,0),(0,0),
    (0,1),(0,0),(0,1),(0,0),(0,0),(0,0),
    (0,-1),(0,0),(0,-1),(0,0),(0,0),(0,0),
    (0,-1),(0,0),(0,1),(0,0),(0,0),(0,0),
    (0,0),(0,-1),(0,1),(0,0),(0,0),(0,0),
    (0,0),(0,-1),(0,-1),(0,0),(0,0),(0,0),
    (0,0),(0,1),(0,1),(0,0),(0,0),(0,0),
    (0,1),(0,-1),(0,0),(0,0),(0,0),(0,0),
    (0,0),(0,0),(0,0),(2,0),(2,0),(2,0),
    (0,0),(0,0),(0,0),(-2,0),(-2,0),(2,0),
    (0,0),(0,0),(0,0),(-2,0),(2,0),(-2,0),
    (0,0),(0,0),(0,0),(2,0),(-2,0),(-2,0),
    (0,0),(0,0),(0,0),(2,0),(-2,0),(-2,0),
    (0,0),(0,0),(0,0),(-2,0),(2,0),(-2,0),
    (0,0),(0,0),(0,0),(-2,0),(-2,0),(2,0),
    (0,0),(0,0),(0,0),(2,0),(2,0),(2,0),
)

# Q(sqrt(2),sqrt(3)) coefficient order: 1, sqrt(2), sqrt(3), sqrt(6).
BASIS = ((0,0),(1,0),(0,1),(1,1))
ZERO = (Fraction(0),) * 4
ONE = (Fraction(1),Fraction(0),Fraction(0),Fraction(0))
SQRT2 = (Fraction(0),Fraction(1),Fraction(0),Fraction(0))
SQRT6 = (Fraction(0),Fraction(0),Fraction(0),Fraction(1))


def fadd(x, y):
    return tuple(a+b for a,b in zip(x,y))


def fneg(x):
    return tuple(-a for a in x)


def fsub(x, y):
    return fadd(x, fneg(y))


def fmul(x, y):
    out = [Fraction(0)]*4
    for i,(ei,fi) in enumerate(BASIS):
        for j,(ej,fj) in enumerate(BASIS):
            factor = (2 if ei and ej else 1) * (3 if fi and fj else 1)
            exponent = (ei ^ ej, fi ^ fj)
            k = BASIS.index(exponent)
            out[k] += x[i]*y[j]*factor
    return tuple(out)


def fscale(x, q):
    q = Fraction(q)
    return tuple(q*a for a in x)


def fzero(x):
    return all(a == 0 for a in x)


def field_mod(x):
    residues = (1,R2,R3,R6)
    value = 0
    for coefficient,residue in zip(x,residues):
        numerator,denominator = coefficient.numerator,coefficient.denominator
        value = (value + numerator*pow(denominator,-1,P)*residue) % P
    return value


def rank_mod(matrix):
    a = [[int(x)%P for x in row] for row in matrix]
    if not a:
        return 0
    m,n = len(a),len(a[0])
    rank = 0
    for col in range(n):
        pivot = next((r for r in range(rank,m) if a[r][col]),None)
        if pivot is None:
            continue
        a[rank],a[pivot] = a[pivot],a[rank]
        scale = pow(a[rank][col],-1,P)
        a[rank] = [v*scale%P for v in a[rank]]
        for r in range(rank+1,m):
            factor = a[r][col]
            if factor:
                a[r] = [(a[r][j]-factor*a[rank][j])%P for j in range(n)]
        rank += 1
        if rank == m:
            break
    return rank


def build_exact_tangent():
    if len(TANGENT_COEFFS) != 120:
        raise AssertionError("the seventh-mode vector must have 120 entries")
    # The last two DAP translation blocks are fixed by the point-velocity
    # equations (rows 110:113 and 115:118), not by the angular constraints.
    # Their exact residuals for the seed vector are (-1,2,-1)*sqrt(2).
    corrected = list(TANGENT_COEFFS)
    for dap_id in (10, 11):
        for component, delta in enumerate((-1, 2, -1)):
            a, b = corrected[6*dap_id + component]
            corrected[6*dap_id + component] = (a, b + delta)
    return [fadd(fscale(ONE,a),fscale(SQRT2,b)) for a,b in corrected]


def verify_exact_jacobian_annihilation(v):
    """Check J(t=1/2)*v=0 in Q(sqrt(2),sqrt(3)), row by row."""
    faces = list(product((1,-1),repeat=3))
    body_ids = sorted([("panel",f) for f in faces]+[("dap",j) for j in range(12)],
                      key=lambda item:(item[0],item[1]))
    index = {body:i for i,body in enumerate(body_ids)}
    residuals = []
    dap_origins = {}
    row = 0
    joint_id = 0
    for i,j in combinations(range(3),2):
        k = ({0,1,2}-{i,j}).pop()
        for si,sj in product((1,-1),repeat=2):
            for sk in (1,-1):
                face_list = [None,None,None]
                face_list[i],face_list[j],face_list[k] = si,sj,sk
                face = tuple(face_list)
                point = [ZERO,ZERO,ZERO]
                point[i] = fscale(SQRT2,Fraction(si,2))
                point[j] = fscale(SQRT2,Fraction(sj,2))
                panel_origin = [fscale(SQRT2,Fraction(sign,3)) for sign in face]
                dap_origins[joint_id] = point

                rp = [fsub(point[c],panel_origin[c]) for c in range(3)]
                x,y,z = rp
                minus_skew = (
                    (ZERO,z,fneg(y)),
                    (fneg(z),ZERO,x),
                    (y,fneg(x),ZERO),
                )
                ip = 6*index[("panel",face)]
                idap = 6*index[("dap",joint_id)]

                # Three point-velocity rows: v_panel - v_dap - skew(rp)*omega_panel.
                for r in range(3):
                    value = fadd(v[ip+r],fneg(v[idap+r]))
                    for c in range(3):
                        value = fadd(value,fmul(minus_skew[r][c],v[ip+3+c]))
                    residuals.append(value)
                    row += 1

                # Axis frame uses the signed face coordinates, not edge-loop order.
                sx,sy,sz = face
                # q1=(0,sz,-sy)/sqrt(2).
                q1 = (ZERO,fscale(SQRT2,Fraction(sz,2)),
                      fscale(SQRT2,Fraction(-sy,2)))
                # q2=(-2,sx*sy,sx*sz)/sqrt(6).
                q2 = (fscale(SQRT6,Fraction(-1,3)),
                      fscale(SQRT6,Fraction(sx*sy,6)),
                      fscale(SQRT6,Fraction(sx*sz,6)))
                for q in (q1,q2):
                    value = ZERO
                    for c in range(3):
                        relative_omega = fsub(v[ip+3+c],v[idap+3+c])
                        value = fadd(value,fmul(q[c],relative_omega))
                    residuals.append(value)
                    row += 1
            joint_id += 1
    if row != 120 or joint_id != 12:
        raise AssertionError("unexpected T323/T340 row or DAP count")
    return residuals, body_ids, dap_origins


def build_gauge_and_check_independence(v, body_ids, dap_origins):
    index = {body:i for i,body in enumerate(body_ids)}
    origins = {}
    for body in body_ids:
        if body[0] == "panel":
            origins[body] = [fscale(SQRT2,Fraction(s,3)) for s in body[1]]
        else:
            origins[body] = dap_origins[body[1]]

    gauge = [[ZERO for _ in range(6)] for _ in range(120)]
    for body,i in index.items():
        x,y,z = origins[body]
        base = 6*i
        for c in range(3):
            gauge[base+c][c] = ONE
            gauge[base+3+c][3+c] = ONE
        # Translational part of a global rotation is omega x origin.
        gauge[base+0][4] = z
        gauge[base+0][5] = fneg(y)
        gauge[base+1][3] = fneg(z)
        gauge[base+1][5] = x
        gauge[base+2][3] = y
        gauge[base+2][4] = fneg(x)

    gauge_mod = [[field_mod(x) for x in row] for row in gauge]
    augmented_mod = [row+[field_mod(v[i])] for i,row in enumerate(gauge_mod)]
    return rank_mod(gauge_mod), rank_mod(augmented_mod)


def audit():
    if R2*R2%P != 2 or R3*R3%P != 3:
        raise AssertionError("invalid square-root specialization")
    v = build_exact_tangent()
    residuals,body_ids,dap_origins = verify_exact_jacobian_annihilation(v)
    zero_residuals = sum(fzero(x) for x in residuals)
    gauge_rank,augmented_rank = build_gauge_and_check_independence(v,body_ids,dap_origins)
    passed = (
        len(residuals) == 120
        and zero_residuals == 120
        and any(not fzero(x) for x in v)
        and gauge_rank == 6
        and augmented_rank == 7
    )
    return {
        "status":"PASS" if passed else "FAIL",
        "audit":"T353 exact non-gauge kernel vector for T352 Jacobian",
        "witness":"Stachel symmetric pose t=1/2",
        "coefficient_field":"Q(sqrt(2),sqrt(3))",
        "tangent_field":"Q(sqrt(2))",
        "matrix_shape":[120,120],
        "exact_J_times_tangent_zero":zero_residuals == 120,
        "exact_zero_residual_rows":zero_residuals,
        "nonzero_residual_rows":[
            {"row":i,"coefficients":[str(c) for c in value]}
            for i,value in enumerate(residuals) if not fzero(value)
        ],
        "tangent_nonzero":any(not fzero(x) for x in v),
        "global_SE3_gauge_rank_mod_1009":gauge_rank,
        "gauge_plus_tangent_rank_mod_1009":augmented_rank,
        "conclusion":(
            "The exact Jacobian annihilates a nonzero algebraic tangent vector. "
            "Its reduction is independent of the six global SE(3) generators, "
            "so the exact kernel has dimension at least seven. Combined with "
            "T352's exact rank lower bound 113, this gives exact rank 113 and "
            "nullity 7 at t=1/2."
        ),
        "epistemic_status":"EXACT_CERTIFICATE_RANK_113_AT_T_HALF; LOCAL_AND_GLOBAL_CONTINUATION_OPEN",
    }


if __name__ == "__main__":
    report = audit()
    print(json.dumps(report,indent=2))
    if report["status"] != "PASS":
        raise SystemExit("T353 exact seventh kernel-mode certificate failed")
