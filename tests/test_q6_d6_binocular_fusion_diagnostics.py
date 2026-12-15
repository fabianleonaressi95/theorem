import numpy as np\nfrom scripts.audit_q6_d6_binocular_fusion_diagnostics import auc_positive, BANDS

def test_regime_bands_are_disjoint_and_ordered():
    a,b,c=BANDS.values()
    assert a[1]<b[0]<b[1]<c[0]

def test_auc_ties_and_perfect_separation():
    assert auc_positive([1,1,1,1],[True,True,False,False])==0.5
    assert auc_positive([0,1,2,3],[False,False,True,True])==1.0


def test_stratified_incremental_split_is_disjoint_and_complete():
    from scripts.audit_q6_d6_binocular_fusion_diagnostics import stratified_split
    labels = ["fusion_like"]*10 + ["fusible_disparity_like"]*10 + ["nonfusion_like"]*10
    a, b, c = stratified_split(labels)
    assert len(set(a) & set(b)) == 0
    assert len(set(a) & set(c)) == 0
    assert len(set(b) & set(c)) == 0
    assert sorted([*a, *b, *c]) == list(range(len(labels)))
    assert len(a) == 18 and len(b) == 6 and len(c) == 6


def test_standardized_ridge_recovers_linear_synthetic_target():
    from scripts.audit_q6_d6_binocular_fusion_diagnostics import (
        _ridge_fit_standardized, _ridge_predict_standardized,
    )
    x = np.arange(20, dtype=float).reshape(10, 2)
    y = 2.0*x[:, 0] - 0.5*x[:, 1] + 3.0
    model = _ridge_fit_standardized(x[:8], y[:8], 1e-8)
    pred = _ridge_predict_standardized(model, x[8:])
    assert np.max(np.abs(pred-y[8:])) < 1e-6
