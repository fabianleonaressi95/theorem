#!/usr/bin/env python3
"""Generate the actual rank-124 lattice-volume tail report."""
from __future__ import annotations
import argparse, json, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from src.rgs_q6_d5_rank124_lattice_tail import build_q6_d5_rank124_reduced_edge_lattice, q6_d5_rank124_lattice_tail_bound, q6_d5_rank124_coordinate_projection_tail_bound, q6_d5_rank124_full_fiber_sum_upper_bound
from src.rgs_q6_d5_saturated_kernel_bounds import q6_d5_certified_fiber_tail_bound

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--beta-time", type=float, default=2.0)
    parser.add_argument("--edge-l1-cutoff", type=int, default=500)
    parser.add_argument("--output", type=Path, default=Path("reports/q6_d5_rank124_lattice_tail.json"))
    args = parser.parse_args()
    lattice = build_q6_d5_rank124_reduced_edge_lattice()
    cutoffs = sorted(set([0, 1, 2, 10, 100, 500, 1000, 2000, 5000, args.edge_l1_cutoff]))
    tail_bounds = {
        str(cutoff): q6_d5_rank124_lattice_tail_bound(args.beta_time, cutoff, lattice)
        for cutoff in cutoffs
    }
    rank124 = tail_bounds[str(args.edge_l1_cutoff)]
    coordinate_projection = {
        str(cutoff): q6_d5_rank124_coordinate_projection_tail_bound(
            args.beta_time, cutoff, dimension=124, edge_count=192
        )
        for cutoff in cutoffs
    }
    ambient = q6_d5_certified_fiber_tail_bound(args.beta_time, args.edge_l1_cutoff)
    full_fiber_sum_bound = q6_d5_rank124_full_fiber_sum_upper_bound(args.beta_time, 124, lattice)
    report = {
        "audit": "Q6_D5_RANK124_LATTICE_VOLUME_TAIL",
        "all_exact_lattice_checks_passed": all(lattice["checks"].values()),
        "lattice": {
            "rank": 124, "ambient_dimension": 192,
            "gram_determinant_exact": str(lattice["gram_determinant"]),
            "fundamental_parallelotope_radius_upper": f'{lattice["radius_twice"]}/2',
            "triangle_radius_twice": lattice["triangle_radius_twice"],
            "spectral_radius_twice": lattice["spectral_radius_twice"],
            "max_gram_abs_row_sum": lattice["max_gram_abs_row_sum"],
            "pivot_columns": lattice["pivot_columns"],
            "pivot_minor_determinant": str(lattice["pivot_minor_determinant"]),
            "covolume_lower_bound": str(lattice["covolume_lower"]),
            "checks": {key: bool(value) for key, value in lattice["checks"].items()},
            "row_norm_square_min": min(lattice["row_norm_squares"]),
            "row_norm_square_max": max(lattice["row_norm_squares"]),
        },
        "rank124_lattice_tail": rank124,
        "rank124_tail_sensitivity": tail_bounds,
        "rank124_coordinate_projection_tail": coordinate_projection[str(args.edge_l1_cutoff)],
        "rank124_coordinate_projection_sensitivity": coordinate_projection,
        "complete_fiber_sum_enclosure": full_fiber_sum_bound,
        "ambient_Z192_tail_comparison": {
            "log_upper_bound": ambient["log_upper_bound"],
            "bound_method": ambient["bound_method"],
        },
        "interpretation": "The exact pivot minor determinant is reported below; when it is +/-1, the selected 124-coordinate projection is a lattice isomorphism. The coordinate-projection majorant improves the ambient count at the tested beta/cutoff, but its absolute size and the finite partial sum still determine whether a complete certificate is practical. Logarithms are evaluated in float64, not directed-rounding interval arithmetic."
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(report, indent=2, sort_keys=True) + chr(10))
    print(json.dumps(report, indent=2, sort_keys=True))

if __name__ == "__main__":
    main()
