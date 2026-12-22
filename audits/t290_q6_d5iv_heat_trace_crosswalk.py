"""T290: normalized partial heat-trace shape comparison, Q6 vs compact D5-IV.

The Q6 degree-five blocks use the augmentation basis e_i-e_6, which is
not Euclidean-orthonormal. Their invariant Gram matrix is G=I+11^T.
We therefore solve (G B)v=lambda Gv, after checking G B is symmetric.
"""
from __future__ import annotations

import json
import numpy as np
from scipy.linalg import eigvalsh

from audits.t279bis_dh5_cartan_restriction import audit as t279bis_audit
from audits.t284_h3_q6_noncentral_fourier_blocks import audit as t284_audit
from audits.t289_d5iv_compact_fem_crosswalk import audit as t289_audit

TAUS = (0.25, 0.5, 1.0, 2.0, 4.0)


def augmentation_gram(degree=5):
    # Basis vectors e_i-e_(degree+1) in the sum-zero subspace.
    return np.eye(degree) + np.ones((degree, degree))


def q6_selfadjoint_eigenvalues(matrix, label):
    b = np.asarray(matrix, dtype=float)
    if b.shape != (5, 5):
        raise AssertionError(f"{label}: expected a 5x5 matrix")
    gram = augmentation_gram(5)
    weighted = gram @ b
    if not np.allclose(weighted, weighted.T, rtol=0.0, atol=1e-8):
        raise AssertionError(f"{label}: G B is not symmetric in the augmentation metric")
    values = eigvalsh(weighted, gram, check_finite=True)
    return values, gram


def normalize_spectrum(values, label):
    values = np.asarray(values, dtype=float)
    if len(values) != 5 or not np.all(np.isfinite(values)):
        raise AssertionError(f"{label}: expected five finite eigenvalues")
    lo, hi = float(values[0]), float(values[-1])
    width = hi - lo
    if width <= 1e-12:
        raise AssertionError(f"{label}: spectral diameter must be positive")
    return {
        "raw_eigenvalues": [float(x) for x in values],
        "minimum": lo,
        "maximum": hi,
        "spectral_diameter": width,
        "normalized_eigenvalues": [float((x - lo) / width) for x in values],
    }


def partial_heat_trace(normalized):
    lam = np.asarray(normalized, dtype=float)
    return [
        {
            "tau": float(t),
            "trace": float(np.exp(-t * lam).sum()),
            "normalized_trace": float(np.exp(-t * lam).mean()),
        }
        for t in TAUS
    ]


def q6_block_record(matrix, label, provenance):
    values, gram = q6_selfadjoint_eigenvalues(matrix, label)
    spec = normalize_spectrum(values, label)
    spec.update({
        "label": label,
        "provenance": provenance,
        "inner_product": "augmentation Gram matrix G=I_5+11^T",
        "eigenproblem": "(G B)v=lambda Gv",
        "gram_matrix": gram.astype(int).tolist(),
        "partial_heat_trace": partial_heat_trace(spec["normalized_eigenvalues"]),
    })
    return spec


def d5_values_record(values, label, provenance):
    spec = normalize_spectrum(values, label)
    spec.update({
        "label": label,
        "provenance": provenance,
        "inner_product": "weighted FEM mass matrix already incorporated in T289 generalized eigenproblem",
        "partial_heat_trace": partial_heat_trace(spec["normalized_eigenvalues"]),
    })
    return spec


def audit():
    dh = t279bis_audit()
    face = t284_audit()
    d5 = t289_audit()

    dh_blocks = {
        row["C2_sign"]: row["DH_block_raw_integer_matrix"]
        for row in dh["fourier_blocks"]
    }
    face_blocks = {
        row["C2_sign"]: row["matrix"]
        for row in face["blocks"] if row["irrep"] == "5"
    }

    records = {}
    for sign in ("+", "-"):
        records[f"Q6_DH_C2_{sign}"] = q6_block_record(
            dh_blocks[sign], f"Q6 Davenport-Heilbronn, C2={sign}",
            "T279-bis exact 5x5 Fourier block; raw integer convention, class-average denominator 90",
        )
        records[f"Q6_T280_face_C2_{sign}"] = q6_block_record(
            face_blocks[sign], f"Q6 T280 face energy, C2={sign}",
            "T284 exact 5x5 Fourier block of T=T^T D2^T D2 T",
        )

    for row in d5["refinement_T1"]:
        records[f"D5IV_T1_{row['nr']}x{row['ntheta']}"] = d5_values_record(
            row["eigenvalues"], f"D5-IV radial FEM {row['nr']}x{row['ntheta']}",
            "T289 first five numerical eigenvalues at truncation radius T=1",
        )

    comparisons = []
    for qname in ("Q6_DH_C2_+", "Q6_DH_C2_-",
                  "Q6_T280_face_C2_+", "Q6_T280_face_C2_-"):
        qcurve = records[qname]["partial_heat_trace"]
        for dname in ("D5IV_T1_36x24", "D5IV_T1_48x32", "D5IV_T1_72x48"):
            dcurve = records[dname]["partial_heat_trace"]
            diffs = [
                abs(q["normalized_trace"] - d["normalized_trace"])
                for q, d in zip(qcurve, dcurve)
            ]
            comparisons.append({
                "q6_block": qname,
                "d5_mesh": dname,
                "max_abs_normalized_partial_heat_trace_gap": float(max(diffs)),
                "gaps_by_tau": [float(x) for x in diffs],
            })

    noncommuting = {
        row["C2_sign"]: row["commutator_first_nonzero"]
        for row in dh["fourier_blocks"]
    }
    if any(v is None for v in noncommuting.values()):
        raise AssertionError("T279-bis commutator unexpectedly vanished")

    return {
        "task": "T290_Q6_D5IV_NORMALIZED_PARTIAL_HEAT_TRACE_CROSSWALK",
        "tau_grid": list(TAUS),
        "normalization": "For each five-value spectrum independently: (lambda-min)/(max-min); shape comparison only",
        "heat_trace": "Tr_5(exp(-tau * Lambda_normalized)); partial D5 trace uses only first five computed radial modes",
        "q6_basis_metric": "G=I_5+11^T for the e_i-e_6 augmentation basis; generalized self-adjoint eigenproblem (G B)v=lambda Gv",
        "spectra": records,
        "comparisons": comparisons,
        "preserved_noncommutation": {
            "T279bis_DH_vs_T280_face_commutator_first_nonzero_by_C2": noncommuting,
            "interpretation": "DH and face-energy sectors are reported separately; no scalar amalgamation",
        },
        "limitations": [
            "D5-IV values are numerical FEM approximations at finite meshes.",
            "Only the first five D5 radial modes enter; this is not the full D5 heat trace.",
            "Affine normalization removes absolute spectral scale and shift.",
            "No D5-to-Q6 intertwiner, spectral equivalence, heat-trace identity, continuum limit, or physical coupling is established.",
        ],
        "epistemic_status": {
            "Q6_finite_block_matrices": "EXACT_CERTIFICATE inherited from T279-bis/T284",
            "Q6_block_spectrum": "NUMERIC generalized self-adjoint diagonalization in the exact invariant Gram metric",
            "D5_radial_spectrum": "NUMERIC inherited from T289",
            "normalized_partial_heat_traces": "NUMERIC",
            "spectral_equivalence": "OPEN",
        },
        "status": "PASS_T290_NORMALIZED_PARTIAL_HEAT_TRACE_AUDIT",
    }


if __name__ == "__main__":
    print(json.dumps(audit(), indent=2, sort_keys=True))
