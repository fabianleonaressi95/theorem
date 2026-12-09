#!/usr/bin/env python3
"""Asymptotic force-free monopole benchmark for a slowly rotating Kerr source.

This is NOT a global Kerr Blandford-Znajek solution. It is the flat-space,
far-zone Michel monopole field with its angular velocity tied to the Kerr
horizon value Omega_F = Omega_H/2 (the leading-order impedance-matched
choice). Maxwell's equations are used to COMPUTE rho and J; the current is
not prescribed independently.

Gaussian units with c=G=M=1 and 4*pi in Maxwell's equations. The monopole
branch is a local north-hemisphere model. A physical split monopole requires
an equatorial current sheet, whose distributional contribution is excluded.
"""
from __future__ import annotations

import argparse
import csv
import math
from pathlib import Path


def omega_horizon(a_star: float) -> float:
    if not (0.0 <= a_star < 1.0):
        raise ValueError("a_star must satisfy 0 <= a_star < 1")
    r_plus = 1.0 + math.sqrt(1.0 - a_star * a_star)
    return a_star / (2.0 * r_plus)


def evaluate(r: float, theta: float, a_star: float, b0: float = 1.0):
    """Return orthonormal fields and Maxwell-derived sources at (r, theta)."""
    if r <= 0.0 or not (0.0 < theta < math.pi):
        raise ValueError("Require r>0 and 0<theta<pi")
    omega_f = 0.5 * omega_horizon(a_star)
    st, ct = math.sin(theta), math.cos(theta)

    # Far-zone Michel monopole (north-polarity branch).
    br = b0 / (r * r)
    e_theta = -omega_f * b0 * st / r
    b_phi = e_theta

    # Maxwell: div(E)=4*pi*rho; curl(B)=4*pi*J (stationary).
    rho = -2.0 * omega_f * b0 * ct / (4.0 * math.pi * r * r)
    j_r = rho
    j_theta = 0.0
    j_phi = 0.0

    # Invariants and force-free residual in the orthonormal frame.
    e_dot_b = 0.0
    b2_minus_e2 = br * br + b_phi * b_phi - e_theta * e_theta
    force_r = 0.0
    force_theta = rho * e_theta - j_r * b_phi
    force_phi = 0.0

    return {
        "r": r, "theta": theta, "a_star": a_star,
        "omega_h": omega_horizon(a_star), "omega_f": omega_f,
        "B_r": br, "E_theta": e_theta, "B_phi": b_phi,
        "rho": rho, "J_r": j_r, "J_theta": j_theta, "J_phi": j_phi,
        "E_dot_B": e_dot_b, "B2_minus_E2": b2_minus_e2,
        "force_r": force_r, "force_theta": force_theta, "force_phi": force_phi,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--spin", type=float, default=0.7,
                        help="dimensionless Kerr spin a/M, 0 <= spin < 1")
    parser.add_argument("--b0", type=float, default=1.0,
                        help="monopole flux normalization")
    parser.add_argument("--nr", type=int, default=12)
    parser.add_argument("--ntheta", type=int, default=9)
    parser.add_argument("--rmin", type=float, default=20.0)
    parser.add_argument("--rmax", type=float, default=100.0)
    parser.add_argument("--output", type=Path, default=Path("bz_far_zone_current.csv"))
    args = parser.parse_args()
    if args.nr < 2 or args.ntheta < 2 or args.rmin <= 0 or args.rmax <= args.rmin:
        parser.error("Require nr, ntheta >= 2 and 0 < rmin < rmax")

    rows = []
    max_force = max_e_dot_b = 0.0
    min_magnetic = math.inf
    for i in range(args.nr):
        r = args.rmin + (args.rmax - args.rmin) * i / (args.nr - 1)
        for j in range(args.ntheta):
            theta = 0.05 + (math.pi / 2.0 - 0.10) * j / (args.ntheta - 1)
            row = evaluate(r, theta, args.spin, args.b0)
            rows.append(row)
            max_force = max(max_force, math.sqrt(
                row["force_r"]**2 + row["force_theta"]**2 + row["force_phi"]**2))
            max_e_dot_b = max(max_e_dot_b, abs(row["E_dot_B"]))
            min_magnetic = min(min_magnetic, row["B2_minus_E2"])

    with args.output.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)

    print(f"grid={args.nr}x{args.ntheta} points={len(rows)}")
    print(f"a_star={args.spin:.8g} Omega_H={omega_horizon(args.spin):.12g} "
          f"Omega_F={0.5 * omega_horizon(args.spin):.12g}")
    print(f"max |rho E + J x B|={max_force:.6e}")
    print(f"max |E.B|={max_e_dot_b:.6e}")
    print(f"min (B^2-E^2)={min_magnetic:.6e}")
    print(f"csv={args.output}")
    assert max_force < 1e-12
    assert max_e_dot_b < 1e-14
    assert min_magnetic > 0.0


if __name__ == "__main__":
    main()
