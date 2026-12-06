#!/usr/bin/env python3
"""Reproducible Jones/Stokes comparison for the Kerr-inspired ODE.

This is a numerical model experiment, not a derivation of a physical
Kerr optical transfer law.  It compares corrected/nominal trajectories
for linear-diagonal and elliptic initial polarization, and reverses the
sign of the phenomenological correction.
"""
import numpy as np
from scipy.integrate import solve_ivp

R_SCALED = 1.0
A_STAR = 0.8
CORR_SCALE = 0.30
N_GRID = 1001


def stokes_from_jones(jones):
    ex, ey = jones
    norm = abs(ex) ** 2 + abs(ey) ** 2
    return np.array([
        (abs(ex) ** 2 - abs(ey) ** 2) / norm,
        2.0 * np.real(ex * np.conj(ey)) / norm,
        2.0 * np.imag(ex * np.conj(ey)) / norm,
    ])


def integrate(delta0, use_correction, correction_sign=1.0):
    # The factors sqrt(2) cancel exactly in this model:
    # (a*/sqrt(2)) * (4 sqrt(2) pi R) = 4 pi a* R.
    m_geom = 4.0 * np.sqrt(2.0) * np.pi * R_SCALED

    def rhs(xi, state):
        dphi_rel, psi = state
        r_eff = 5.0 + 25.0 * xi
        base = (A_STAR / np.sqrt(2.0)) * m_geom / r_eff**2
        phase = delta0 + dphi_rel
        quadrature = np.sin(phase)
        d_dphi = 0.6 * base * (1.0 + 0.5 * quadrature)
        d_psi = base * (1.0 + 0.25 * np.cos(phase))
        if use_correction:
            corr = (
                correction_sign * CORR_SCALE
                * (R_SCALED / (1.0 + R_SCALED))
                * quadrature * np.cos(0.5 * np.pi * xi)
            )
            d_dphi += corr
            d_psi += 0.5 * corr
        return [d_dphi, d_psi]

    xi = np.linspace(0.0, 1.0, N_GRID)
    sol = solve_ivp(
        rhs, (0.0, 1.0), [0.0, 0.0], t_eval=xi,
        rtol=1e-11, atol=1e-13,
    )
    if not sol.success:
        raise RuntimeError(sol.message)

    dphi = delta0 + sol.y[0]
    psi = sol.y[1]
    states = []
    for phase, angle in zip(dphi, psi):
        rotation = np.array([
            [np.cos(angle), -np.sin(angle)],
            [np.sin(angle),  np.cos(angle)],
        ], dtype=complex)
        jones = rotation @ (
            np.array([1.0, np.exp(1j * phase)]) / np.sqrt(2.0)
        )
        states.append(stokes_from_jones(jones))
    return xi, dphi, psi, np.asarray(states)


def summarize(delta0, sign):
    corrected = integrate(delta0, True, sign)
    nominal = integrate(delta0, False)
    xi, dphi_c, psi_c, stokes_c = corrected
    _, dphi_n, psi_n, stokes_n = nominal
    delta_stokes = stokes_c - stokes_n
    chord = np.linalg.norm(delta_stokes, axis=1)
    index = int(np.argmax(chord))
    gamma = 2.0 * np.arcsin(np.clip(chord, 0.0, 2.0) / 2.0)
    return {
        "delta0_over_pi": delta0 / np.pi,
        "correction_sign": sign,
        "delta_dphi_final": dphi_c[-1] - dphi_n[-1],
        "delta_psi_final": psi_c[-1] - psi_n[-1],
        "delta_stokes_final": delta_stokes[-1],
        "chord_final": chord[-1],
        "chord_max": chord[index],
        "xi_at_chord_max": xi[index],
        "geodesic_angle_final_rad": gamma[-1],
        "max_unit_sphere_error": max(
            np.max(np.abs(np.linalg.norm(stokes_c, axis=1) - 1.0)),
            np.max(np.abs(np.linalg.norm(stokes_n, axis=1) - 1.0)),
        ),
    }


def antipodal_test():
    jones = np.array([1.0, np.exp(0.7j)]) / np.sqrt(2.0)
    orthogonal = np.array([-np.conj(jones[1]), np.conj(jones[0])])
    s = stokes_from_jones(jones)
    s_orthogonal = stokes_from_jones(orthogonal)
    return {
        "orthogonality": abs(np.vdot(jones, orthogonal)),
        "antipodal_error": np.linalg.norm(s_orthogonal + s),
    }


if __name__ == "__main__":
    print("delta0/pi sign dphi_diff psi_diff chord_final chord_max xi_max gamma_final")
    for delta0 in (0.0, np.pi / 4.0):
        for sign in (+1.0, -1.0):
            r = summarize(delta0, sign)
            print(
                f'{r["delta0_over_pi"]:.2f} {r["correction_sign"]:+.0f} '
                f'{r["delta_dphi_final"]:+.12e} '
                f'{r["delta_psi_final"]:+.12e} '
                f'{r["chord_final"]:.12e} {r["chord_max"]:.12e} '
                f'{r["xi_at_chord_max"]:.3f} '
                f'{r["geodesic_angle_final_rad"]:.12e}'
            )
            print("  delta_stokes_final =", r["delta_stokes_final"])
            print("  max unit-sphere error =", r["max_unit_sphere_error"])
    print("antipodal test =", antipodal_test())
