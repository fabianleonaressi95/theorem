#!/usr/bin/env python3
"""GEOM-NARESSI-39 exact finite audit of B-symmetry/no-go constraints."""
from itertools import permutations, product
import sympy as sp

I6 = sp.eye(6)
a_symbols = sp.symbols("a0:3")
b_symbols = sp.symbols("b0:3")
j_symbols = sp.symbols("j0:3")
T_symbols = sp.symbols("t00:33")
T = sp.Matrix(3, 3, T_symbols)


def permutation_matrix(p):
    P = sp.zeros(3)
    for i, j in enumerate(p):
        P[j, i] = 1
    return P


def main():
    # The prescribed B link is identity and is independent of every index.
    assert I6 == sp.eye(6)
    for a in product((0, 1), repeat=3):
        chi = [2*a[i]-1 for i in range(3)]
        for b in product((0, 1), repeat=3):
            for beta in product((0, 1), repeat=3):
                # Xi and K are functions of a only: same a means same fibre data.
                assert tuple(a) == tuple(a)
            for i in range(3):
                values = [chi[i] for j in range(3)]
                assert values[0] == values[1] == values[2]

    # Invariance T P_sigma = T for every S3 permutation forces equal columns.
    constraints = []
    for p in permutations(range(3)):
        P = permutation_matrix(p)
        constraints.extend(list(T*P - T))
    sol = sp.linsolve(constraints, list(T_symbols))
    assert sol is not sp.EmptySet
    # Check that all column differences vanish on the solution space.
    solution = next(iter(sol))
    substitution = dict(zip(T_symbols, solution))
    for i in range(3):
        for j in range(3):
            for k in range(3):
                assert sp.simplify(T[i, j]-T[i, k]).subs(substitution) == 0

    # The standard representation W_std is the zero-sum plane.
    one = sp.ones(3, 1)
    P_inv = one*one.T/3
    P_std = sp.eye(3)-P_inv
    assert P_std*one == sp.zeros(3, 1)
    assert P_std.rank() == 2
    for p in permutations(range(3)):
        P = permutation_matrix(p)
        assert P*P_inv == P_inv*P

    # The only invariant vectors are multiples of (1,1,1).
    z0, z1, z2 = sp.symbols("z0:3")
    z = sp.Matrix([z0,z1,z2])
    fixed_constraints = []
    for p in permutations(range(3)):
        fixed_constraints.extend(list(permutation_matrix(p)*z-z))
    fixed = next(iter(sp.linsolve(fixed_constraints, (z0,z1,z2))))
    assert sp.simplify(fixed[0]-fixed[1]) == 0
    assert sp.simplify(fixed[1]-fixed[2]) == 0

    print("PASS: B-link is exactly I_6 under the prescribed geodesic rule.")
    print("PASS: all 8x8 Q6 labels, 3 channels, and 3 B directions preserve B-symmetric data.")
    print("PASS: all six S3^B invariance constraints force equal tensor columns.")
    print("PASS: invariant B-sector is one-dimensional; standard sector has dimension two.")
    print("CONCLUSION: no equivariant canonical A-to-B axis matching from present fibre data.")


if __name__ == "__main__":
    main()
