#!/usr/bin/env python3
"""Exact first-shell audit separating conjugate Eisenstein prime ideals.

Uses only Python's standard library. Elements a+b*w of Z[w], w^2+w+1=0,
are represented by integer pairs (a,b). The weighted theta series uses the
harmonic polynomial P(z)=z^6, invariant under the six Eisenstein units.
"""
from __future__ import annotations


def mul(x: tuple[int, int], y: tuple[int, int]) -> tuple[int, int]:
    a, b = x
    c, d = y
    # (a+b*w)(c+d*w), with w^2=-1-w.
    return (a*c - b*d, a*d + b*c - b*d)


def power(x: tuple[int, int], n: int) -> tuple[int, int]:
    out = (1, 0)
    for _ in range(n):
        out = mul(out, x)
    return out


def norm(x: tuple[int, int]) -> int:
    a, b = x
    return a*a - a*b + b*b


def main() -> None:
    w = (0, 1)
    one = (1, 0)
    pi = (2, -1)       # 2-w, norm 7
    pibar = (3, 1)     # 2-wbar = 3+w, norm 7

    assert norm(pi) == norm(pibar) == 7
    assert mul(pi, pibar) == (7, 0)  # (7)=(pi)(pibar)

    pi6 = power(pi, 6)
    pibar6 = power(pibar, 6)
    assert pi6 == (-323, -360)
    assert pibar6 == (37, 360)

    # Enumerate the norm-one shell of Z[w]; it consists exactly of the six units.
    shell = {(a, b) for a in range(-2, 3) for b in range(-2, 3)
             if norm((a, b)) == 1}
    assert len(shell) == 6
    units = {power((0, -1), j) for j in range(6)}  # -w has order 6
    assert shell == units
    assert all(power(u, 6) == one for u in units)

    # In p=pi*O, norm(pi*beta)=7*N(beta), so the first nonzero shell
    # is q^7 and its weighted coefficient is sum_{N(beta)=1}(pi*beta)^6.
    coeff_p = (6*pi6[0], 6*pi6[1])
    coeff_pbar = (6*pibar6[0], 6*pibar6[1])
    assert coeff_p == (-1938, -2160)
    assert coeff_pbar == (222, 2160)
    difference = (coeff_p[0] - coeff_pbar[0],
                 coeff_p[1] - coeff_pbar[1])
    assert difference == (-2160, -4320)
    # Since 1+2*w = i*sqrt(3), this is -2160*i*sqrt(3) != 0.
    assert difference == (-2160, -2160*2)

    # P(z)=z^6 is homogeneous of degree 6 and harmonic on R^2:
    # its real and imaginary parts are real/imaginary parts of a holomorphic
    # polynomial, hence satisfy the Cauchy-Riemann Laplace equation.
    print("T301-D exact weighted-theta audit: PASS")
    print(f"Norm(pi)=Norm(pibar)=7; pi*pibar={mul(pi, pibar)}")
    print(f"pi^6={pi6}; pibar^6={pibar6}")
    print(f"[q^7]Theta_(p,6)={coeff_p}")
    print(f"[q^7]Theta_(pbar,6)={coeff_pbar}")
    print(f"difference={difference} = -2160*(1+2*w) != 0")
    print("Harmonic degree 6 => weight 7; level 21 and character chi_-3.")


if __name__ == "__main__":
    main()
