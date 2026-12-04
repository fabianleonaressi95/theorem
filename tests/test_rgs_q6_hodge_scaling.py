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
