"""Reference solver for a 1D Maxwell temporal interface.

Model:
    D = eps E, B = mu H
    d_t B = -curl(E), d_t D = curl(H)
for a spatially homogeneous, instantaneous constitutive step.  The
implementation uses the exact temporal matching conditions and evaluates
the two post-quench frequency branches.  It is a reference scattering
solver, not a time-domain FDTD implementation.

Units are internally consistent arbitrary electromagnetic units:
    v = 1/sqrt(eps*mu), Z = sqrt(mu/eps), omega = |k|*v.
"""
from __future__ import annotations

from dataclasses import dataclass
import math
import numpy as np


@dataclass(frozen=True)
class TemporalScatteringResult:
    k: float
    eps1: float
    mu1: float
    eps2: float
    mu2: float
    omega1: float
    omega2: float
    impedance1: float
    impedance2: float
    incident_amplitude: complex
    transmitted_amplitude: complex
    reflected_amplitude: complex
    D_jump_residual: float
    B_jump_residual: float

    @property
    def energy_branch_ratio(self) -> float:
        """|A|^2+|B|^2 normalized by incident |E|^2 (not an energy law)."""
        e0 = abs(self.incident_amplitude)
        if e0 == 0:
            return 0.0
        return (abs(self.transmitted_amplitude) ** 2
                + abs(self.reflected_amplitude) ** 2) / e0**2


def _positive_finite(name: str, value: float) -> float:
    value = float(value)
    if not math.isfinite(value) or value <= 0.0:
        raise ValueError(f"{name} must be finite and strictly positive")
    return value


def solve_temporal_interface(
    k: float,
    eps1: float,
    mu1: float,
    eps2: float,
    mu2: float,
    incident_amplitude: complex = 1.0,
) -> TemporalScatteringResult:
    """Solve the ideal homogeneous temporal step for one Fourier mode.

    The incident field immediately before the interface is
        E_i(x,t0) = E0 exp(i k x), H_i = sign(k) E0/Z1 exp(i k x).
    We assume no impulsive surface sources and match B and D continuously.

    The post-interface electric field is represented as
        E = A exp(i k x - i omega2 tau)
          + B exp(i k x + i omega2 tau).
    For k>0, the associated magnetic field is
        H = (A exp(-i omega2 tau)-B exp(+i omega2 tau))/Z2.
    For k<0 the magnetic-field signs reverse.  A and B are the
    positive- and negative-frequency temporal branches, respectively.
    """
    k = float(k)
    if not math.isfinite(k) or k == 0.0:
        raise ValueError("k must be finite and nonzero")
    eps1 = _positive_finite("eps1", eps1)
    mu1 = _positive_finite("mu1", mu1)
    eps2 = _positive_finite("eps2", eps2)
    mu2 = _positive_finite("mu2", mu2)
    E0 = complex(incident_amplitude)
    if not (math.isfinite(E0.real) and math.isfinite(E0.imag)):
        raise ValueError("incident_amplitude must be finite")

    Z1 = math.sqrt(mu1 / eps1)
    Z2 = math.sqrt(mu2 / eps2)
    w1 = abs(k) / math.sqrt(eps1 * mu1)
    w2 = abs(k) / math.sqrt(eps2 * mu2)

    # D continuity gives A+B = (eps1/eps2) E0.
    # B continuity gives A-B = sqrt(eps1*mu1/(eps2*mu2)) E0.
    sum_branches = (eps1 / eps2) * E0
    difference_branches = math.sqrt(
        (eps1 * mu1) / (eps2 * mu2)
    ) * E0
    A = 0.5 * (sum_branches + difference_branches)
    B = 0.5 * (sum_branches - difference_branches)

    # Directly audit the matched constitutive fields at tau=0.
    D_before = eps1 * E0
    D_after = eps2 * (A + B)
    orientation = 1.0 if k > 0 else -1.0
    H_before = orientation * E0 / Z1
    H_after = orientation * (A - B) / Z2
    B_before = mu1 * H_before
    B_after = mu2 * H_after

    return TemporalScatteringResult(
        k=k, eps1=eps1, mu1=mu1, eps2=eps2, mu2=mu2,
        omega1=w1, omega2=w2, impedance1=Z1, impedance2=Z2,
        incident_amplitude=E0, transmitted_amplitude=A,
        reflected_amplitude=B,
        D_jump_residual=float(abs(D_after - D_before)),
        B_jump_residual=float(abs(B_after - B_before)),
    )


def sample_post_quench(
    result: TemporalScatteringResult,
    times: np.ndarray,
    x: float = 0.0,
) -> tuple[np.ndarray, np.ndarray]:
    """Evaluate complex E(x,t) and H(x,t) for t>=0 after the interface."""
    t = np.asarray(times, dtype=float)
    if not np.all(np.isfinite(t)) or np.any(t < 0.0):
        raise ValueError("times must be finite and nonnegative")
    if not math.isfinite(float(x)):
        raise ValueError("x must be finite")
    phase_x = np.exp(1j * result.k * float(x))
    phase_forward = np.exp(-1j * result.omega2 * t)
    phase_backward = np.exp(+1j * result.omega2 * t)
    A = result.transmitted_amplitude
    B = result.reflected_amplitude
    E = phase_x * (A * phase_forward + B * phase_backward)
    orientation = 1.0 if result.k > 0 else -1.0
    H = (orientation / result.impedance2) * phase_x * (
        A * phase_forward - B * phase_backward
    )
    return E, H


def audit_temporal_interface(result: TemporalScatteringResult,
                             atol: float = 1e-12) -> dict:
    """Return explicit numerical checks; no physical validation is implied."""
    if atol <= 0 or not math.isfinite(atol):
        raise ValueError("atol must be finite and positive")
    return {
        "D_continuity": result.D_jump_residual <= atol,
        "B_continuity": result.B_jump_residual <= atol,
        "finite_amplitudes": all(
            math.isfinite(z.real) and math.isfinite(z.imag)
            for z in (result.transmitted_amplitude,
                      result.reflected_amplitude)
        ),
        "frequency_positive": result.omega1 > 0 and result.omega2 > 0,
    }
