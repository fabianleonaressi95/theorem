#!/usr/bin/env python3
"""T343: exact integral hyperbolic plane through the marked degree-one class.

T341's particular beta is not a unit partner for u. This audit asks a
sharper local question: does the integral functional P^T u admit ANY
integral vector beta_star with pairing one?

A Bezout computation constructs such a vector when the gcd of the row
entries is one. It then verifies an explicit integral orthogonal
projection splitting the degenerate alternating module B1 (+) B2 into
the rank-two hyperbolic plane and its orthogonal complement.

This is a local splitting only. It does not make B2 -> B1* surjective,
remove the T342 cokernel, or establish a full symplectic splitting of
the entire pairing module.
"""
from functools import reduce
from math import gcd

from sympy import Matrix, gcdex

from t342_pairing_cokernel_discriminant import pairing_matrix
from t340_integral_carrier_lattice import BETA


def bezout_vector(row):
    coeff = [0] * len(row)
    g = 0
    for i, value in enumerate(row):
        s, t, h = gcdex(g, int(value))
        s, t, h = int(s), int(t), int(h)
        coeff = [s * c for c in coeff]
        coeff[i] += t
        g = h
    if g < 0:
        g = -g
        coeff = [-c for c in coeff]
    assert sum(int(a) * c for a, c in zip(row, coeff)) == g
    return g, coeff


def main():
    P = pairing_matrix()
    assert P.shape == (9, 15) and P.rank() == 9

    # T341 identifies u with the first integral basis vector of B1.
    u = Matrix([1] + [0] * 8)
    row = [int(x) for x in P[0, :]]
    row_gcd, beta_star_coords = bezout_vector(row)
    assert row_gcd == 1
    beta_star = Matrix(beta_star_coords)
    assert (P[0, :] * beta_star)[0] == 1
    assert reduce(gcd, (abs(x) for x in beta_star_coords), 0) == 1

    # The canonical T340/T341 beta remains unchanged; compare it with
    # the newly constructed unit partner in the same integral B2 basis.
    from t341_integral_perfect_pairing import quotient_map, integral_image
    from adiprasito_torus_c4_degree3_pairing import degree2_relations
    R2 = degree2_relations()
    Q2 = quotient_map(R2)
    d2, H2 = integral_image(Q2)
    beta_coords_q = H2.inv() * (d2 * BETA)
    assert all(x.q == 1 for x in beta_coords_q)
    beta_coords = beta_coords_q.applyfunc(int)
    original_marked_pairing = (P[0, :] * beta_coords)[0]

    # On B1 (+) B2 use the alternating cross-pairing Omega.
    Omega = Matrix.zeros(24, 24)
    Omega[:9, 9:] = P
    Omega[9:, :9] = -P.T
    a = Matrix.vstack(u, Matrix.zeros(15, 1))
    b = Matrix.vstack(Matrix.zeros(9, 1), beta_star)
    assert (a.T * Omega * b)[0] == 1
    assert (a.T * Omega * a)[0] == 0
    assert (b.T * Omega * b)[0] == 0

    # For every z, proj(z)=z-omega(z,b)a+omega(z,a)b is integral,
    # orthogonal to both a,b, and gives the direct-sum decomposition.
    def orthogonal_projection(z):
        return z - (z.T * Omega * b)[0] * a + (z.T * Omega * a)[0] * b

    for j in range(24):
        z = Matrix.eye(24)[:, j]
        zp = orthogonal_projection(z)
        assert (zp.T * Omega * a)[0] == 0
        assert (zp.T * Omega * b)[0] == 0
        assert z == zp + (z.T * Omega * b)[0] * a - (z.T * Omega * a)[0] * b

    # Explicit projection has integer coefficients on the standard
    # integral basis, hence the plane is a direct summand of the module.
    assert all(x.q == 1 for j in range(24)
               for x in orthogonal_projection(Matrix.eye(24)[:, j]))

    print("T343 EXACT MARKED HYPERBOLIC-PLANE AUDIT")
    print(f"pairing_matrix_shape={P.shape}; rank={P.rank()}")
    print(f"marked_u_basis_coordinate={list(u)}")
    print(f"gcd_of_marked_u_pairing_row={row_gcd}")
    print(f"beta_star_integral_coordinates={beta_star_coords}")
    print(f"pairing_u_beta_star={(P[0, :] * beta_star)[0]}")
    print(f"beta_star_is_primitive={reduce(gcd, (abs(x) for x in beta_star_coords), 0) == 1}")
    print(f"original_T340_beta_coordinates={list(beta_coords)}")
    print(f"original_marked_beta_pairing={original_marked_pairing}")
    print("rank_two_plane_is_unimodular=True")
    print("integral_orthogonal_projection_verified=True")
    print("local_hyperbolic_plane_is_direct_summand=True")
    print("full_B2_to_B1_dual_pairing_is_perfect=False")
    print("T342_finite_cokernel_unchanged=True")
    print("full_integral_symplectic_splitting=False")
    print("STATUS: exact Bezout construction and integral splitting of one plane")
    print("BOUNDARY: local plane only; not a global perfect-pairing theorem")
    print("PASS")


if __name__ == "__main__":
    main()
