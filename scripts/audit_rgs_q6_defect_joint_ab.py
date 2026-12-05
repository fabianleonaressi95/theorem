"""Joint A/B spectral invariants and the obstruction to sector-preserving decoupling.

Consumes the archive-backed report from PR #956. The source report stores the
six joint singular values, the independently sector-whitened A/B spectra, and
the Frobenius norm of the whitened cross block. It does not store the full
cross-block matrix, so this module deliberately does not fabricate its three
singular values or eigenvectors.

A transformation diag(O_A,O_B), O_A,O_B in O(3), preserves the A/B split.
It sends C -> O_A.T C O_B, hence ||C||_F is invariant. Therefore C cannot be
made zero by sector-preserving orthogonal changes unless it was zero already.
An unrestricted O(6) can diagonalize the full symmetric operator, but in
general mixes A and B and does not preserve their interpretation.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import numpy as np


def _joint_invariants(singular_values):
    s = np.asarray(singular_values, dtype=float)
    if s.shape != (6,) or not np.all(np.isfinite(s)) or np.any(s < 0):
        raise ValueError("expected six finite nonnegative joint singular values")
    lam = np.sort(s * s)
    coeff = np.poly(lam)  # det(x I - H), descending powers
    return {
        "joint_eigenvalues_ascending": lam.tolist(),
        "trace": float(np.sum(lam)),
        "trace_square": float(np.sum(lam * lam)),
        "determinant": float(np.prod(lam)),
        "characteristic_polynomial_coefficients_descending": coeff.tolist(),
        "elementary_symmetric_coefficients": (-coeff[1:]).tolist(),
        "spectral_condition_number": (
            float(lam[-1] / lam[0]) if lam[0] > 0 else None
        ),
    }


def _sector_invariants(eigenvalues):
    x = np.asarray(eigenvalues, dtype=float)
    if x.shape != (3,) or not np.all(np.isfinite(x)) or np.any(x < -1e-12):
        raise ValueError("expected three finite nonnegative sector eigenvalues")
    x = np.maximum(x, 0.0)
    return {
        "eigenvalues_ascending": np.sort(x).tolist(),
        "trace": float(np.sum(x)),
        "trace_square": float(np.sum(x * x)),
        "determinant": float(np.prod(x)),
        "characteristic_polynomial_coefficients_descending":
            np.poly(x).tolist(),
    }


def analyze_level(level, zero_tolerance=1e-12):
    n = int(level["n"])
    joint = _joint_invariants(level["singular_values_descending"])
    A = _sector_invariants(level["A"]["eigenvalues"])
    B = _sector_invariants(level["B"]["eigenvalues"])
    c = float(level["AB_cross_frobenius"])
    if not np.isfinite(c) or c < 0:
        raise ValueError("cross-block Frobenius norm must be finite and nonnegative")
    denominator = float(np.sqrt(A["trace"] * B["trace"]))
    relative = c / denominator if denominator > zero_tolerance else 0.0
    source_relative = float(level["AB_cross_relative"])
    return {
        "n": n,
        "joint_symmetric_operator_invariants": joint,
        "sector_A_invariants": A,
        "sector_B_invariants": B,
        "cross_block": {
            "whitened_frobenius_norm": c,
            "relative_to_geometric_mean_sector_trace": relative,
            "source_report_relative_value": source_relative,
            "relative_value_reconstruction_error": abs(relative - source_relative),
            "sector_preserving_O3xO3_frobenius_invariant": True,
            "sector_preserving_decoupling_possible": bool(c <= zero_tolerance),
            "decoupling_obstruction": (
                "nonzero Frobenius norm is invariant under C -> O_A.T C O_B"
                if c > zero_tolerance else
                "cross block is zero at the reported tolerance"
            ),
        },
        "interpretation": (
            "The joint spectrum is the spectrum of the full six-mode "
            "metric-whitened operator. A and B spectra are separate "
            "sector-whitened spectra; they are not to be concatenated and "
            "called the joint spectrum."
        ),
    }


def analyze_report(source, zero_tolerance=1e-12):
    levels = source.get("levels")
    if not isinstance(levels, list) or not levels:
        raise ValueError("source report must contain a nonempty levels list")
    rows = [analyze_level(row, zero_tolerance) for row in levels]
    return {
        "title": "RGS-Q6 joint A/B codifferential-defect spectral invariants",
        "date": source.get("date", "2026-12-04"),
        "status": "DERIVED_FROM_ARCHIVE_BACKED_FINITE_LEVEL_REPORT",
        "source_report": "RGS_Q6_CODEGREE_DEFECT_ANISOTROPY_2026-12-04.json",
        "source_archive_hashes": source.get("provenance", {}),
        "definitions": {
            "joint_operator": "H_joint = G^{-1/2}(R Y6)^T M0f(R Y6)G^{-1/2}",
            "joint_eigenvalues": "lambda_i = sigma_i^2, where sigma_i are the six reported joint singular values",
            "sector_blocks": "A and B are whitened separately by their own 3x3 coarse Gram blocks",
            "sector_change": "H -> diag(O_A,O_B)^T H diag(O_A,O_B), with O_A,O_B in O(3)",
            "cross_block_change": "C -> O_A^T C O_B",
            "cross_block_invariant": "||O_A^T C O_B||_F = ||C||_F",
        },
        "levels": rows,
        "structural_conclusion": (
            "At every reported nontrivial refinement n=2,3,4 the A/B cross "
            "block is nonzero. No orthogonal transformation that preserves "
            "the A/B sector split can remove it. An unrestricted O(6) "
            "diagonalization exists for the symmetric joint operator, but "
            "generically mixes the two sectors and therefore is not an "
            "A/B decoupling."
        ),
        "limits": [
            "The source JSON stores only the cross-block Frobenius norm, not the full 3x3 cross-block matrix; its singular values and orientation are not reconstructed here.",
            "The source report stores the joint spectrum but not the joint eigenvectors; no A/B mixing weights of individual joint eigenmodes are asserted.",
            "All conclusions concern the six archived triplet directions and n=1,2,3,4 only.",
            "No continuum convergence or physical interpretation is inferred.",
        ],
    }


def block_decoupling_invariant(C, O_A, O_B):
    """Numerical control: verify Frobenius invariance under O(3)xO(3)."""
    C = np.asarray(C, dtype=float)
    O_A, O_B = np.asarray(O_A, dtype=float), np.asarray(O_B, dtype=float)
    if C.shape != (3, 3) or O_A.shape != (3, 3) or O_B.shape != (3, 3):
        raise ValueError("C, O_A and O_B must be 3x3")
    if (not np.allclose(O_A.T @ O_A, np.eye(3), atol=1e-10)
            or not np.allclose(O_B.T @ O_B, np.eye(3), atol=1e-10)):
        raise ValueError("O_A and O_B must be orthogonal")
    transformed = O_A.T @ C @ O_B
    return {
        "original_frobenius": float(np.linalg.norm(C, "fro")),
        "transformed_frobenius": float(np.linalg.norm(transformed, "fro")),
        "invariance_error": float(abs(np.linalg.norm(C, "fro")
                                      - np.linalg.norm(transformed, "fro"))),
        "zero_block_preserved": bool(np.linalg.norm(C, "fro") <= 1e-12
                                     and np.linalg.norm(transformed, "fro") <= 1e-12),
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--source-report", required=True)
    parser.add_argument("--output", required=True)
    args = parser.parse_args()
    source = json.loads(Path(args.source_report).read_text(encoding="utf-8"))
    report = analyze_report(source)
    rendered = json.dumps(report, indent=2, allow_nan=False)
    Path(args.output).write_text(rendered + chr(10), encoding="utf-8")
    print(rendered)


if __name__ == "__main__":
    main()
