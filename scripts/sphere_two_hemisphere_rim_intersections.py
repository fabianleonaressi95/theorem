#!/usr/bin/env python3
"""Numerical projected-rim experiment for two separately moved hemispheres.

Requires numpy and scipy. The sphere is cut at z=0 first; the lower hemisphere
is then rigidly moved. Its equatorial rim projects to an ellipse. Intersections
are solved in the two curve parameters, and both projected and 3-D residuals
are reported so projection crossings are not mistaken for physical contacts.
"""
from __future__ import annotations

import argparse
import json
import math
from dataclasses import asdict, dataclass

import numpy as np
from scipy.optimize import root


def rot_x(a: float) -> np.ndarray:
    c, s = math.cos(a), math.sin(a)
    return np.array([[1, 0, 0], [0, c, -s], [0, s, c]], float)


def rot_y(a: float) -> np.ndarray:
    c, s = math.cos(a), math.sin(a)
    return np.array([[c, 0, s], [0, 1, 0], [-s, 0, c]], float)


def rot_z(a: float) -> np.ndarray:
    c, s = math.cos(a), math.sin(a)
    return np.array([[c, -s, 0], [s, c, 0], [0, 0, 1]], float)


@dataclass
class Hit:
    t_upper: float
    t_lower: float
    xy: list[float]
    projected_residual: float
    spatial_rim_gap: float
    signed_triangle_area: float
    side_lengths: list[float]
    angles_rad: list[float]
    quadrant: str


def angle_at(a: np.ndarray, b: np.ndarray, c: np.ndarray) -> float:
    u, v = a - b, c - b
    den = np.linalg.norm(u) * np.linalg.norm(v)
    if den == 0:
        return float("nan")
    return math.acos(float(np.clip(np.dot(u, v) / den, -1.0, 1.0)))


def curve(t: float, center: np.ndarray, u: np.ndarray, v: np.ndarray) -> np.ndarray:
    return center + u * math.cos(t) + v * math.sin(t)


def solve_projected_intersections(
    R: float = 1.0, translation=(0.8, 0.0, 0.0),
    angles=(0.0, 0.0, 0.0), grid: int = 18, tol: float = 1e-8,
) -> dict:
    """Return isolated intersections of projected equatorial rims.

    angles=(alpha,beta,gamma), Q=Rz(gamma) Ry(beta) Rx(alpha).
    """
    if R <= 0 or grid < 4:
        raise ValueError("R must be positive and grid >= 4")
    c = np.asarray(translation, float)
    if c.shape != (3,):
        raise ValueError("translation must have three components")
    alpha, beta, gamma = map(float, angles)
    Q = rot_z(gamma) @ rot_y(beta) @ rot_x(alpha)

    # Upper hemisphere is fixed. Lower hemisphere is moved rigidly.
    center_a = np.zeros(3)
    u_a, v_a = R * np.array([1., 0., 0.]), R * np.array([0., 1., 0.])
    center_b = c
    u_b, v_b = R * Q[:, 0], R * Q[:, 1]

    # Orthographic projection P(x,y,z)=(x,y).
    A = np.array([center_a[:2], u_a[:2], v_a[:2]])
    B = np.array([center_b[:2], u_b[:2], v_b[:2]])

    def f(ts):
        ta, tb = ts
        return curve(ta, *A) - curve(tb, *B)

    roots = []
    for ta0 in np.linspace(0, 2 * math.pi, grid, endpoint=False):
        for tb0 in np.linspace(0, 2 * math.pi, grid, endpoint=False):
            sol = root(f, [ta0, tb0], method="hybr")
            if not sol.success or np.linalg.norm(f(sol.x)) > tol:
                continue
            ta, tb = np.mod(sol.x, 2 * math.pi)
            if all(abs(np.angle(np.exp(1j * (ta - x[0])))) > 1e-6 or
                   abs(np.angle(np.exp(1j * (tb - x[1])))) > 1e-6 for x in roots):
                roots.append((float(ta), float(tb)))

    hits = []
    o_a, o_b = A[0], B[0]
    for ta, tb in sorted(roots):
        pa3 = curve(ta, center_a, u_a, v_a)
        pb3 = curve(tb, center_b, u_b, v_b)
        pa, pb = pa3[:2], pb3[:2]
        p = 0.5 * (pa + pb)
        base = float(np.linalg.norm(o_b - o_a))
        s1, s2 = float(np.linalg.norm(p - o_b)), float(np.linalg.norm(p - o_a))
        signed_area = 0.5 * float(np.cross(o_b - o_a, p - o_a))
        angles_out = [angle_at(o_b, o_a, p), angle_at(o_a, o_b, p),
                      angle_at(o_a, p, o_b)]
        x, y = p
        quadrant = ("+" if x >= 0 else "-") + ("+" if y >= 0 else "-")
        hits.append(Hit(
            ta, tb, p.tolist(), float(np.linalg.norm(pa - pb)),
            float(np.linalg.norm(pa3 - pb3)), signed_area,
            [base, s1, s2], angles_out, quadrant,
        ))

    # Coincident projected circles are a non-isolated intersection case.
    coincident = (np.linalg.norm(c[:2]) < tol and
                  np.linalg.norm(A[1] - B[1]) < tol and
                  np.linalg.norm(A[2] - B[2]) < tol)
    return {
        "status": "DEGENERATE_NON_ISOLATED" if coincident else "NUMERIC",
        "radius": R, "translation": c.tolist(), "euler_xyz": [alpha, beta, gamma],
        "rotation_convention": "Q=Rz(gamma)@Ry(beta)@Rx(alpha)",
        "projection": "orthographic xy",
        "intersection_count": None if coincident else len(hits),
        "hits": [] if coincident else [asdict(h) for h in hits],
        "note": "Projected crossings are not 3D contacts unless spatial_rim_gap <= tol.",
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--radius", type=float, default=1.0)
    ap.add_argument("--translation", type=float, nargs=3, default=(0.8, 0.0, 0.0))
    ap.add_argument("--angles", type=float, nargs=3, default=(0.0, 0.0, 0.0),
                    help="Euler angles alpha beta gamma in radians")
    ap.add_argument("--grid", type=int, default=18)
    args = ap.parse_args()
    print(json.dumps(solve_projected_intersections(
        args.radius, args.translation, args.angles, args.grid), indent=2))


if __name__ == "__main__":
    main()
