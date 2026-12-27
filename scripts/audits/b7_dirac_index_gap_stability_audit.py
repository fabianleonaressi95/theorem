#!/usr/bin/env python3
"""Dossier 21: fixed-dimension index stability and spectral-gap audit on B7.

Consumes the Dossier 19 numerical audit and emits
audits/B7_DIRAC_INDEX_GAP_STABILITY.json.  The script deliberately separates
an exact finite-dimensional theorem from sampled numerical evidence.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "audits" / "B7_DIRAC_INDEX_RANK_GAUGE_AUDIT.json"
OUTPUT = ROOT / "audits" / "B7_DIRAC_INDEX_GAP_STABILITY.json"


def audit():
    data = json.loads(SOURCE.read_text(encoding="utf-8"))
    m, n = 46, 42
    index_at = m - n
    assert index_at == 4

    def summarize(key):
        rows = data[key]["sweep"]
        assert rows
        for row in rows:
            assert row["rank_A"] == n, (key, row)
            assert row["lambda_min_Delta1"] > 0.0, (key, row)
        vals = [row["lambda_min_Delta1"] for row in rows]
        return {
            "label": data[key]["label"],
            "sample_count": len(rows),
            "kappa_samples": [row["kappa"] for row in rows],
            "rank_A_at_all_samples": n,
            "lambda_min_Delta1_samples": vals,
            "dirac_gap_samples": [round(v ** 0.5, 6) for v in vals],
            "sampled_min_lambda": min(vals),
            "sampled_min_dirac_gap": round(min(vals) ** 0.5, 6),
            "sampled_monotone_nondecreasing": all(
                vals[i] <= vals[i + 1] for i in range(len(vals) - 1)
            ),
            "scope": "NUMERIC_FINITE_SAMPLES_NOT_A_CONTINUOUS_CERTIFICATE",
        }

    regimes = data["regimes"]
    assert all(r["rank_A"] == n for r in regimes)
    return {
        "audit": "B7_DIRAC_INDEX_GAP_STABILITY",
        "theorem": {
            "domain_dimension_C1": n,
            "codomain_dimension_C0_plus_C2": m,
            "index_A_transpose": index_at,
            "identity": "dim ker(A^T) - dim ker(A) = 46 - rank(A) - (42 - rank(A)) = 4",
            "protected_cokernel_lower_bound": 4,
            "exact_statement": (
                "For every linear A:R^42->R^46, ind(A^T)=4. "
                "If rank(A)=42, then ker(A)=0 and dim ker(A^T)=4."
            ),
            "rank_drop_statement": (
                "If rank(A)=42-s, then dim ker(A)=s and dim ker(A^T)=4+s; "
                "the s additional zero modes occur in matched pairs in the "
                "88x88 chiral Dirac operator."
            ),
            "gap_statement": (
                "For a continuous family A(t) on a compact parameter space, "
                "if rank(A(t))=42 for every t, then sigma_min(A(t)) has a "
                "strictly positive uniform minimum. The Dirac spectrum is "
                "0 (multiplicity 4) and +/- singular values of A(t); "
                "Delta_1=A(t)^T A(t) has gap sigma_min(A(t))^2."
            ),
            "status": "PROVED",
        },
        "source_dossier19": {
            "file": "audits/B7_DIRAC_INDEX_RANK_GAUGE_AUDIT.json",
            "regimes_rank42": len(regimes),
            "all_seven_regimes_rank42": True,
            "flat_exact_rank_certificate": data["flat_exact_rational_rank"],
            "status": "EXACT_CERTIFICATE_FLAT / NUMERIC_OTHER_REGIMES",
        },
        "kappa_sweeps": {
            "bgtd_LC": summarize("kappa_sweep_bgtd_LC"),
            "bgtd_apex_anti": summarize("kappa_sweep_apex_anti"),
        },
        "interpretation": {
            "continuous_path_rank": "OPEN_NOT_ESTABLISHED_BY_FINITE_SAMPLING",
            "continuous_gap_lower_bound": "OPEN",
            "monotonicity_on_entire_interval": "OPEN",
            "note": (
                "A finite kappa grid cannot exclude a rank drop or a gap "
                "minimum between sample points. In particular, the apex-anti "
                "sampled gap is not monotone."
            ),
        },
    }


def main():
    payload = audit()
    OUTPUT.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    print("WROTE:", OUTPUT)
    print("Index ind(A^T):", payload["theorem"]["index_A_transpose"])
    for name, result in payload["kappa_sweeps"].items():
        print(
            name,
            "samples=", result["sample_count"],
            "min sampled gap=", f'{result["sampled_min_dirac_gap"]:.8f}',
            "sampled monotone=", result["sampled_monotone_nondecreasing"],
        )


if __name__ == "__main__":
    main()
