#!/usr/bin/env python3
"""Disparity-stratified binocular Q6 support/rank audit.

Uses the same fixed vesica geometry and target grid as audit_vesica_binary_completion.py.
The three regimes are empirical tertiles of |horizontal disparity| on that single
grid (not clinical/Panum categories). Primary encoding is (sgn h, sgn v, C1_sphere).
C6_band is reported only as a conditional sensitivity comparison.

The 49 interaction columns are the tensor products of 7 orthonormal contrasts
for the eight left-eye patterns and 7 for the eight right-eye patterns.
Their observed, centered rank is an identifiability diagnostic, not a change
to the exact algebraic dimension 7*7=49.
"""
import json
from pathlib import Path
import numpy as np

B, D = 0.065, 2.0
EL = np.array([-B / 2, 0.0, 0.0])
ER = np.array([B / 2, 0.0, 0.0])
F = np.array([0.0, 0.0, D])
R_FIX = float(np.linalg.norm(F - EL))
E1 = 0.17213258
OUT = Path(__file__).resolve().parent.parent / "audits" / "VESICA_DISPARITY_SUPPORT_RANK.json"


def unit(v):
    return v / np.linalg.norm(v)


def ray(p, e):
    return unit(p - e)


def deviations(p, e):
    u, f = ray(p, e), unit(F - e)
    h = np.arctan2(u[0], u[2]) - np.arctan2(f[0], f[2])
    v = np.arcsin(np.clip(u[1], -1, 1)) - np.arcsin(np.clip(f[1], -1, 1))
    return float(h), float(v)


def disparity(p):
    def a(e):
        return np.arctan2(ray(p, e)[0], ray(p, e)[2])
    def af(e):
        f = unit(F - e)
        return np.arctan2(f[0], f[2])
    return float((a(ER) - af(ER)) - (a(EL) - af(EL)))


def encode(p, third):
    h_l, v_l = deviations(p, EL)
    h_r, v_r = deviations(p, ER)
    if third == "C1_sphere":
        b3_l = int(np.linalg.norm(p - EL) <= R_FIX)
        b3_r = int(np.linalg.norm(p - ER) <= R_FIX)
    elif third == "C6_band":
        b3_l, b3_r = int(abs(h_l) <= E1), int(abs(h_r) <= E1)
    else:
        raise ValueError(third)
    return ((int(h_l > 0) * 4 + int(v_l > 0) * 2 + b3_l),
            (int(h_r > 0) * 4 + int(v_r > 0) * 2 + b3_r))


def helmert8():
    """8x7 orthonormal zero-sum contrast matrix."""
    h = np.zeros((8, 7), dtype=float)
    for j in range(1, 8):
        scale = np.sqrt(j * (j + 1))
        h[:j, j - 1] = 1.0 / scale
        h[j, j - 1] = -j / scale
    return h


def metrics(points, ds, third):
    pairs = [encode(p, third) for p in points]
    counts = {}
    for pair in pairs:
        counts[pair] = counts.get(pair, 0) + 1
    n = len(pairs)
    probs = np.asarray(list(counts.values()), dtype=float) / n
    entropy = float(-np.sum(probs * np.log2(probs)))
    # Joint empirical support and effective support exp(H).
    left = len({a for a, _ in pairs})
    right = len({b for _, b in pairs})
    H = helmert8()
    X = np.asarray([np.outer(H[a], H[b]).reshape(-1) for a, b in pairs])
    Xc = X - X.mean(axis=0, keepdims=True)
    s = np.linalg.svd(Xc, compute_uv=False)
    tol = max(Xc.shape) * np.finfo(float).eps * (s[0] if len(s) else 0.0)
    rank = int(np.sum(s > tol))
    nonzero = s[s > tol]
    # Report full singular spectrum to make numerical truncation auditable.
    return {
        "n_points": n,
        "joint_support": len(counts),
        "joint_support_fraction": len(counts) / 64.0,
        "left_pattern_support": left,
        "right_pattern_support": right,
        "joint_entropy_bits": entropy,
        "effective_joint_support_2_pow_H": float(2 ** entropy),
        "mixed_design_rank_centered": rank,
        "mixed_design_columns": 49,
        "mixed_design_rank_upper_bound_from_support": min(49, len(counts) - 1),
        "singular_values_49": [float(x) for x in s],
        "smallest_nonzero_singular_value": float(nonzero[-1]) if len(nonzero) else 0.0,
        "largest_singular_value": float(nonzero[0]) if len(nonzero) else 0.0,
        "condition_number_nonzero": float(nonzero[0] / nonzero[-1]) if len(nonzero) else None,
        "status": "NUMERIC",
    }


def main():
    xs = np.linspace(-0.45, 0.45, 25)
    ys = np.linspace(-0.30, 0.30, 17)
    zs = np.linspace(0.40, 4.00, 25)
    points = np.asarray([(x, y, z) for x in xs for y in ys for z in zs])
    ds = np.asarray([abs(disparity(p)) for p in points])
    order = np.argsort(ds, kind="mergesort")
    chunks = np.array_split(order, 3)
    labels = ("low_disparity_tertile", "intermediate_disparity_tertile",
              "high_disparity_tertile")
    regimes = {}
    for label, ix in zip(labels, chunks):
        pp, dd = points[ix], ds[ix]
        fixation_distance = np.linalg.norm(pp - F, axis=1)
        eccentricity = np.asarray([
            max(abs(deviations(p, EL)[0]), abs(deviations(p, EL)[1]),
                abs(deviations(p, ER)[0]), abs(deviations(p, ER)[1]))
            for p in pp
        ])
        regimes[label] = {
            "definition": "tertile of |horizontal disparity| on the common fixed grid",
            "abs_disparity_rad": {
                "min": float(dd.min()), "median": float(np.median(dd)),
                "max": float(dd.max()),
            },
            "fixation_distance_m": {
                "median": float(np.median(fixation_distance)),
                "min": float(fixation_distance.min()),
                "max": float(fixation_distance.max()),
            },
            "max_eye_angular_eccentricity_rad": {
                "median": float(np.median(eccentricity)),
                "min": float(eccentricity.min()),
                "max": float(eccentricity.max()),
            },
            "C1_sphere": metrics(pp, dd, "C1_sphere"),
            "C6_band_sensitivity": metrics(pp, dd, "C6_band"),
        }
    out = {
        "audit": "VESICA_DISPARITY_SUPPORT_RANK",
        "geometry": {"baseline_m": B, "fixation_depth_m": D,
                     "fixation_sphere_radius_m": R_FIX},
        "grid": {"shape": [25, 17, 25], "n_points": int(len(points)),
                 "x_range_m": [-0.45, 0.45], "y_range_m": [-0.30, 0.30],
                 "z_range_m": [0.40, 4.00]},
        "regime_method": "equal-count tertiles of absolute horizontal disparity; same points, same geometry, no parameter changes",
        "primary_encoding": "(sgn(h_E), sgn(v_E), C1_sphere_E)",
        "mixed_mode_definition": "49 columns = tensor product of 7 zero-sum orthonormal contrasts per eye over the 8 per-eye binary patterns",
        "interpretation": {
            "algebraic_q6": "EXACT_CERTIFICATE: F2^6 has 64 states and the 1+7+7+49 split; unchanged by this audit",
            "empirical_support_and_rank": "NUMERIC: finite-grid diagnostics only",
            "continuous_manifold_or_physiological_limit": "OPEN: not established by this synthetic grid",
            "rank_bound": "For m distinct joint states, centered design rank <= min(49,m-1); rank deficiency is non-identifiability on this sampled ensemble, not absence of algebraic modes",
        },
        "regimes": regimes,
    }
    OUT.write_text(json.dumps(out, indent=2) + "\n")
    print(json.dumps({k: v for k, v in out.items() if k != "regimes"}, indent=2))
    for label, result in regimes.items():
        print(label, json.dumps({
            "disparity": result["abs_disparity_rad"],
            "C1_support": result["C1_sphere"]["joint_support"],
            "C1_entropy_bits": result["C1_sphere"]["joint_entropy_bits"],
            "C1_rank": result["C1_sphere"]["mixed_design_rank_centered"],
            "C6_support": result["C6_band_sensitivity"]["joint_support"],
            "C6_rank": result["C6_band_sensitivity"]["mixed_design_rank_centered"],
        }))
    print("wrote", OUT)


if __name__ == "__main__":
    main()
