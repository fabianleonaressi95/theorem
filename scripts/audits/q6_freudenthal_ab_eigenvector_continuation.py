#!/usr/bin/env python3
"""Eigenvector/eigenspace continuation for the Q6 A/B metric crossing.

This is a numerical continuation audit. It matches eigenspaces between adjacent
metric samples using the midpoint cochain metric and reports overlap diagnostics.
It does not claim an exact root or uniqueness certificate.
"""
from __future__ import annotations
import json
from pathlib import Path
import numpy as np
import scipy.sparse as sps
import scipy.sparse.linalg as spla
from scipy.optimize import linear_sum_assignment
import q6_freudenthal_ab_exact_audit as exact
import q6_freudenthal_ab_spectral_audit as spectral
import q6_freudenthal_ab_metric_perturbation_audit as metric

LO, HI, POINTS = 0.6885, 0.6915, 41
POSITIVE_MODES = 6
DEGREES = (1, 2)

def eigensystem(prepared, label, degree, eps):
    bases, dimensions, deltas = prepared[label]
    H = np.eye(4) + eps * metric.DIRECTIONS["diagonal_axis"]
    grams, inverses = metric.gram_blocks(bases, H)
    K = spectral.stiffness(deltas, grams, inverses, degree)
    ref = json.loads(Path("audits/Q6_FREUDENTHAL_AB_EXACT.json").read_text())
    nullity = int(ref[label]["betti_numbers"][degree])
    vals, vecs = spla.eigsh(K, k=nullity + POSITIVE_MODES,
                            M=grams[degree], sigma=1e-6, which="LM",
                            tol=1e-10, maxiter=50000, return_eigenvectors=True)
    order = np.argsort(np.real(vals))
    vals, vecs = np.real(vals[order]), np.real(vecs[:, order])
    if np.max(np.abs(vals[:nullity])) > 2e-6:
        raise RuntimeError(f"harmonic residual too large: {label} degree {degree}")
    pos_vals = vals[nullity:]
    pos_vecs = vecs[:, nullity:]
    # eigsh returns M-normalized vectors; normalize defensively.
    G = grams[degree]
    for j in range(pos_vecs.shape[1]):
        norm = float(np.sqrt(pos_vecs[:, j] @ (G @ pos_vecs[:, j])))
        pos_vecs[:, j] /= norm
    return pos_vals, pos_vecs, G

def continue_configuration(prepared, label, degree, eps_grid):
    values, vectors, grams = [], [], []
    for eps in eps_grid:
        v, x, G = eigensystem(prepared, label, degree, float(eps))
        values.append(v); vectors.append(x); grams.append(G)
    # Branch labels are seeded by ascending eigenvalue at the left endpoint.
    tracked_values = [values[0].copy()]
    diagnostics = []
    current = vectors[0]
    for i in range(1, len(eps_grid)):
        Gmid = (grams[i-1] + grams[i]) * 0.5
        overlap = np.abs(current.T @ (Gmid @ vectors[i]))
        rows, cols = linear_sum_assignment(-overlap)
        perm = np.empty(len(rows), dtype=int)
        perm[rows] = cols
        current = vectors[i][:, perm]
        tracked_values.append(values[i][perm])
        diagnostics.append({
            "epsilon_left": float(eps_grid[i-1]),
            "epsilon_right": float(eps_grid[i]),
            "minimum_matched_overlap": float(np.min(overlap[rows, cols])),
            "mean_matched_overlap": float(np.mean(overlap[rows, cols])),
            "assignment": [int(x) for x in perm],
        })
    return np.asarray(tracked_values), diagnostics

def main():
    prepared = metric.prepare()
    eps_grid = np.linspace(LO, HI, POINTS)
    output = {"status": "NUMERIC", "method":
              "Hungarian maximum-overlap matching of G_mid-inner-product eigenvectors; branch labels seeded by ascending eigenvalue at epsilon lower endpoint",
              "epsilon_interval": [LO, HI], "point_count": POINTS,
              "positive_modes_continued_per_configuration": POSITIVE_MODES,
              "degrees": {}}
    for degree in DEGREES:
        output["degrees"][str(degree)] = {}
        for label in ("A", "B"):
            vals, diag = continue_configuration(prepared, label, degree, eps_grid)
            output["degrees"][str(degree)][label] = {
                "epsilon": [float(x) for x in eps_grid],
                "branch_eigenvalues": vals.tolist(),
                "step_overlap_diagnostics": diag,
                "minimum_overlap": min(x["minimum_matched_overlap"] for x in diag),
            }
        A = np.asarray(output["degrees"][str(degree)]["A"]["branch_eigenvalues"])
        B = np.asarray(output["degrees"][str(degree)]["B"]["branch_eigenvalues"])
        gaps = B - A
        crossings = []
        for branch in range(POSITIVE_MODES):
            for i in range(POINTS-1):
                if gaps[i, branch] * gaps[i+1, branch] < 0:
                    crossings.append({"continued_branch": branch+1,
                                      "bracket": [float(eps_grid[i]), float(eps_grid[i+1])],
                                      "gap_values": [float(gaps[i, branch]), float(gaps[i+1, branch])]})
        output["degrees"][str(degree)]["continued_branch_gap_crossings"] = crossings
        output["degrees"][str(degree)]["gap_ranges"] = [
            {"branch": j+1, "min": float(gaps[:,j].min()), "max": float(gaps[:,j].max())}
            for j in range(POSITIVE_MODES)]
    Path("audits/Q6_FREUDENTHAL_AB_EIGENVECTOR_CONTINUATION.json").write_text(
        json.dumps(output, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(output, indent=2))

if __name__ == "__main__":
    main()
