import numpy as np
from scripts.audit_rgs_q6_fourth_moment_filter import audit


def test_rgs_q6_fourth_moment_filter_audit():
    r = audit(mu=1.0)
    assert r["STF_quadratic_evaluation"]["rank"] == 5
    assert r["Q6_filter"]["row_sum_residual"] < 1e-10
    assert max(r["Q6_filter"]["projector_commutator_frobenius"]) < 1e-10
    assert r["fourth_moment_operator"]["relative_commutator"] < 1e-10
    assert r["fourth_moment_operator"]["Eg_T2g_mixing_norm"] < 1e-10
    # Crucial negative result: the 5D sampled STF space is not invariant.
    assert r["STF_quadratic_evaluation"]["relative_filter_leakage"] > 1e-2
