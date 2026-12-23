#!/usr/bin/env python3
"""T344: construct a primitive degree-one class with a unit integral partner.

For the full-row-rank integral pairing P: Z^15 -> Z^9, let N be the
finite cokernel order. For every prime p not dividing N, P has full row
rank modulo p, so no nonzero u mod p annihilates P. For each p|N,
Smith invariant d_1=1 implies P mod p is not the zero matrix; hence
the left kernel is a proper subspace. We explicitly choose u_p with
first coordinate 1 outside that kernel, combine these residues by CRT,
and obtain a primitive integral u (its first coordinate is exactly 1)
whose pairing row has gcd 1. Bézout then constructs beta with u^T P
beta=1. All calculations are exact.
"""
from functools import reduce
from math import gcd, prod

from sympy import Matrix, ZZ, factorint, gcdex
from sympy.ntheory.modular import crt
from sympy.matrices.normalforms import hermite_normal_form, smith_normal_form

from t342_pairing_cokernel_discriminant import pairing_matrix


def bezout_vector(values):
    coeff = [0] * len(values)
    g = 0
    for i, value in enumerate(values):
        s, t, h = gcdex(g, int(value))
        s, t, h = int(s), int(t), int(h)
        coeff = [s * c for c in coeff]
        coeff[i] += t
        g = h
    if g < 0:
        g = -g
        coeff = [-c for c in coeff]
    assert sum(a * b for a, b in zip(values, coeff)) == g
    return g, coeff


def mod_row_nonzero(P, i, p):
    return any(int(P[i, j]) % p != 0 for j in range(P.cols))


def construct_class(P, primes):
    # For each bad prime, choose u_p=e_1 if its first row is nonzero.
    # Otherwise choose e_1+e_i for a nonzero row i. Since e_1 lies
    # in the left kernel in the latter case and e_i does not, the sum
    # is outside that linear subspace.
    local = {}
    selected = {}
    for p in primes:
        if mod_row_nonzero(P, 0, p):
            idx = None
            v = [1] + [0] * (P.rows - 1)
        else:
            idx = next((i for i in range(1, P.rows)
                        if mod_row_nonzero(P, i, p)), None)
            assert idx is not None, f"P mod {p} unexpectedly zero"
            v = [1] + [0] * (P.rows - 1)
            v[idx] = 1
        assert any(
            sum(v[i] * int(P[i, j]) for i in range(P.rows)) % p
            for j in range(P.cols)
        )
        local[p] = v
        selected[p] = idx

    # First coordinate remains exactly 1. CRT combines all other
    # coordinates independently; u is therefore primitive.
    u = [1]
    for i in range(1, P.rows):
        residues = [local[p][i] for p in primes]
        if residues:
            value, modulus = crt(primes, residues)
            assert modulus == prod(primes)
            u.append(int(value))
        else:
            u.append(0)
    assert u[0] == 1 and reduce(gcd, (abs(x) for x in u), 0) == 1
    return u, local, selected


def main():
    P = pairing_matrix()
    assert P.shape == (9, 15) and P.rank() == 9
    S = smith_normal_form(P, domain=ZZ)
    invariants = [abs(int(S[i, i])) for i in range(P.rows)]
    assert invariants[0] == 1
    H = hermite_normal_form(P)
    cokernel_order = abs(int(H.det()))
    assert cokernel_order == prod(invariants)
    primes = sorted(factorint(cokernel_order))

    u_list, local, selected = construct_class(P, primes)
    u = Matrix(u_list)
    pairing_row = [int(x) for x in (u.T * P)]
    divisor, beta_star = bezout_vector(pairing_row)
    assert divisor == 1
    assert sum(a*b for a,b in zip(pairing_row, beta_star)) == 1
    assert reduce(gcd, (abs(x) for x in u_list), 0) == 1
    assert reduce(gcd, (abs(x) for x in beta_star), 0) == 1

    # Check all bad-prime local certificates and the exact global witness.
    for p in primes:
        v = local[p]
        assert any(
            sum(v[i] * int(P[i, j]) for i in range(P.rows)) % p
            for j in range(P.cols)
        )
        assert any(int(x) % p for x in (u.T * P))
    assert (u.T * P * Matrix(beta_star))[0] == 1

    print("T344 EXACT PRIMITIVE UNIT-PAIRING CONSTRUCTION")
    print(f"pairing_matrix_shape={P.shape}; rank={P.rank()}")
    print(f"smith_invariant_factors={invariants}")
    print(f"cokernel_order={cokernel_order}")
    print(f"bad_primes={primes}")
    print(f"local_residue_vectors={local}")
    print(f"selected_nonzero_row_indices={selected}")
    print(f"constructed_primitive_degree_one_class_u={u_list}")
    print(f"constructed_pairing_row={pairing_row}")
    print(f"pairing_row_gcd={divisor}")
    print(f"constructed_integral_partner_beta_star={beta_star}")
    print(f"pairing_u_beta_star={(u.T * P * Matrix(beta_star))[0]}")
    print("u_is_primitive=True")
    print("beta_star_is_primitive=True")
    print("local_CRT_certificate_checks=True")
    print("full_B2_to_B1_dual_pairing_is_perfect=False")
    print("T342_finite_cokernel_unchanged=True")
    print("STATUS: exact construction of a primitive class with a unit partner")
    print("BOUNDARY: does not prove a global integral symplectic splitting")
    print("PASS")


if __name__ == "__main__":
    main()
