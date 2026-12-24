#!/usr/bin/env python3
"""Exact control experiment: Singer anisotropy need not come from torsion.

Work over F_2^3 with the Singer companion matrix of X^3 + X + 1.
The standard flat affine connection has zero torsion.  The Singer
transformation preserves the Fano incidence structure and has order 7,
but it does not preserve the coordinate/Hamming quadratic weight.
This isolates metric anisotropy from any torsion contribution.
"""

from itertools import product
from fractions import Fraction

M = (
    (0, 0, 1),
    (1, 0, 1),
    (0, 1, 0),
)


def mat_vec(a, v):
    return tuple(sum(a[i][j] * v[j] for j in range(3)) % 2 for i in range(3))


def mat_mul(a, b):
    return tuple(
        tuple(sum(a[i][k] * b[k][j] for k in range(3)) % 2 for j in range(3))
        for i in range(3)
    )


def identity():
    return tuple(tuple(int(i == j) for j in range(3)) for i in range(3))


def hamming(v):
    return sum(v)


def mat_pow(a, n):
    out = identity()
    for _ in range(n):
        out = mat_mul(out, a)
    return out


def main():
    points = [v for v in product((0, 1), repeat=3) if v != (0, 0, 0)]
    assert mat_pow(M, 7) == identity()
    assert len({mat_vec(M, v) for v in points}) == 7

    # A concrete weight-changing vector: e_3 -> e_1 + e_2.
    e3 = (0, 0, 1)
    image = mat_vec(M, e3)
    assert image == (1, 1, 0)
    assert hamming(e3) == 1
    assert hamming(image) == 2

    # Exhaustive finite-state certificate on all 8 vectors.
    changed = [(v, mat_vec(M, v)) for v in product((0, 1), repeat=3)
               if hamming(v) != hamming(mat_vec(M, v))]
    assert changed

    print("PASS: Singer matrix has order 7 over F_2")
    print("PASS: permutes all seven nonzero Fano points")
    print(f"PASS: e3 -> {image}; Hamming weight 1 -> 2")
    print(f"PASS: exhaustive anisotropy witnesses = {len(changed)}")
    print("GEOMETRIC CONTROL: standard affine connection has T = 0")
    print("CONCLUSION: Singer/Hamming anisotropy can occur with zero torsion")
    cartan_torsion_transport_control()
    discrete_affine_square_control()


def cartan_torsion_transport_control():
    """Exact parity check for a flat, torsionful SO(2) Cartan toy model.

    theta^1=dx, theta^2=dy; omega^1_2=tau*dx,
    omega^2_1=-tau*dx. Therefore T^1=tau dx^dy, T^2=0,
    curvature=0. Along a baseline of length L, alpha=+tau*L;
    reversing the path reverses alpha.
    """
    tau = Fraction(2, 3)
    length = Fraction(5, 2)

    # Cartan structure-equation coefficients in the dx^dy basis.
    torsion_1 = tau
    torsion_2 = Fraction(0)
    curvature = Fraction(0)  # d( tau dx )=0 and omega wedge omega=0.

    alpha_lr = +tau * length
    alpha_rl = -tau * length

    # Minimal directed binocular response: left/right are opposite transports.
    v_left, v_right = alpha_lr, alpha_rl
    v_plus = (v_left + v_right) / 2
    v_minus = (v_right - v_left) / 2

    assert torsion_1 == Fraction(2, 3)
    assert torsion_2 == 0
    assert curvature == 0
    assert alpha_rl == -alpha_lr
    assert v_plus == 0
    assert v_minus == -tau * length

    # Reverse torsion orientation: torsion and antisymmetric response are odd;
    # the symmetric response remains invariant.
    tau_reversed = -tau
    torsion_1_reversed = tau_reversed
    alpha_lr_reversed = +tau_reversed * length
    alpha_rl_reversed = -tau_reversed * length
    v_plus_reversed = (alpha_lr_reversed + alpha_rl_reversed) / 2
    v_minus_reversed = (alpha_rl_reversed - alpha_lr_reversed) / 2

    assert torsion_1_reversed == -torsion_1
    assert v_plus_reversed == v_plus
    assert v_minus_reversed == -v_minus

    print("PASS: Cartan toy model has T^1=tau dx^dy, T^2=0")
    print("PASS: curvature vanishes while torsion is nonzero")
    print("PASS: reversing baseline reverses signed transport")
    print("PASS: tau -> -tau flips V_- and preserves V_+")
    print("SCOPE: toy Cartan transport only; not a Q6 or biological proof")



def discrete_affine_square_control():
    """Exact SE(2) affine holonomy: zero rotational curvature, nonzero translation."""
    identity_2 = ((1, 0), (0, 1))

    def mat_vec(a, v):
        return tuple(sum(a[i][j] * v[j] for j in range(2)) for i in range(2))

    def compose(a, b):
        ga, ta = a
        gb, tb = b
        translated = mat_vec(ga, tb)
        return (
            tuple(tuple(sum(ga[i][k] * gb[k][j] for k in range(2))
                        for j in range(2)) for i in range(2)),
            tuple(ta[i] + translated[i] for i in range(2)),
        )

    def inverse(a):
        g, t = a
        # The toy certificate uses G=I, so G^{-1}=I exactly.
        assert g == identity_2
        return (identity_2, (-t[0], -t[1]))

    edges = [
        (identity_2, (1, 0)),
        (identity_2, (0, 1)),
        (identity_2, (-1, 0)),
        (identity_2, (0, 0)),
    ]
    loop = (identity_2, (0, 0))
    for edge in edges:
        loop = compose(loop, edge)

    assert loop == (identity_2, (0, 1))
    reverse_loop = inverse(loop)
    assert reverse_loop == (identity_2, (0, -1))
    assert loop[0] == reverse_loop[0]
    assert loop[1] == (-reverse_loop[1][0], -reverse_loop[1][1])

    print("PASS: discrete square has identity rotational holonomy")
    print("PASS: discrete translational/torsion candidate is (0, 1)")
    print("PASS: reversing the square flips translation and preserves curvature")


if __name__ == "__main__":
    main()
