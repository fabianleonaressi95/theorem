#!/usr/bin/env python3
"""Compare BGTD dual-star holonomies with the three C7 Fourier angles.

This is a numerical obstruction/compatibility audit, not a claimed connection
isomorphism: the Fano model is primal (vertex-edge-face), whereas BGTD angles
are transports between adjacent primal faces along dual edges.
"""
import json
import math
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BGTD_SCRIPT = ROOT / "scripts" / "audits" / "q6_b7_bgtd_connection_spectrum.py"
TOL = 1e-8
TAU = 2.0 * math.pi


def principal(x):
    return (x + math.pi) % TAU - math.pi


def circular_distance(a, b):
    return abs(principal(a - b))


def main():
    raw = subprocess.check_output([sys.executable, str(BGTD_SCRIPT)], text=True)
    data = json.loads(raw)
    alpha = data["angles_radians"]
    assert len(alpha) == 21

    # Edge order e_0..e_6, a_0..a_6, b_0..b_6.
    e, a, b = alpha[:7], alpha[7:14], alpha[14:21]

    # Dual-star holonomy angles from the actual face-adjacency transports:
    # U_{i-1}->U_i across a_i, U_i->L_i across e_i,
    # L_i->L_{i-1} across b_i, and L_{i-1}->U_{i-1} across e_{i-1}.
    stars = {
        "A": principal(sum(a)),
        "B": principal(sum(b)),
    }
    for i in range(7):
        im1 = (i - 1) % 7
        stars[f"v{i}"] = principal(e[im1] - e[i] + a[i] + b[i])

    # The Fano cyclic model has one face holonomy P; on Fourier sector E_k
    # its real 2D holonomy is rotation by +/-2*pi*k/7.
    targets = {
        f"E{k}": [principal(TAU * k / 7), principal(-TAU * k / 7)]
        for k in (1, 2, 3)
    }
    distances = {
        name: {
            sector: min(circular_distance(angle, t) for t in pair)
            for sector, pair in targets.items()
        }
        for name, angle in stars.items()
    }
    sector_max = {
        sector: max(distances[name][sector] for name in stars)
        for sector in targets
    }
    classwise_best = {
        "apices_A_B": min(
            targets,
            key=lambda sector: max(distances[name][sector] for name in ("A", "B")),
        ),
        "equatorial_vertices": min(
            targets,
            key=lambda sector: max(distances[f"v{i}"][sector] for i in range(7)),
        ),
    }

    # Rotational symmetry diagnostic: each edge family should be constant
    # modulo 2*pi on the regular heptagonal geometry.
    family_spread = {
        "equator_e": max(circular_distance(x, e[0]) for x in e),
        "upper_spokes_a": max(circular_distance(x, a[0]) for x in a),
        "lower_spokes_b": max(circular_distance(x, b[0]) for x in b),
    }

    best_sector = min(sector_max, key=sector_max.get)
    best_error = sector_max[best_sector]
    result = {
        "audit": "Q6_B7_BGTD_FOURIER_HOLONOMY_COMPARISON",
        "status": "NUMERIC_DIAGNOSTIC",
        "input": "BGTD Levi-Civita alpha from q6_b7_bgtd_connection_spectrum.py",
        "orientation": "derived from face_adj: U_(i-1)->U_i->L_i->L_(i-1)->U_(i-1)",
        "bgtd_dual_star_holonomies_radians": stars,
        "bgtd_dual_star_holonomies_degrees": {
            name: angle * 180.0 / math.pi for name, angle in stars.items()
        },
        "fourier_candidate_angles_radians": targets,
        "circular_distance_by_star_and_sector_radians": distances,
        "max_circular_distance_by_sector_radians": sector_max,
        "best_sector_by_star_family": classwise_best,
        "best_candidate_sector": best_sector,
        "best_candidate_max_distance_radians": best_error,
        "edge_family_cyclic_spread_radians": family_spread,
        "base_cell_warning": (
            "Fano holonomies are indexed by 14 primal triangular faces; "
            "BGTD holonomies here are indexed by 9 dual vertex stars. "
            "This comparison is a necessary-angle diagnostic, not a "
            "base-complex-preserving equivalence test."
        ),
        "conclusion": (
            "NO_MATCH_WITHIN_TOLERANCE"
            if best_error > TOL
            else "ANGLE_MATCH_ONLY_NOT_AN_INTERTWINER"
        ),
    }
    print(json.dumps(result, indent=2, sort_keys=True))
    assert max(family_spread.values()) < 1e-7, (
        "Unexpected loss of cyclic symmetry in the regular-heptagon BGTD angles"
    )


if __name__ == "__main__":
    main()
