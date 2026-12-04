"""Scrambled-Sobol diagnostic for the exact Q6-D5 annihilator-torus marginal.

The Fourier/Haar identity is exact; the randomized-QMC output is an empirical
estimate only, never a certified interval.  The sampler uses only genuinely
active torus coordinates: nontrivial finite SNF components plus the free torus
coordinates.  In the saturated Q6 instance all 124 invariant factors are 1,
so the Sobol dimension is 68, not the wasteful ambient dimension 192.
"""
from __future__ import annotations

import math
import numpy as np
import sympy as sp
from scipy.special import i0e
from scipy.stats import qmc
from sympy.polys.matrices import DomainMatrix
from sympy.polys.matrices.normalforms import smith_normal_decomp

from src.rgs_q6_d5_integer_fiber_quotient import build_q6_d5_rational_integer_quotient
from src.rgs_q6_d5_saturated_kernel_bounds import build_q6_d5_saturated_integer_kernel


def smith_torus_parameterization(lattice_basis):
    """For row lattice L, return SNF data for {x: L x=0 mod 2pi}."""
    lmat = sp.Matrix(lattice_basis)
    if lmat.rows >= lmat.cols or lmat.rank() != lmat.rows:
        raise ValueError("lattice basis must have full row rank and fewer rows than columns")
    dm = DomainMatrix.from_Matrix(lmat).convert_to(sp.ZZ)
    smith, left, right = smith_normal_decomp(dm)
    s, u, v = smith.to_Matrix(), left.to_Matrix(), right.to_Matrix()
    if u * lmat * v != s:
        raise ArithmeticError("Smith identity U*L*V=S failed")
    rank = lmat.rows
    invariants = [abs(int(s[i, i])) for i in range(rank)]
    if any(d == 0 for d in invariants):
        raise ArithmeticError("unexpected zero Smith invariant")
    return {
        "smith_form": s, "left_transform": u, "right_transform": v,
        "invariants": invariants, "rank": rank,
        "ambient_dimension": lmat.cols,
        "torus_dimension": lmat.cols-rank,
    }


def _active_sobol_dimension(invariants, torus_dimension: int) -> int:
    """Number of nontrivial component coordinates plus free torus coordinates."""
    return sum(int(d) > 1 for d in invariants) + int(torus_dimension)


def _wilson_log_scale(beta: float, ambient_dimension: int):
    log_i0 = beta + math.log(float(i0e(beta)))
    return ambient_dimension * (beta - log_i0)


def _scaled_vacuum_log_lower_bound(beta: float, ambient_dimension: int):
    """For the zero quotient class, log of the exact scaled lower bound W>=1."""
    return ambient_dimension * math.log(float(i0e(beta)))


def q6_d5_wilson_annihilator_torus_integral(
    representative=None, beta_time: float = 2.0, power: int = 10,
    scrambles: int = 8, seed: int = 20261204, quotient=None,
) -> dict:
    r"""Estimate the exact torus representation of the complete fibre sum.

    W_eff([c]) = integral_H exp(beta sum cos(x_e))/I0(beta)^192
                         * exp(-i (c C).x) dmu_Haar(x).
    H={x in T^192: ell.x=0 mod 2pi for every ell in L}, dim(H)=68.
    """
    beta = float(beta_time)
    if not math.isfinite(beta) or beta <= 0:
        raise ValueError("beta_time must be finite and positive")
    if not isinstance(power, int) or power < 4 or power > 20:
        raise ValueError("power must be an integer between 4 and 20")
    if not isinstance(scrambles, int) or scrambles < 2 or scrambles > 64:
        raise ValueError("scrambles must be an integer between 2 and 64")

    q = build_q6_d5_rational_integer_quotient() if quotient is None else quotient
    sat = build_q6_d5_saturated_integer_kernel()
    cycles = sp.Matrix(np.asarray(q["cycles"], dtype=np.int64).tolist())
    lattice = sat["kernel_basis"] * cycles
    snf = smith_torus_parameterization(lattice)

    c = np.zeros(129, dtype=np.int64) if representative is None else np.asarray(representative)
    if c.shape != (129,) or not np.all(np.isfinite(c)) or not np.all(c == np.rint(c)):
        raise ValueError("representative must be an integer vector of shape (129,)")
    c = c.astype(np.int64)
    n0 = np.asarray(
        (sp.Matrix(1, 129, list(map(int, c))) * cycles).tolist(),
        dtype=np.float64,
    ).reshape(192)

    v_exact = snf["right_transform"]
    max_v = max(abs(int(x)) for x in v_exact)
    if max_v > 2**52:
        raise ArithmeticError("Smith transform exceeds exact float integer range; QMC unsafe")
    if max(snf["invariants"]) > 2**52:
        raise ArithmeticError("Smith invariant exceeds exact float sampling range")
    v = np.asarray(v_exact.tolist(), dtype=np.float64)
    d = np.asarray(snf["invariants"], dtype=np.int64)
    rank, ambient = snf["rank"], snf["ambient_dimension"]
    free_dim = snf["torus_dimension"]
    component_indices = np.flatnonzero(d > 1)
    active_dim = _active_sobol_dimension(d, free_dim)
    if active_dim < 1:
        raise ArithmeticError("annihilator has no active torus coordinates")
    log_scale = _wilson_log_scale(beta, ambient)

    means = []
    for j in range(scrambles):
        sampler = qmc.Sobol(d=active_dim, scramble=True, seed=seed+j)
        u = sampler.random_base2(power)
        z = np.zeros((u.shape[0], ambient), dtype=np.float64)
        ncomp = len(component_indices)
        if ncomp:
            component_u = u[:, :ncomp]
            component_d = d[component_indices]
            discrete = np.floor(component_u * component_d[None, :]).astype(np.int64)
            z[:, component_indices] = 2.0 * math.pi * discrete / component_d[None, :]
        z[:, rank:] = 2.0 * math.pi * u[:, ncomp:]
        x = np.remainder(z @ v.T, 2.0 * math.pi)
        log_amp = beta * (np.sum(np.cos(x), axis=1) - ambient)
        amp = np.exp(np.minimum(log_amp, 0.0))
        phase = x @ n0
        vals = amp * (np.cos(phase) - 1j * np.sin(phase))
        means.append(np.mean(vals))
    means = np.asarray(means, dtype=np.complex128)
    mean = complex(np.mean(means))
    re_se = float(np.std(means.real, ddof=1) / math.sqrt(scrambles))
    im_se = float(np.std(means.imag, ddof=1) / math.sqrt(scrambles))
    log_real_estimate = (
        log_scale + math.log(mean.real) if mean.real > 0 else -math.inf
    )
    raw_qmc_real_estimate = (
        math.exp(log_real_estimate)
        if math.log(np.finfo(float).tiny) < log_real_estimate < math.log(np.finfo(float).max)
        else None
    )
    zero_class = not bool(np.any(c))
    log_scaled_mean = math.log(mean.real) if mean.real > 0 else -math.inf
    log_vacuum_lower = _scaled_vacuum_log_lower_bound(beta, ambient) if zero_class else None
    vacuum_bound_consistent = (
        log_scaled_mean >= log_vacuum_lower - 1e-12
        if zero_class else None
    )
    underresolved = bool(zero_class and not vacuum_bound_consistent)
    real_estimate = None if underresolved else raw_qmc_real_estimate
    qmc_status = (
        "UNDERRESOLVED_QMC_ESTIMATE_VIOLATES_EXACT_VACUUM_LOWER_BOUND"
        if underresolved else "RANDOMIZED_QMC_ESTIMATE_NOT_CERTIFIED_INTERVAL"
    )
    return {
        "audit": "Q6_D5_WILSON_ANNIHILATOR_TORUS_QMC_V2",
        "exact_identity": {
            "formula": "W_eff([c]) = integral_H exp(beta*sum cos(x_e))/I0(beta)^192 * exp(-i*(c*C).x) dmu_Haar(x)",
            "fiber_lattice": "L=K_Z*C subset Z^192",
            "kernel_rank": rank,
            "ambient_dimension": ambient,
            "continuous_torus_dimension": free_dim,
            "smith_invariants": [str(x) for x in snf["invariants"]],
            "finite_component_count": str(math.prod(snf["invariants"])),
            "right_transform_max_abs_entry": max_v,
            "normalization": "uniform finite-component average and normalized Haar measure on free torus",
        },
        "numerical_qmc": {
            "beta_time": beta,
            "power": power,
            "samples_per_scramble": 2**power,
            "scrambles": scrambles,
            "seed": seed,
            "sobol_dimension": active_dim,
            "inactive_unit_smith_coordinates_removed": int(rank - len(component_indices)),
            "log_scale_removed": log_scale,
            "scaled_complex_mean": [mean.real, mean.imag],
            "scaled_integrand": "exp(beta*(sum_e cos(x_e)-192))",
            "scaled_integrand_upper_bound": 1.0,
            "scaled_real_standard_error": re_se,
            "scaled_imag_standard_error": im_se,
            "log_real_estimate": log_real_estimate,
            "raw_qmc_real_estimate_before_exact_bound_check": raw_qmc_real_estimate,
            "real_estimate": real_estimate,
            "zero_quotient_class": zero_class,
            "log_scaled_vacuum_lower_bound": log_vacuum_lower,
            "empirical_estimate_consistent_with_exact_vacuum_lower_bound": vacuum_bound_consistent,
            "underresolved_by_exact_vacuum_check": underresolved,
            "log_scaled_qmc_mean": log_scaled_mean,
            "relative_scramble_error": re_se / abs(mean.real) if mean.real else None,
            "imaginary_to_real_ratio": abs(mean.imag / mean.real) if mean.real else None,
            "replicate_real_means": means.real.tolist(),
            "status": qmc_status,
        },
        "scope": {
            "exact": [
                "Fourier/Haar identity for the complete rank-124 fibre sum",
                "Smith parameterization and connectedness of the annihilator",
                "Sobol dimension reduced to genuinely active coordinates",
            ],
            "empirical": [
                "scrambled-Sobol mean and across-scramble standard error",
            ],
            "not_claimed": [
                "deterministic quadrature error bound or certified interval",
                "full numerical certification of the Wilson fibre marginal",
                "Gaussian/Schur equality, Hua/Bergman identification, or physical 3+1D limit",
            ],
        },
    }
