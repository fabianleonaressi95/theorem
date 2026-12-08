"""Cutoff-convergence study for the three Q6 cut-and-project models.

The same reciprocal grid and normalization are used at every cutoff R.
The finite lattice cube [-R,R]^6 is nested, so accepted counts are expected
to be nondecreasing. Spectral convergence is measured, not presumed.
"""
from __future__ import annotations

import argparse
import json
from itertools import product
from pathlib import Path

import numpy as np

from src.q6_quasiperiodic_cut_project import cut_project_matrices, q6_internal_decorations


def _grid(kmax: float, size: int):
    axis = np.linspace(-kmax, kmax, size)
    return np.asarray(list(product(axis, repeat=3)), dtype=float)


def _amplitude(points: np.ndarray, k: np.ndarray):
    if len(points) == 0:
        return np.zeros(len(k), dtype=complex)
    return np.asarray([np.exp(-1j * (points @ kv)).sum() for kv in k])


def _spectrum(points: np.ndarray, k: np.ndarray):
    if len(points) == 0:
        return np.zeros(len(k), dtype=float)
    return np.abs(_amplitude(points, k)) ** 2 / len(points)


def _peak(s: np.ndarray, k: np.ndarray):
    nz = np.linalg.norm(k, axis=1) > 1e-12
    if not np.any(nz):
        return {"k": None, "intensity": 0.0}
    ix = np.flatnonzero(nz)[np.argmax(s[nz])]
    return {"k": k[ix].tolist(), "intensity": float(s[ix])}


def _collect(bound: int, w: float, lam: float):
    p, pp = cut_project_matrices()
    q = q6_internal_decorations()
    # Enumerate in bounded chunks to avoid materializing an N x 64 x 3 tensor.
    lattice = product(range(-bound, bound + 1), repeat=6)
    ref, q6, plus, minus = [], [], [], []
    for start in range(0, (2 * bound + 1) ** 6, 4096):
        rows = list(next(lattice) for _ in range(min(4096, (2 * bound + 1) ** 6 - start)))
        n = np.asarray(rows, dtype=float)
        x, xi = n @ p.T, n @ pp.T
        base = np.all(np.abs(xi) <= w, axis=1)
        if np.any(base):
            ref.append(x[base])
        # Each accepted (n,v) is a decorated point; coincident physical
        # positions with different hexagram labels retain their multiplicity.
        for sign, target in ((1.0, q6), (1.0, plus), (-1.0, minus)):
            shifted = xi[:, None, :] + sign * lam * q[None, :, :]
            mask = np.all(np.abs(shifted) <= w, axis=2)
            ii, vv = np.nonzero(mask)
            if len(ii):
                target.append(x[ii])
    def cat(parts):
        return np.concatenate(parts, axis=0) if parts else np.empty((0, 3), dtype=float)
    return cat(ref), cat(q6), cat(plus), cat(minus)


def _relative_change(current: np.ndarray, previous: np.ndarray):
    denom = float(np.linalg.norm(previous))
    return float(np.linalg.norm(current - previous) / denom) if denom else None


def run_convergence(bounds=(1, 2, 3, 4), window_halfwidth=0.6,
                    coupling=0.15, kmax=6.0, grid_size=7):
    bounds = tuple(int(x) for x in bounds)
    if not bounds or any(x < 1 for x in bounds) or tuple(sorted(set(bounds))) != bounds:
        raise ValueError("bounds must be a nonempty strictly increasing sequence of positive integers")
    if window_halfwidth <= 0 or coupling < 0 or kmax <= 0:
        raise ValueError("window and kmax must be positive; coupling nonnegative")
    if grid_size < 3 or grid_size % 2 == 0:
        raise ValueError("grid_size must be odd and >= 3")
    k = _grid(kmax, grid_size)
    rows, previous = [], None
    for r in bounds:
        ref, q6, psu, anti = _collect(r, window_halfwidth, coupling)
        if min(len(ref), len(q6), len(psu), len(anti)) == 0:
            raise RuntimeError(f"empty model patch at R={r}; enlarge the window or adjust parameters")
        spectra = {
            "A_reference": _spectrum(ref, k),
            "B_Q6": _spectrum(q6, k),
        }
        ap, am = _amplitude(psu, k), _amplitude(anti, k)
        nt = len(psu) + len(anti)
        spectra["C_even"] = np.abs(ap + am) ** 2 / (2.0 * nt)
        spectra["C_odd"] = np.abs(ap - am) ** 2 / (2.0 * nt)
        counts = {
            "A_reference": int(len(ref)),
            "B_Q6": int(len(q6)),
            "C_PSU": int(len(psu)),
            "C_AntiTwin": int(len(anti)),
        }
        row = {
            "R": r,
            "lattice_cube_sites": int((2 * r + 1) ** 6),
            "accepted_counts": counts,
            "peak_summary": {name: _peak(s, k) for name, s in spectra.items()},
            "spectral_relative_change_from_previous_R": (
                None if previous is None else {
                    name: _relative_change(spectra[name], previous["spectra"][name])
                    for name in spectra
                }
            ),
            "spectra": spectra,
        }
        rows.append(row)
        previous = {"spectra": spectra}
    # Compact output: spectra are used for diagnostics but omitted from JSON.
    compact = []
    for row in rows:
        compact.append({key: value for key, value in row.items() if key != "spectra"})
    return {
        "experiment": "Q6_CUTOFF_CONVERGENCE_R1_TO_R4",
        "parameters": {
            "bounds": list(bounds), "window_halfwidth": float(window_halfwidth),
            "q6_coupling": float(coupling), "kmax": float(kmax),
            "grid_size_per_axis": int(grid_size), "wavevector_count": int(len(k)),
            "same_reciprocal_grid_all_R": True,
            "normalization": "S(k)=|sum_j exp(-i k.x_j)|^2/N_points",
        },
        "results": compact,
        "diagnostics": {
            "nested_lattice_cubes": True,
            "counts_non_decreasing": all(
                all(rows[i]["accepted_counts"][key] <= rows[i+1]["accepted_counts"][key]
                    for key in rows[i]["accepted_counts"])
                for i in range(len(rows)-1)
            ),
            "peak_stability_is_measured_not_assumed": True,
            "finite_cutoff_only": True,
        },
        "epistemic_status": {
            "finite_cutoff_counts_and_spectra": "COMPUTED_BY_THIS_RUN",
            "spectral_convergence": "EMPIRICAL_DIAGNOSTIC_ONLY",
            "infinite_volume_pure_point_diffraction": "NOT_PROVED",
            "icosahedral_symmetry": "NOT_CLAIMED",
            "physical_PSU_AntiTwin_interpretation": "OPEN",
        },
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--bounds", type=int, nargs="+", default=[1, 2, 3, 4])
    parser.add_argument("--window", type=float, default=0.6)
    parser.add_argument("--coupling", type=float, default=0.15)
    parser.add_argument("--kmax", type=float, default=6.0)
    parser.add_argument("--grid-size", type=int, default=7)
    parser.add_argument("--output", type=Path, default=Path("q6_cutoff_convergence.json"))
    args = parser.parse_args()
    report = run_convergence(args.bounds, args.window, args.coupling,
                              args.kmax, args.grid_size)
    args.output.write_text(json.dumps(report, indent=2) + "\\n", encoding="utf-8")
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
