#!/usr/bin/env python3
"""Verification of the binocular block — MODELLO DA VERIFICARE M2–M7.

Deck: "Dalla Vesica Piscis alla percezione dello spazio-tempo",
Parte III (due occhi) + Parte IV (Zernike).

Model: pinhole eyes at E_L=(-b/2,0,0), E_R=(+b/2,0,0), both
gazing at fixation F=(0,0,D).  For a scene point P the retinal
coordinate in eye E is the perspective projection onto the plane
through E perpendicular to the gaze direction:

    x_E(P) = ((P-E).u) / ((P-E).g)        [units of focal length]

with g the unit gaze vector and u a unit vector in the image
plane pointing toward increasing x (world x projected).

Checks
------
A. Convergence:  theta = 2*atan(b/(2D))  claimed EXACT for F on
   the perpendicular bisector.
B. Disparity:    delta = x_L - x_R is zero at F; linearized law
   delta ~ b*(1/Z_P - 1/D) checked numerically; zero locus vs the
   Vieth-Mueller circle (through E_L, E_R, F) measured.
C. Weighted fusion P = w_L P_L + w_R P_R, w_L+w_R=1: convexity.
D. Zernike "7 modes per channel": enumerate Noll-indexed modes
   and test which natural truncations yield 7.
"""
import json
from pathlib import Path

import numpy as np

OUT = Path(__file__).resolve().parent.parent / "audits" / "SPACETIME_BINOCULAR.json"

B = 0.065      # interpupillary distance [m]
D = 2.0        # fixation distance [m]
E_L = np.array([-B / 2, 0.0, 0.0])
E_R = np.array([+B / 2, 0.0, 0.0])
F = np.array([0.0, 0.0, D])


def gaze(E, target):
    g = target - E
    return g / np.linalg.norm(g)


def image_coords(E, g, P):
    """Retinal (x,y) of P in eye at E gazing along g, focal units."""
    # image-plane basis: u ~ world-x projected perp to g, v = g x u
    xh = np.array([1.0, 0.0, 0.0])
    u = xh - np.dot(xh, g) * g
    nu = np.linalg.norm(u)
    if nu < 1e-12:
        u = np.array([0.0, 1.0, 0.0]) - np.dot(np.array([0.0, 1.0, 0.0]), g) * g
        nu = np.linalg.norm(u)
    u /= nu
    v = np.cross(g, u)
    w = P - E
    depth = np.dot(w, g)
    return np.array([np.dot(w, u) / depth, np.dot(w, v) / depth])


def disparity(P):
    gL, gR = gaze(E_L, F), gaze(E_R, F)
    return image_coords(E_L, gL, P)[0] - image_coords(E_R, gR, P)[0]


def main():
    res = {}

    # ---------- A. convergence angle ----------
    gL, gR = gaze(E_L, F), gaze(E_R, F)
    theta_exact = float(np.arccos(np.dot(gL, gR)))
    theta_claim = 2.0 * np.arctan(B / (2.0 * D))
    res["convergence"] = {
        "theta_numerical": theta_exact,
        "theta_formula_2atan_b2D": theta_claim,
        "abs_diff": abs(theta_exact - theta_claim),
        "status": "EXACT" if abs(theta_exact - theta_claim) < 1e-12 else "NUMERIC",
    }

    # ---------- B. disparity ----------
    res["disparity_at_fixation"] = float(disparity(F))

    # linearized law: delta ~ k*(1/Z_P - 1/D) for lateral offset x
    xs = np.linspace(-0.5, 0.5, 21)
    deltas = np.array([disparity(np.array([x, 0.0, 3.0])) for x in xs])
    # fit delta = a + c*(1/3 - 1/D)*x?  Instead check antisymmetry and
    # proportionality to depth difference at fixed x.
    zs = np.linspace(1.0, 5.0, 41)
    d_z = np.array([disparity(np.array([0.1, 0.0, z])) for z in zs])
    inv_z = 1.0 / zs
    # linear fit d_z vs (1/z - 1/D)
    A = np.vstack([inv_z - 1.0 / D, np.ones_like(inv_z)]).T
    coef, *_ = np.linalg.lstsq(A, d_z, rcond=None)
    pred = A @ coef
    res["disparity_depth_law"] = {
        "slope_vs_inv_depth": float(coef[0]),
        "intercept": float(coef[1]),
        "max_abs_residual": float(np.max(np.abs(d_z - pred))),
        "note": "delta ~ slope*(1/Z_P - 1/D) + const; const ~ 0 expected",
    }

    # zero locus vs Vieth-Mueller circle through E_L,E_R,F
    # circle through 3 points in the y=0 plane
    def circle_through(p1, p2, p3):
        ax, ay = p1[0], p1[2]
        bx, by = p2[0], p2[2]
        cx, cy = p3[0], p3[2]
        d = 2 * (ax * (by - cy) + bx * (cy - ay) + cx * (ay - by))
        ux = ((ax**2 + ay**2) * (by - cy) + (bx**2 + by**2) * (cy - ay)
              + (cx**2 + cy**2) * (ay - by)) / d
        uy = ((ax**2 + ay**2) * (cx - bx) + (bx**2 + by**2) * (ax - cx)
              + (cx**2 + cy**2) * (bx - ax)) / d
        r = np.hypot(ax - ux, ay - uy)
        return np.array([ux, uy]), r

    (cx, cz), r_vm = circle_through(E_L, E_R, F)
    # sample the circle arc in front of the eyes and measure |delta|
    th = np.linspace(np.arctan2(F[2] - cz, F[0] - cx),
                     np.arctan2(E_L[2] - cz, E_L[0] - cx), 200)
    pts = np.stack([cx + r_vm * np.cos(th),
                    np.zeros_like(th),
                    cz + r_vm * np.sin(th)], axis=1)
    pts = pts[(pts[:, 2] > 0.2) & (np.abs(pts[:, 0]) < 3.0)]
    d_vm = np.array([abs(disparity(p)) for p in pts])
    res["vieth_mueller"] = {
        "circle_center_xz": [float(cx), float(cz)],
        "radius": float(r_vm),
        "max_abs_disparity_on_circle": float(np.max(d_vm)),
        "mean_abs_disparity_on_circle": float(np.mean(d_vm)),
        "note": "geometric horopter approx; true zero-disparity locus "
                "deviates slightly (empirical horopter effect)",
    }

    # ---------- C. weighted fusion convexity ----------
    rng = np.random.default_rng(0)
    PL = rng.normal(size=(3, 50))
    PR = rng.normal(size=(3, 50))
    w = rng.random(50)
    Pmix = (1 - w)[None, :] * PL + w[None, :] * PR
    # Pmix must be a convex combination row-wise: check each column
    # lies on segment PL[:,i]-PR[:,i]
    t = ((Pmix - PL) * (PR - PL)).sum(0) / ((PR - PL) ** 2).sum(0)
    rec = PL + t[None, :] * (PR - PL)
    res["weighted_fusion"] = {
        "max_reconstruction_error": float(np.max(np.abs(Pmix - rec))),
        "status": "EXACT" if np.max(np.abs(Pmix - rec)) < 1e-12 else "FAIL",
        "note": "convex combination stays on segment; w in [0,1] "
                "guaranteed by w_L+w_R=1, w_i>=0 assumption",
    }

    # ---------- D. Zernike "7 modes" ----------
    # Noll ordering: index j -> (n,|m|,sign). Count modes by radial
    # degree n and by Noll index.
    def noll_modes(nmax):
        modes = []
        j = 1
        for n in range(nmax + 1):
            for m_abs in range(n % 2, n + 1, 2):
                cnt = 1 if m_abs == 0 else 2
                for _ in range(cnt):
                    modes.append((j, n, m_abs))
                    j += 1
        return modes

    modes = noll_modes(6)
    by_n = {}
    for _, n, _ in modes:
        by_n[n] = by_n.get(n, 0) + 1
    cumulative = {}
    tot = 0
    for n in sorted(by_n):
        tot += by_n[n]
        cumulative[n] = tot
    res["zernike_7"] = {
        "modes_by_radial_order": by_n,
        "cumulative_incl_piston": cumulative,
        "candidates_for_7": {
            "n<=2_incl_piston": cumulative.get(2),
            "n<=2_excl_piston": (cumulative.get(2) or 0) - 1,
            "first_7_noll": 7,
            "n<=3_excl_piston": (cumulative.get(3) or 0) - 1,
        },
        "verdict": "No canonical truncation yields exactly 7 per "
                   "channel; '7' matches the Q6 sector count, not a "
                   "Zernike order. Truncation is a modeling choice.",
    }

    OUT.write_text(json.dumps(res, indent=2))
    print(json.dumps(res, indent=2))


if __name__ == "__main__":
    main()
