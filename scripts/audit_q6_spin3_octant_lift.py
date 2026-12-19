#!/usr/bin/env python3
"""Spin(3) lift of the signed Q6 octant rotations.

The 64 Q6 configurations are retained.  A two-component spinor fibre is
attached to each configuration, giving a 128-complex-component kinematic
spinor space.  This is a representation-space construction, not a claim
that all 128 components are independent physical states.
"""
import json
from pathlib import Path
import cmath
import math

SIGMA_X = ((0, 1), (1, 0))
SIGMA_Y = ((0, -1j), (1j, 0))
SIGMA_Z = ((1, 0), (0, -1))


def mat_add(A, B):
    return tuple(tuple(A[i][j] + B[i][j] for j in range(2)) for i in range(2))


def mat_scale(c, A):
    return tuple(tuple(c*A[i][j] for j in range(2)) for i in range(2))


def mat_mul(A, B):
    return tuple(tuple(sum(A[i][k]*B[k][j] for k in range(2))
                       for j in range(2)) for i in range(2))


def dagger(A):
    return tuple(tuple(A[j][i].conjugate() for j in range(2)) for i in range(2))


def spin_lift(axis, angle):
    """U=exp(-i angle n.sigma/2), with a unit 3-vector axis."""
    norm = math.sqrt(sum(x*x for x in axis))
    if abs(norm-1.0) > 1e-12:
        raise ValueError("axis must be unit length")
    nx, ny, nz = axis
    nsigma = mat_add(mat_add(mat_scale(nx, SIGMA_X),
                             mat_scale(ny, SIGMA_Y)),
                     mat_scale(nz, SIGMA_Z))
    c, s = math.cos(angle/2), -1j*math.sin(angle/2)
    I = ((1+0j, 0j), (0j, 1+0j))
    return mat_add(mat_scale(c, I), mat_scale(s, nsigma))


def octant_axis(sx, sy, sz):
    """Unit signed azimuthal axis from v_s=(-s_y,s_x,0)."""
    return (-sy/math.sqrt(2), sx/math.sqrt(2), 0.0)


def close(A, B, tol=1e-12):
    return all(abs(A[i][j]-B[i][j]) < tol
               for i in range(2) for j in range(2))


def audit():
    I = ((1+0j, 0j), (0j, 1+0j))
    minus_I = ((-1+0j, 0j), (0j, -1+0j))
    octants = []
    for sx in (-1, 1):
        for sy in (-1, 1):
            for sz in (-1, 1):
                axis = octant_axis(sx, sy, sz)
                U_2pi = spin_lift(axis, 2*math.pi)
                U_4pi = spin_lift(axis, 4*math.pi)
                unitary = mat_mul(dagger(U_2pi), U_2pi)
                octants.append({
                    "signs": [sx, sy, sz],
                    "axis": list(axis),
                    "U_2pi": [[[z.real, z.imag] for z in row]
                              for row in U_2pi],
                    "U_4pi": [[[z.real, z.imag] for z in row]
                              for row in U_4pi],
                    "unitarity_residual_zero": close(unitary, I),
                    "2pi_is_minus_identity": close(U_2pi, minus_I),
                    "4pi_is_identity": close(U_4pi, I),
                })
    # Eight-by-eight Q6 vertices, each carrying a two-component spinor.
    return {
        "Q6_configuration_count": 64,
        "spinor_fibre_dimension": 2,
        "lifted_complex_dimension": 128,
        "octant_count": len(octants),
        "all_octants_2pi_give_minus_identity": all(
            x["2pi_is_minus_identity"] for x in octants),
        "all_octants_4pi_give_identity": all(
            x["4pi_is_identity"] for x in octants),
        "all_octants_unitary": all(
            x["unitarity_residual_zero"] for x in octants),
        "interpretation": "Spin(3)=SU(2) double cover: 2pi acts as -I on spinors, 4pi as +I. 64 Q6 configurations tensored with C^2 give a 128-dimensional kinematic spinor space; physical constraints/dynamics remain to be imposed.",
        "octants": octants,
    }


if __name__ == "__main__":
    result = audit()
    out = Path("research/data/Q6_SPIN3_OCTANT_LIFT_2026-12-13.json")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(result, indent=2) + "\\n", encoding="utf-8")
    print(json.dumps({k:v for k,v in result.items() if k != "octants"}, indent=2))
