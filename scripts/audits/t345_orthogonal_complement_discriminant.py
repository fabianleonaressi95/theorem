#!/usr/bin/env python3
"""T345: split off the T344 unimodular hyperbolic plane exactly over Z.

The ambient alternating module is Z^9 + Z^15 with form
Omega((x,y),(x',y')) = x^T P y' - x'^T P y.
T344 supplies primitive a=(u,0), b=(0,beta) with Omega(a,b)=1.
We construct the integral orthogonal projection, an HNF basis of its
image, and certify M = (Za+Zb) direct-sum H^perp by a unimodular basis.
"""
from math import prod
from pathlib import Path
import sys

from sympy import Matrix, eye, ZZ
from sympy.matrices.normalforms import hermite_normal_form, smith_normal_form

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from t342_pairing_cokernel_discriminant import pairing_matrix
from t344_primitive_unit_pairing_class import construct_class, bezout_vector


def run_audit():
    P = pairing_matrix()
    assert P.shape == (9, 15) and P.rank() == 9
    S = smith_normal_form(P, domain=ZZ)
    p_smith = [abs(int(S[i, i])) for i in range(9)]
    N = prod(p_smith)
    primes = sorted(__import__("sympy").factorint(N))
    u_list, local, selected = construct_class(P, primes)
    u = Matrix(u_list)
    pairing_row = [int(v) for v in (u.T * P)]
    g, beta_list = bezout_vector(pairing_row)
    assert g == 1
    beta = Matrix(beta_list)
    assert (u.T * P * beta)[0] == 1
    assert __import__("functools").reduce(__import__("math").gcd,
        (abs(v) for v in u_list), 0) == 1
    assert __import__("functools").reduce(__import__("math").gcd,
        (abs(v) for v in beta_list), 0) == 1

    # Alternating matrix for Omega on Z^9 direct-sum Z^15.
    J = Matrix.zeros(24, 24)
    J[:9, 9:] = P
    J[9:, :9] = -P.T
    a = Matrix.vstack(u, Matrix.zeros(15, 1))
    b = Matrix.vstack(Matrix.zeros(9, 1), beta)
    assert (a.T * J * b)[0] == 1

    # Rz = z - Omega(z,b)a + Omega(z,a)b.
    R = eye(24) - a * (J * b).T + b * (J * a).T
    assert all(v.q == 1 for v in R)
    assert R * R == R
    assert R * a == Matrix.zeros(24, 1)
    assert R * b == Matrix.zeros(24, 1)
    assert R.T * J * a == Matrix.zeros(24, 1)
    assert R.T * J * b == Matrix.zeros(24, 1)
    assert R.rank() == 22

    # Column HNF gives an integral basis of im(R), not merely a rational
    # nullspace basis. Its columns span the full projected lattice.
    C = hermite_normal_form(R)
    assert C.shape == (24, 22)
    assert R * C == C
    assert C.rank() == 22
    U = Matrix.hstack(a, b, C)
    detU = int(U.det())
    assert abs(detU) == 1

    # The direct summand is orthogonal, and its restricted alternating
    # form has rank 16 with a six-dimensional radical.
    Jc = C.T * J * C
    assert Jc == -Jc.T
    assert Jc.rank() == 16
    Sc = smith_normal_form(Jc, domain=ZZ)
    c_smith = [abs(int(Sc[i, i])) for i in range(22)]
    c_nonzero = [d for d in c_smith if d]
    c_zero = c_smith.count(0)
    expected = sorted([d for d in p_smith if d > 1] * 2)
    assert sorted(c_nonzero) == expected
    assert c_zero == 6

    # Orthogonal block decomposition recovers the ambient Smith data:
    # one unit hyperbolic block removed, all residual elementary divisors
    # and the six-dimensional radical retained.
    J_conj = U.T * J * U
    assert J_conj[:2, :2] == Matrix([[0, 1], [-1, 0]])
    assert J_conj[:2, 2:] == Matrix.zeros(2, 22)
    assert J_conj[2:, :2] == Matrix.zeros(22, 2)
    assert J_conj[2:, 2:] == Jc

    discr_order = prod(c_nonzero)
    assert discr_order == N * N
    print("T345 EXACT ORTHOGONAL COMPLEMENT / DISCRIMINANT AUDIT")
    print(f"ambient_pairing_shape={P.shape}; ambient_rank={P.rank()}")
    print(f"primitive_u={u_list}")
    print(f"primitive_beta_star={beta_list}")
    print("unit_pairing=1")
    print(f"projection_rank={R.rank()}; projection_idempotent=True")
    print(f"orthogonal_complement_basis_shape={C.shape}")
    print(f"combined_basis_determinant={detU}")
    print(f"complement_alternating_rank={Jc.rank()}")
    print(f"complement_radical_rank={c_zero}")
    print(f"complement_nonzero_smith_invariants={c_nonzero}")
    print(f"complement_discriminant_order={discr_order}")
    print(f"ambient_pairing_cokernel_order={N}")
    print("orthogonal_unimodular_direct_sum=True")
    print("global_perfect_pairing=False")
    print("STATUS: exact integral orthogonal direct-summand certificate")
    print("BOUNDARY: complement retains finite discriminant and 6D radical")
    print("PASS")
    return {"projection": R, "basis": C, "restricted_form": Jc,
            "smith": c_smith, "cokernel_order": N,
            "complement_discriminant_order": discr_order}


if __name__ == "__main__":
    run_audit()
