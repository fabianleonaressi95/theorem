import json
from pathlib import Path
import numpy as np
from scripts.audit_rgs_q6_hodge_scaling import audit_hodge_scaling, _fit_power


def _fixture():
    levels=[]
    for n in (1,2,3,4):
        levels.append({
            "n":n,
            "A":{"exact":[n,2*n,3*n],"coexact":[2,3,4],"total":[n+2,2*n+3,3*n+4]},
            "B":{"exact":[2*n,3*n,4*n],"coexact":[3,4,5],"total":[2*n+3,3*n+4,4*n+5]},
            "hodge_cross":0.5*n**1.5,
            "relative_hodge_cross":0.02*n**0.5,
            "metric_cross":0.033,
        })
    return {"levels":levels}


def test_power_fit_recovers_descriptive_exponent():
    fit=_fit_power([1,2,4],[2,8,32])
    assert np.isclose(fit["empirical_log_log_slope"],2.0)
    assert fit["log_fit_relative_rms_residual"] < 1e-12


def test_exact_coexact_scaling_are_separated():
    result=audit_hodge_scaling(_fixture())
    A=result["sectors"]["A"]
    assert np.isclose(A["exact"]["frobenius_norm_scaling"]["empirical_log_log_slope"],1.0)
    assert np.isclose(A["coexact"]["frobenius_norm_scaling"]["empirical_log_log_slope"],0.0)
    assert A["coexact"]["max_min_ratio_over_levels"] == 1.0
    assert np.isclose(result["coupling"]["whitened_hodge_cross_scaling"]["empirical_log_log_slope"],1.5)
    assert result["status"] == "FINITE_LEVEL_EMPIRICAL_SCALING_ONLY"


def test_archive_scaling_report_is_valid_and_finite_level():
    path=Path(__file__).resolve().parents[1]/"reports"/"RGS_Q6_HODGE_SCALING_2026-12-04.json"
    data=json.loads(path.read_text(encoding="utf-8"))
    assert data["status"] == "FINITE_LEVEL_EMPIRICAL_SCALING_ONLY"
    assert data["levels"] == [1,2,3,4]
    assert data["interpretation_limits"]
    for sector in ("A","B"):
        for component in ("exact","coexact","total"):
            assert len(data["sectors"][sector][component]["eigenvalue_modes"]) == 3


def test_global_prolongation_rescaling_cancels_after_sector_whitening():
    from scipy.sparse import eye
    from scripts.audit_rgs_q6_hodge_scaling import audit_global_prolongation_scale_covariance

    # A small exact/coexact chain complex: d1 @ d0 = 0.
    d0 = np.zeros((8, 4))
    d0[:4, :] = np.eye(4)
    d1 = np.zeros((5, 8))
    d1[:, 4:] = np.eye(5)
    rng = np.random.default_rng(20261204)
    Y = rng.normal(size=(8, 6))
    result = audit_global_prolongation_scale_covariance(
        Y, eye(4, format="csc"), eye(8, format="csc"),
        eye(5, format="csc"), d0, d1, scales=(1.0, 1/16, 3.75)
    )
    for row in result["rows"]:
        c = row["scale"]
        assert np.isclose(row["raw_gram_scale_ratio"], c*c, rtol=1e-11, atol=1e-11)
        assert np.isclose(row["raw_exact_scale_ratio"], c*c, rtol=1e-11, atol=1e-11)
        assert np.isclose(row["raw_coexact_scale_ratio"], c*c, rtol=1e-11, atol=1e-11)
        assert max(row["whitened_invariance_errors"].values()) < 1e-10


def test_scale_covariance_does_not_claim_cross_mesh_invariance():
    from scripts.audit_rgs_q6_hodge_scaling import audit_global_prolongation_scale_covariance
    assert "does not compare different mesh levels" in audit_global_prolongation_scale_covariance.__doc__
