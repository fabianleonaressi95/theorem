"""V4 representation decomposition of the site-resolved PSU/Anti-Twin defect."""
from __future__ import annotations

import argparse
import json
from itertools import islice, product
from pathlib import Path

import numpy as np

from src.q6_quasiperiodic_cut_project import cut_project_matrices, q6_internal_decorations
from src.q6_quasiperiodic_symmetry_odd import complement, swap_trigrams


def v4_permutations():
    """Indices for e, C, T, CT acting on the 64 hexagram labels."""
    return {
        "e": np.arange(64, dtype=np.int64),
        "C": np.asarray([complement(v) for v in range(64)], dtype=np.int64),
        "T": np.asarray([swap_trigrams(v) for v in range(64)], dtype=np.int64),
        "CT": np.asarray([complement(swap_trigrams(v)) for v in range(64)], dtype=np.int64),
    }


def decompose_v4(values: np.ndarray):
    """Orthogonally project last axis onto the four real irreps of V4.

    Convention: (chi_C, chi_T) in (++),(+-),(-+),(--).
    Since all group elements are involutions, pullback is indexed by g(v).
    """
    x = np.asarray(values, dtype=float)
    if x.shape[-1] != 64:
        raise ValueError("last axis must contain the 64 hexagram labels")
    p = v4_permutations()
    e, c, t, ct = (x[..., p[k]] for k in ("e", "C", "T", "CT"))
    out = {
        "trivial_++": (e + c + t + ct) / 4.0,
        "C_odd_T_even_+-": (e - c + t - ct) / 4.0,
        "C_even_T_odd_-+": (e + c - t - ct) / 4.0,
        "C_odd_T_odd_--": (e - c - t + ct) / 4.0,
    }
    return out


def _one_cutoff(bound: int, window: float, coupling: float, chunk_size: int):
    _, pp = cut_project_matrices()
    q = q6_internal_decorations()
    total = (2 * bound + 1) ** 6
    iterator = product(range(-bound, bound + 1), repeat=6)
    names = ("trivial_++", "C_odd_T_even_+-", "C_even_T_odd_-+", "C_odd_T_odd_--")
    energy = {name: 0.0 for name in names}
    nonzero_sites = {name: 0 for name in names}
    l1 = 0
    sites_with_defect = 0
    sum_defect = 0
    sum_abs_site_defect = 0
    total_plus = total_minus = 0
    max_abs_site_defect = 0
    total_labels_imbalance = 0

    for start in range(0, total, chunk_size):
        rows = list(islice(iterator, min(chunk_size, total - start)))
        n = np.asarray(rows, dtype=float)
        xi = n @ pp.T
        plus = np.all(np.abs(xi[:, None, :] + coupling * q[None, :, :]) <= window, axis=2)
        minus = np.all(np.abs(xi[:, None, :] - coupling * q[None, :, :]) <= window, axis=2)
        d = plus.astype(np.int8) - minus.astype(np.int8)
        parts = decompose_v4(d)
        for name, component in parts.items():
            energy[name] += float(np.sum(component.astype(np.float64) ** 2))
            nonzero_sites[name] += int(np.count_nonzero(np.any(component != 0, axis=1)))
        site_defect = d.sum(axis=1, dtype=np.int64)
        l1 += int(np.abs(d).sum())
        sites_with_defect += int(np.count_nonzero(np.any(d != 0, axis=1)))
        sum_defect += int(site_defect.sum())
        sum_abs_site_defect += int(np.abs(site_defect).sum())
        max_abs_site_defect = max(max_abs_site_defect, int(np.max(np.abs(site_defect))))
        total_plus += int(plus.sum())
        total_minus += int(minus.sum())
        total_labels_imbalance += int(d.sum())

    total_energy = sum(energy.values())
    # Orthogonal projectors imply sum ||P_chi d||^2 = ||d||^2.
    reconstruction_residual = abs(total_energy - float(l1))
    return {
        "R": bound,
        "lattice_indices_examined": total,
        "accepted_label_pairs": {"PSU": total_plus, "AntiTwin": total_minus},
        "label_level_l1_defect": l1,
        "sites_with_any_label_defect": sites_with_defect,
        "site_aggregated_defect": {
            "sum_over_sites": sum_defect,
            "l1_over_sites": sum_abs_site_defect,
            "max_absolute_site_value": max_abs_site_defect,
        },
        "irreducible_components": {
            name: {
                "squared_l2_energy": energy[name],
                "fraction_of_total_defect_energy": (
                    energy[name] / total_energy if total_energy else 0.0
                ),
                "sites_with_nonzero_component": nonzero_sites[name],
            }
            for name in names
        },
        "parseval_energy_identity_residual": reconstruction_residual,
        "exact_total_sheet_count_balance": total_plus == total_minus,
        "global_label_imbalance": total_labels_imbalance,
    }


def run_v4_defect_decomposition(bounds=(5, 6), window=0.6, coupling=0.15,
                                chunk_size=4096):
    bounds = tuple(int(r) for r in bounds)
    if not bounds or any(r < 1 for r in bounds) or tuple(sorted(set(bounds))) != bounds:
        raise ValueError("bounds must be strictly increasing positive integers")
    if window <= 0 or coupling < 0 or chunk_size < 1:
        raise ValueError("window and chunk_size must be positive; coupling nonnegative")
    return {
        "experiment": "Q6_SITE_DEFECT_V4_IRREP_DECOMPOSITION",
        "parameters": {
            "bounds": list(bounds), "window_halfwidth": float(window),
            "coupling": float(coupling), "chunk_size": int(chunk_size),
            "group": "V4 = <global yin/yang complement C, trigram exchange T>",
            "irreps": {
                "trivial_++": "(chi_C,chi_T)=(+1,+1)",
                "C_odd_T_even_+-": "(-1,+1)",
                "C_even_T_odd_-+": "(+1,-1)",
                "C_odd_T_odd_--": "(-1,-1)",
            },
        },
        "results": [_one_cutoff(r, window, coupling, chunk_size) for r in bounds],
        "epistemic_status": {
            "V4_projectors": "EXACT_ORTHOGONAL_IDEMPOTENTS",
            "finite_patch_component_energies": "COMPUTED",
            "infinite_volume_component_limits": "OPEN",
            "physical_PSU_AntiTwin_interpretation": "OPEN",
        },
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--bounds", type=int, nargs="+", default=[5, 6])
    parser.add_argument("--window", type=float, default=0.6)
    parser.add_argument("--coupling", type=float, default=0.15)
    parser.add_argument("--chunk-size", type=int, default=4096)
    parser.add_argument("--output", type=Path, default=Path("q6_sheet_defect_v4_R5_R6.json"))
    args = parser.parse_args()
    report = run_v4_defect_decomposition(args.bounds, args.window, args.coupling,
                                         args.chunk_size)
    args.output.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
