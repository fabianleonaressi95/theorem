"""Rank-124 lattice-volume enclosure for the Q6-D5 Wilson fibre.

Unlike the ambient-Z^192 shell count, this bound uses the actual rank-124
integer edge-flux lattice.  A centred fundamental parallelotope of an LLL
basis tiles its 124-dimensional span.  Every point in the parallelotope is
within the covering-radius upper bound R of its lattice centre.  Thus the
number of fibre vectors with edge-l1 norm s is bounded by the 124-ball
volume at radius s+R divided by the lattice covolume.

All lattice, Gram, determinant, and LLL-transform checks are exact.  The
tail arithmetic uses outward-safe analytic upper bounds (22/7 > pi) and
log-domain floating evaluation; this is a mathematical majorant, not a
directed-rounding interval certificate.
"""
from __future__ import annotations

import math
import sympy as sp

from src.rgs_q6_d5_saturated_kernel_bounds import (
    build_q6_d5_saturated_integer_kernel,
)
from src.rgs_q6_u1_character_electric_flux import build_q6_integer_cycle_basis


def build_q6_d5_rank124_reduced_edge_lattice() -> dict:
    """Build an exact LLL-reduced row basis of the complete rank-124 edge lattice."""
    kernel = build_q6_d5_saturated_integer_kernel()
    cycles = sp.Matrix(build_q6_integer_cycle_basis().tolist())
    if cycles.shape != (129, 192) or cycles.rank() != 129:
        raise ArithmeticError("integer cycle map must be injective on Z^129")
    original = kernel["kernel_basis"] * cycles
    if original.shape != (124, 192) or original.rank() != 124:
        raise ArithmeticError("edge-flux image must have rank 124")
    reduced, transform = original.lll_transform(delta=sp.Rational(3, 4))
    if transform.shape != (124, 124):
        raise ArithmeticError("LLL transform has incorrect shape")
    determinant_transform = sp.factor(transform.det())
    if determinant_transform not in (sp.Integer(1), sp.Integer(-1)):
        raise ArithmeticError("LLL row transform is not unimodular")
    if transform * original != reduced:
        raise ArithmeticError("LLL transform identity failed")
    if reduced.rank() != 124 or reduced * reduced.T != (reduced * reduced.T).T:
        raise ArithmeticError("reduced edge lattice has invalid rank or Gram symmetry")

    gram = reduced * reduced.T
    gram_det = sp.factor(gram.det())
    if not gram_det.is_Integer or gram_det <= 0:
        raise ArithmeticError("edge-lattice Gram determinant is not a positive integer")

    # Two exact upper bounds for the centred parallelotope radius:
    # (i) triangle inequality: R <= 1/2 sum_i ||b_i||;
    # (ii) spectral/Gershgorin: ||B^T t||^2 <= ||G||_infinity ||t||^2
    # with |t_i|<=1/2, hence 2R <= ceil(sqrt(124*max_row_sum(|G|))).
    # Take the smaller integer upper bound.
    triangle_radius_twice = 0
    # R = 1/2 sum_i ||b_i|| is an exact covering-radius upper bound
    # for the centred fundamental parallelotope.
    radius_twice = 0
    row_norm_squares = []
    for row in reduced.tolist():
        norm2 = sum(int(value) ** 2 for value in row)
        row_norm_squares.append(norm2)
        root_floor = math.isqrt(norm2)
        ceil_root = root_floor if root_floor * root_floor == norm2 else root_floor + 1
        triangle_radius_twice += ceil_root
    max_gram_abs_row_sum = max(
        sum(abs(int(value)) for value in gram.row(i))
        for i in range(124)
    )
    spectral_radius_square_bound = 124 * max_gram_abs_row_sum
    spectral_root_floor = math.isqrt(spectral_radius_square_bound)
    spectral_radius_twice = (
        spectral_root_floor if spectral_root_floor * spectral_root_floor == spectral_radius_square_bound
        else spectral_root_floor + 1
    )
    radius_twice = min(triangle_radius_twice, spectral_radius_twice)
        radius_twice += ceil_root

    # floor(sqrt(det Gram)) is a positive exact lower bound on covolume.
    covolume_lower = math.isqrt(int(gram_det))
    if covolume_lower < 1:
        raise ArithmeticError("invalid covolume lower bound")

    return {
        "original_basis": original,
        "reduced_basis": reduced,
        "unimodular_transform": transform,
        "gram": gram,
        "gram_determinant": gram_det,
        "radius_twice": radius_twice,
        "triangle_radius_twice": triangle_radius_twice,
        "spectral_radius_twice": spectral_radius_twice,
        "max_gram_abs_row_sum": max_gram_abs_row_sum,
        "covolume_lower": covolume_lower,
        "row_norm_squares": row_norm_squares,
        "checks": {
            "cycle_map_injective": cycles.rank() == 129,
            "edge_lattice_rank_124": original.rank() == 124,
            "lll_transform_unimodular": determinant_transform in (1, -1),
            "lll_transform_identity": transform * original == reduced,
            "reduced_basis_rank_124": reduced.rank() == 124,
            "gram_positive_determinant": gram_det > 0,
            "covolume_lower_positive": covolume_lower >= 1,
        },
    }


def _log_rank124_shell_bound(beta: float, shell: int,
                             radius_twice: int,
                             covolume_lower: int) -> float:
    """Log bound for the Wilson mass on the exact fibre lattice at l1=s."""
    if shell < 0:
        return -math.inf
    # N_s <= vol(B_124(s+R))/covol(L), R=radius_twice/2.
    # vol(B_124(r)) = pi^62 r^124 / 62! < (22/7)^62 r^124 / 62!.
    log_count = (
        62.0 * math.log(22.0 / 7.0)
        - math.lgamma(63.0)
        - math.log(covolume_lower)
        + 124.0 * (math.log(2 * shell + radius_twice) - math.log(2.0))
    )
    # Bessel product <= (96 beta)^s/s!.
    log_weight = shell * math.log(96.0 * beta) - math.lgamma(shell + 1.0)
    return log_count + log_weight


def q6_d5_rank124_lattice_tail_bound(beta_time: float, min_edge_l1: int,
                                      lattice_data: dict | None = None) -> dict:
    """Certified analytic upper bound using the actual rank-124 fibre lattice.

    The bound counts lattice points using disjoint translates of a centred
    fundamental parallelotope.  It is independent of the ambient-Z^192
    shell-count bound and can be compared against it.
    """
    beta = float(beta_time)
    cutoff = int(min_edge_l1)
    if not math.isfinite(beta) or beta <= 0 or cutoff < 0:
        raise ValueError("beta_time must be positive finite and cutoff nonnegative")
    data = build_q6_d5_rank124_reduced_edge_lattice() if lattice_data is None else lattice_data
    r2 = int(data["radius_twice"])
    covol = int(data["covolume_lower"])
    if r2 <= 0 or covol <= 0:
        raise ValueError("invalid exact lattice geometry")

    def log_ratio(shell: int) -> float:
        # ratio b_(s+1)/b_s for b_s=C(s+R)^124(96 beta)^s/s!
        return (
            math.log(96.0 * beta) - math.log(shell + 1.0)
            + 124.0 * (
                math.log(2 * (shell + 1) + r2)
                - math.log(2 * shell + r2)
            )
        )

    start = cutoff
    while log_ratio(start) >= 0.0:
        start += 1
    log_terms = [
        _log_rank124_shell_bound(beta, shell, r2, covol)
        for shell in range(cutoff, start)
    ]
    ratio = math.exp(log_ratio(start))
    log_geometric_tail = (
        _log_rank124_shell_bound(beta, start, r2, covol)
        - math.log1p(-ratio)
    )
    log_terms.append(log_geometric_tail)
    maximum = max(log_terms)
    log_bound = maximum + math.log(sum(math.exp(value - maximum) for value in log_terms))
    return {
        "bound_method": "actual_rank124_edge_lattice_fundamental_parallelotope_volume",
        "beta_time": beta,
        "first_omitted_edge_l1_shell": cutoff,
        "geometric_start_shell": start,
        "geometric_ratio": ratio,
        "rank": 124,
        "ambient_edge_dimension": 192,
        "fundamental_parallelotope_radius_upper": f"{r2}/2",
        "covolume_lower_bound": str(covol),
        "gram_determinant_exact": str(data["gram_determinant"]),
        "log_upper_bound": log_bound,
        "upper_bound": math.exp(log_bound) if -745.0 < log_bound < 709.0 else None,
        "arithmetic_status": "analytic majorant; log evaluation in float64, not directed-rounding interval arithmetic",
        "proof_components": [
            "exact rank-124 integer edge-flux lattice basis",
            "exact unimodular LLL row transformation",
            "exact Gram determinant and positive covolume lower bound",
            "fundamental parallelotope tiles the lattice span",
            "each cell lies within radius R of its lattice point",
            "124-dimensional ball volume bounds lattice point count",
            "normalized Bessel factorial majorant",
            "geometric bound for the remaining shell series",
        ],
    }
