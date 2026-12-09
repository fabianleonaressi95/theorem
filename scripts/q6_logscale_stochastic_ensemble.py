"""Seeded stochastic algebra of multifractal section scales.

Input sections are positive scale arrays (metallic, supergolden, or other
explicitly supplied geometric families). Randomness acts only on logarithms:
integer linear combinations become products, quotients and integer powers
of the original ratios. No isotropic averaging or silent clipping is used.
"""
from __future__ import annotations

from dataclasses import dataclass
from typing import Mapping

import numpy as np


@dataclass(frozen=True)
class LogScaleEnsemble:
    names: tuple[str, ...]
    coefficients: np.ndarray       # (n_samples, n_sections)
    log_scales: np.ndarray         # (n_samples, n_directions)
    scales: np.ndarray             # exp(log_scales), strictly positive
    accepted: np.ndarray           # all generated scales are contractions


def _validate_sections(sections: Mapping[str, object]) -> tuple[tuple[str, ...], np.ndarray]:
    if not sections:
        raise ValueError("at least one named section is required")
    names = tuple(sections.keys())
    arrays = [np.asarray(sections[name], dtype=float) for name in names]
    if any(a.ndim != 1 or a.size == 0 for a in arrays):
        raise ValueError("each section must be a non-empty one-dimensional scale array")
    if len({a.size for a in arrays}) != 1:
        raise ValueError("all sections must have the same number of directions")
    if any(not np.all(np.isfinite(a)) or np.any(a <= 0.0) for a in arrays):
        raise ValueError("section scales must be finite and strictly positive")
    return names, np.stack(arrays, axis=0)


def sample_logscale_ensemble(
    sections: Mapping[str, object],
    *,
    n_samples: int = 256,
    seed: int = 0,
    coefficient_min: int = -2,
    coefficient_max: int = 2,
    max_active: int | None = None,
    contractions_only: bool = True,
    max_attempts: int = 100_000,
) -> LogScaleEnsemble:
    """Sample sparse integer combinations of supplied section logarithms.

    For coefficients c_a in Z, each output is
        ell = sum_a c_a log(r_a),  r = exp(ell) = product_a r_a**c_a.

    Positive coefficients encode multiplication/powers; negative
    coefficients encode division/subtraction in log space. With
    contractions_only=True, non-contracting draws are rejected, never
    clipped or renormalized. The fixed seed makes the ensemble reproducible.
    """
    if n_samples < 1:
        raise ValueError("n_samples must be positive")
    if coefficient_min > coefficient_max:
        raise ValueError("coefficient_min must not exceed coefficient_max")
    if coefficient_min == coefficient_max == 0:
        raise ValueError("coefficient range cannot contain only zero")
    names, scales = _validate_sections(sections)
    logs = np.log(scales)
    n_sections, n_directions = logs.shape
    if max_active is None:
        max_active = n_sections
    if not 1 <= max_active <= n_sections:
        raise ValueError("max_active must lie between 1 and number of sections")

    rng = np.random.default_rng(seed)
    coeff_rows, log_rows = [], []
    attempts = 0
    while len(coeff_rows) < n_samples and attempts < max_attempts:
        attempts += 1
        c = rng.integers(coefficient_min, coefficient_max + 1,
                         size=n_sections, endpoint=False)
        active = np.flatnonzero(c)
        if active.size == 0:
            continue
        if active.size > max_active:
            keep = rng.choice(active, size=max_active, replace=False)
            mask = np.zeros(n_sections, dtype=bool)
            mask[keep] = True
            c = np.where(mask, c, 0)
        ell = c @ logs
        if not np.all(np.isfinite(ell)):
            continue
        if contractions_only and not np.all(ell < 0.0):
            continue
        coeff_rows.append(c.copy())
        log_rows.append(ell.copy())

    if len(coeff_rows) != n_samples:
        raise RuntimeError(
            f"accepted {len(coeff_rows)}/{n_samples} samples after "
            f"{attempts} attempts; relax the coefficient range or "
            "contraction constraint rather than clipping log-scales"
        )
    coeff = np.stack(coeff_rows).astype(int)
    log_scales = np.stack(log_rows)
    generated = np.exp(log_scales)
    if not np.all(np.isfinite(generated)) or np.any(generated <= 0.0):
        raise FloatingPointError("exponential reconstruction lost positivity")
    accepted = np.all(generated < 1.0, axis=1)
    return LogScaleEnsemble(names, coeff, log_scales, generated, accepted)


def verify_log_product_identity(
    source_scales: Mapping[str, object], ensemble: LogScaleEnsemble,
    *, atol: float = 1e-12,
) -> bool:
    """Certify exp(sum c log r) == product r**c without overflow-prone powers."""
    names, scales = _validate_sections(source_scales)
    if names != ensemble.names or scales.shape[0] != ensemble.coefficients.shape[1]:
        return False
    expected = ensemble.coefficients @ np.log(scales)
    return bool(np.allclose(expected, ensemble.log_scales, atol=atol, rtol=0.0)
                and np.allclose(np.exp(expected), ensemble.scales,
                                atol=atol, rtol=1e-12))


def _cross_matrix(axis: np.ndarray) -> np.ndarray:
    x, y, z = np.asarray(axis, dtype=float)
    return np.array([[0.0, -z, y], [z, 0.0, -x], [-y, x, 0.0]])


def connection_from_log_scale(
    log_scale: float, axis: object, orientation: int = 1, kappa: float = 1.0,
) -> np.ndarray:
    """Build the SO(3) Rodrigues link from one generated log-scale.

    The caller supplies the already assigned unit Fuller axis; this routine
    never randomizes or averages the 3+3 frame assignment.
    """
    m = np.asarray(axis, dtype=float)
    if m.shape != (3,) or not np.all(np.isfinite(m)):
        raise ValueError("axis must be a finite three-vector")
    norm = float(np.linalg.norm(m))
    if not np.isclose(norm, 1.0, atol=1e-12, rtol=0.0):
        raise ValueError("axis must be unit length")
    if orientation not in (-1, 1):
        raise ValueError("orientation must be +1 or -1")
    if not np.isfinite(log_scale) or not np.isfinite(kappa):
        raise ValueError("log_scale and kappa must be finite")
    K = _cross_matrix(m)
    theta = orientation * kappa * float(log_scale)
    return np.eye(3) + np.sin(theta) * K + (1.0 - np.cos(theta)) * (K @ K)


def coframe_from_log_scale(
    log_scale: float, parent_scale: float, axis: object, orientation: int = 1,
) -> np.ndarray:
    """Reconstruct the oriented coframe vector from a generated log-scale."""
    m = np.asarray(axis, dtype=float)
    if m.shape != (3,) or not np.all(np.isfinite(m)):
        raise ValueError("axis must be a finite three-vector")
    if not np.isclose(np.linalg.norm(m), 1.0, atol=1e-12, rtol=0.0):
        raise ValueError("axis must be unit length")
    if orientation not in (-1, 1):
        raise ValueError("orientation must be +1 or -1")
    if not np.isfinite(log_scale) or not np.isfinite(parent_scale) or parent_scale <= 0.0:
        raise ValueError("log_scale must be finite and parent_scale positive")
    return orientation * parent_scale * np.exp(log_scale) * m
