"""Three-way finite-patch comparison for Q6-decorated cut-and-project sets.

A: undecorated reference model set.
B: one Q6-decorated point for every accepted (lattice point, hexagram).
C: two sheets with opposite internal Q6 shifts (+lambda*q and -lambda*q).

This is a finite numerical experiment. It does not prove infinite-volume
quasiperiodicity, icosahedral symmetry, or a physical PSU/Anti-Twin model.
"""
from __future__ import annotations

import argparse
import json
from itertools import product
from pathlib import Path

import numpy as np

from src.q6_quasiperiodic_cut_project import (
    cut_project_matrices,
    q6_internal_decorations,
)


def _accepted_points(bound: int, window_halfwidth: float, coupling: float,
                     sign: float, decorated: bool):
    """Enumerate one sheet; retain lattice labels to make the finite cutoff explicit."""
    _, pperp = cut_project_matrices()
    ppar, _ = cut_project_matrices()
    q = q6_internal_decorations()
    pts, labels, lattice = [], [], []
    for ntuple in product(range(-bound, bound + 1), repeat=6):
        n = np.asarray(ntuple, dtype=float)
        x = ppar @ n
        xi = pperp @ n
        if decorated:
            internal = xi[None, :] + sign * coupling * q
            accepted = np.flatnonzero(np.all(np.abs(internal) <= window_halfwidth, axis=1))
            for v in accepted:
                pts.append(x.copy())
                labels.append(int(v))
                lattice.append(ntuple)
        elif np.all(np.abs(xi) <= window_halfwidth):
            pts.append(x.copy())
            labels.append(-1)
            lattice.append(ntuple)
    return (np.asarray(pts, dtype=float).reshape((-1, 3)),
            np.asarray(labels, dtype=np.int64),
            np.asarray(lattice, dtype=np.int64).reshape((-1, 6)))


def _wavevector_grid(kmax: float, grid_size: int):
    axis = np.linspace(-kmax, kmax, grid_size)
    return np.asarray(list(product(axis, repeat=3)), dtype=float)


def _amplitude(points: np.ndarray, wavevectors: np.ndarray):
    if len(points) == 0:
        return np.zeros(len(wavevectors), dtype=complex)
    # Chunk the reciprocal grid to bound temporary memory.
    out = np.empty(len(wavevectors), dtype=complex)
    for i, k in enumerate(wavevectors):
        out[i] = np.exp(-1j * (points @ k)).sum()
    return out


def _spectrum(points: np.ndarray, wavevectors: np.ndarray):
    if len(points) == 0:
        return np.zeros(len(wavevectors), dtype=float)
    a = _amplitude(points, wavevectors)
    return np.abs(a) ** 2 / len(points)


def _peak_summary(spectrum: np.ndarray, wavevectors: np.ndarray):
    nonzero = np.linalg.norm(wavevectors, axis=1) > 1e-12
    if not np.any(nonzero):
        return {"max_nonzero_peak": 0.0, "peak_k": None}
    idxs = np.flatnonzero(nonzero)
    idx = int(idxs[np.argmax(spectrum[nonzero])])
    return {
        "max_nonzero_peak": float(spectrum[idx]),
        "peak_k": [float(x) for x in wavevectors[idx]],
    }


def run_comparison(bound: int = 2, window_halfwidth: float = 0.6,
                   coupling: float = 0.15, kmax: float = 6.0,
                   grid_size: int = 7):
    """Run reference, Q6-decorated, and two-sheet diffraction comparisons."""
    if not isinstance(bound, int) or bound < 1:
        raise ValueError("bound must be an integer >= 1")
    if window_halfwidth <= 0 or coupling < 0 or kmax <= 0:
        raise ValueError("window_halfwidth and kmax must be positive; coupling nonnegative")
    if not isinstance(grid_size, int) or grid_size < 3 or grid_size % 2 == 0:
        raise ValueError("grid_size must be an odd integer >= 3")

    # A: one undecorated point per lattice index in the acceptance window.
    ref_points, _, ref_lattice = _accepted_points(
        bound, window_halfwidth, 0.0, 1.0, decorated=False
    )
    # B: Q6-decorated points. Multiple hexagrams may decorate the same x.
    q6_points, q6_labels, q6_lattice = _accepted_points(
        bound, window_halfwidth, coupling, 1.0, decorated=True
    )
    # C: independent PSU and Anti-Twin sheets with opposite internal shifts.
    plus_points, plus_labels, plus_lattice = _accepted_points(
        bound, window_halfwidth, coupling, 1.0, decorated=True
    )
    minus_points, minus_labels, minus_lattice = _accepted_points(
        bound, window_halfwidth, coupling, -1.0, decorated=True
    )

    if min(len(ref_points), len(q6_points), len(plus_points), len(minus_points)) == 0:
        raise RuntimeError(
            "At least one model produced an empty finite patch; increase bound/window "
            "or adjust coupling before interpreting spectra."
        )

    k = _wavevector_grid(kmax, grid_size)
    s_ref = _spectrum(ref_points, k)
    s_q6 = _spectrum(q6_points, k)
    a_plus, a_minus = _amplitude(plus_points, k), _amplitude(minus_points, k)
    n_total = len(plus_points) + len(minus_points)
    s_plus = np.abs(a_plus) ** 2 / len(plus_points)
    s_minus = np.abs(a_minus) ** 2 / len(minus_points)
    # Normalized coherent sheet channels. At zero coupling, identical sheets
    # cancel exactly in the odd channel and reinforce in the even channel.
    s_even = np.abs(a_plus + a_minus) ** 2 / (2.0 * n_total)
    s_odd = np.abs(a_plus - a_minus) ** 2 / (2.0 * n_total)
    cross = a_plus * np.conjugate(a_minus) / n_total

    def summary(points, spectrum):
        return {
            "accepted_points": int(len(points)),
            "zero_wavevector_intensity": float(spectrum[np.argmin(np.linalg.norm(k, axis=1))]),
            **_peak_summary(spectrum, k),
        }

    return {
        "experiment": "Q6_QUASICRYSTAL_THREE_MODEL_COMPARISON",
        "parameters": {
            "dimension": "Z^6 -> R^3 physical + R^3 internal",
            "bound": bound,
            "window_halfwidth": float(window_halfwidth),
            "q6_coupling": float(coupling),
            "kmax": float(kmax),
            "grid_size_per_axis": grid_size,
            "wavevector_count": int(len(k)),
            "projection_slope": "tan(theta)=sqrt(2)",
        },
        "models": {
            "A_undecorated": summary(ref_points, s_ref),
            "B_Q6_decorated": summary(q6_points, s_q6),
            "C_PSU_AT_two_sheet": {
                "PSU": summary(plus_points, s_plus),
                "AntiTwin": summary(minus_points, s_minus),
                "even_channel": _peak_summary(s_even, k),
                "odd_channel": _peak_summary(s_odd, k),
                "cross_channel_max_abs": float(np.max(np.abs(cross))),
                "accepted_PSU": int(len(plus_points)),
                "accepted_AntiTwin": int(len(minus_points)),
            },
        },
        "diagnostics": {
            "q6_label_count": int(len(np.unique(q6_labels))),
            "q6_lattice_sites": int(len(np.unique(q6_lattice, axis=0))),
            "reference_lattice_sites": int(len(np.unique(ref_lattice, axis=0))),
            "sheet_label_counts": {
                "PSU": int(len(np.unique(plus_labels))),
                "AntiTwin": int(len(np.unique(minus_labels))),
            },
            "finite_truncation": True,
            "boundary_convergence_tested": False,
        },
        "epistemic_status": {
            "finite_patch_spectra": "COMPUTED_BY_THIS_RUN",
            "infinite_quasiperiodic_order": "NOT_PROVED",
            "icosahedral_symmetry": "NOT_CLAIMED",
            "physical_charge_or_PSU_interpretation": "OPEN",
        },
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--bound", type=int, default=2)
    parser.add_argument("--window", type=float, default=0.6)
    parser.add_argument("--coupling", type=float, default=0.15)
    parser.add_argument("--kmax", type=float, default=6.0)
    parser.add_argument("--grid-size", type=int, default=7)
    parser.add_argument("--output", type=Path, default=Path("q6_comparison_report.json"))
    args = parser.parse_args()
    report = run_comparison(args.bound, args.window, args.coupling,
                            args.kmax, args.grid_size)
    args.output.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
