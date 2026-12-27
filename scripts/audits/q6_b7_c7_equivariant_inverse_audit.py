#!/usr/bin/env python3
"""C7-equivariant inverse holonomy fit for the common dual B7 cellulation.

The unknown SO(2) edge angles are constant on the three C7 edge orbits:
e_i -> x_e, a_i -> x_a, b_i -> x_b.  The oriented dual face boundaries
give h_A=7*x_a, h_B=7*x_b, h_v=x_a-x_e+x_b+x_e=x_a+x_b (mod 2*pi).

This is a numerical fit to the BGTD Levi-Civita holonomy classes, not an
exact identification of the underlying connections or their metrics.
"""
import json
import math
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BGTD = ROOT / "scripts" / "audits" / "q6_b7_bgtd_connection_spectrum.py"
N = 7
TAU = 2.0 * math.pi
TOL = 1e-8


def principal(x):
    return (x + math.pi) % TAU - math.pi


def dist(a, b):
    return abs(principal(a - b))


def main():
    data = json.loads(subprocess.check_output([sys.executable, str(BGTD)], text=True))
    alpha = data["angles_radians"]
    assert len(alpha) == 21
    e, a, b = alpha[:7], alpha[7:14], alpha[14:21]

    hA = principal(sum(a))
    hB = principal(sum(b))
    hv = [principal(a[i] - e[i] + b[i] + e[(i - 1) % N]) for i in range(N)]
    hV = hv[0]
    spread = max(dist(x, hV) for x in hv)

    # Necessary and sufficient congruence for a C7-invariant assignment:
    # 7*hV = hA+hB (mod 2*pi).  The integer lift below selects m=n=-1.
    congruence_residual = principal(N * hV - hA - hB)
    assert spread < TOL, "BGTD equatorial dual holonomies are not C7-constant"
    assert dist(hA, hB) < TOL, "upper/lower apex holonomies differ"
    assert abs(congruence_residual) < TOL, "C7-invariant inverse constraint fails"

    # Set x_e=0. Choose lifts x_a=(hA-2*pi)/7 and x_b=(hB-2*pi)/7.
    # This branch realizes h_v because the measured congruence lift is -4*pi.
    x_e = 0.0
    x_a = (hA - TAU) / N
    x_b = (hB - TAU) / N
    fitted = {
        "A": principal(N * x_a),
        "B": principal(N * x_b),
        "equatorial": principal(x_a - x_e + x_b + x_e),
    }
    target = {"A": hA, "B": hB, "equatorial": hV}
    errors = {key: dist(fitted[key], target[key]) for key in target}
    max_error = max(errors.values())
    assert max_error < TOL, "constructed C7-invariant edge assignment misses target holonomy"

    # Verify the same assignment on every one of the nine dual faces.
    all_face_holonomies = {
        "A": principal(sum([x_a] * N)),
        "B": principal(sum([x_b] * N)),
    }
    for i in range(N):
        all_face_holonomies[f"v{i}"] = principal(x_a - x_e + x_b + x_e)
    all_face_errors = {
        "A": dist(all_face_holonomies["A"], hA),
        "B": dist(all_face_holonomies["B"], hB),
        **{f"v{i}": dist(all_face_holonomies[f"v{i}"], hv[i]) for i in range(N)},
    }
    assert max(all_face_errors.values()) < TOL

    result = {
        "audit": "B7_C7_EQUIVARIANT_INVERSE_HOLONOMY_FIT",
        "status": "NUMERIC_DIAGNOSTIC_WITH_EXPLICIT_CONSTRUCTIVE_FIT",
        "edge_orbit_parameters_radians": {"x_e": x_e, "x_a": x_a, "x_b": x_b},
        "target_bgtd_holonomies_radians": {"A": hA, "B": hB, "equatorial": hV},
        "equatorial_bgtd_cyclic_spread_radians": spread,
        "c7_inverse_congruence": "7*h_equatorial = h_A + h_B (mod 2*pi)",
        "c7_inverse_congruence_residual_radians": congruence_residual,
        "fitted_holonomies_radians": fitted,
        "class_fit_errors_radians": errors,
        "all_nine_dual_faces_fit_errors_radians": all_face_errors,
        "max_fit_error_radians": max_error,
        "interpretation": (
            "A C7-invariant SO(2) edge assignment on the common dual 1-skeleton "
            "reproduces all nine BGTD dual-face holonomy angles within tolerance. "
            "This is a constructive holonomy match, not a proof of gauge equivalence "
            "of the full connections, sheaf differentials, metrics, or BBGN structures."
        ),
    }
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
