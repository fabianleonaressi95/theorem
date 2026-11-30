import numpy as np
import pytest

from scripts.q6_monitoring_validation import (
    Event, moving_block_bootstrap_quantile, robust_scale_reference,
    spectral_pressure, fit_robust_normalizer, apply_robust_normalizer,
    sweep_tau_sigma, koopman_aggregate, confirmed_alarm_mask,
    evaluate_alarm_channel, compare_hodge_gk_koopman, plateau_diagnostics,
)


def test_block_bootstrap_is_reproducible_and_returns_interval():
    x = np.sin(np.arange(300) / 7.0) + np.random.default_rng(1).normal(0, .1, 300)
    a = moving_block_bootstrap_quantile(x, .95, 12, 200, seed=4)
    b = moving_block_bootstrap_quantile(x, .95, 12, 200, seed=4)
    assert a == b
    assert a["ci_low"] <= a["threshold"] <= a["ci_high"]


def test_spectral_threshold_and_floor_are_distinct_stages():
    r = np.array([.1, .2, .4, .8])
    w = np.ones(4)
    assert spectral_pressure(r, w, .4) == pytest.approx(.1)
    assert spectral_pressure(r, w, .8) == pytest.approx(0.0)
    train = np.zeros(100)
    low_floor = fit_robust_normalizer(train, 1e-6)
    high_floor = fit_robust_normalizer(train, 1e-1)
    assert low_floor["scale"] < high_floor["scale"]
    assert apply_robust_normalizer([.01], low_floor)[0] > apply_robust_normalizer([.01], high_floor)[0]


def test_sigma_reference_uses_positive_training_dispersion():
    assert robust_scale_reference(np.ones(20)) == pytest.approx(1.0)
    assert robust_scale_reference(np.arange(20.0)) > 0


def test_tau_sigma_grid_is_finite_and_ordered():
    rng = np.random.default_rng(2)
    tr = rng.normal(0, .1, 500)
    vn = rng.normal(0, .1, 200)
    vp = rng.normal(.5, .1, 200)
    rows = sweep_tau_sigma(tr, np.ones(500), vn, np.ones(200),
                           vp, np.ones(200))
    assert len(rows) == 4 * 7
    assert all(np.isfinite(r["separation"]) for r in rows)
    assert len({r["tau_res"] for r in rows}) == 4


def test_koopman_aggregate_preserves_channel_attribution():
    out = koopman_aggregate({"pred": 2, "spec": 4, "drift": 0},
                            weights=(.2, .5, .3), kappa=.7)
    assert out["A_koopman"] == pytest.approx(2.4)
    assert out["shares"]["spec"] == pytest.approx(5/6)
    assert out["shares"]["drift"] == 0
    assert 0 <= out["A_koopman_bounded"] < 1


def test_zero_koopman_score_has_zero_shares():
    out = koopman_aggregate({"pred": 0, "spec": 0, "drift": 0})
    assert out["shares"] == {"pred": 0, "spec": 0, "drift": 0}


def test_alarm_confirmation_and_latching():
    x = np.array([0, 2, 2, 3, 0, 2, 0], dtype=float)
    mask = confirmed_alarm_mask(x, 1, confirmation=2)
    assert mask.tolist() == [False, False, True, True, False, False, False]


def test_ttd_missed_fpr_far_and_regime_breakdown():
    x = np.array([0, 0, 0, 3, 3, 0, 0, 0, 2, 2, 0], dtype=float)
    labels = np.array(["stat"]*3 + ["pert_seen"]*3 + ["load"]*2 +
                      ["pert_unseen"]*3)
    events = [Event("seen", 3, 5, reference=6),
              Event("unseen", 8, 10, reference=10, kind="pert_unseen")]
    r = evaluate_alarm_channel(x, 1, labels, events, confirmation=2)
    assert r["detection_rate"] == 1
    assert r["events"][0]["ttd_windows"] == 0
    assert r["events"][0]["lead_windows"] == 3
    assert r["fpr"]["stat"] == 0
    assert r["fpr"]["load"] == 0
    assert r["missed"] == 0


def test_three_channel_comparison_keeps_channels_separate():
    labels = np.array(["stat"]*2 + ["pert_seen"]*5)
    events = [Event("e", 2, 6, reference=6)]
    scores = {
        "hodge": np.array([0, 0, 0, 0, 2, 2, 0.]),
        "gk": np.array([0, 0, 0, 2, 2, 0, 0.]),
        "koopman": np.array([0, 0, 2, 2, 2, 0, 0.]),
    }
    out = compare_hodge_gk_koopman(scores,
        {"hodge": 1, "gk": 1, "koopman": 1}, labels, events, confirmation=1)
    assert set(out["channels"]) == {"hodge", "gk", "koopman"}
    assert out["alert_delta_vs_hodge"]["e"]["gk"] == -1
    assert out["alert_delta_vs_hodge"]["e"]["koopman"] == -2


def test_plateau_finds_stable_interval_but_not_monotone_drift():
    t = np.arange(10.0)
    stable = np.array([0, .2, .4, .5, .501, .499, .5, .8, 1.2, 1.6])
    candidates = plateau_diagnostics(t, stable, .05, .05, min_points=3)
    assert candidates
    drift = np.linspace(0, 10, 10)
    assert plateau_diagnostics(t, drift, .01, .01, min_points=3) == []


def test_validation_rejects_bad_inputs():
    with pytest.raises(ValueError):
        moving_block_bootstrap_quantile([1, 2, 3], .95, 8, 100)
    with pytest.raises(ValueError):
        spectral_pressure([1, 2], [1], .1)
    with pytest.raises(ValueError):
        koopman_aggregate({"pred": -1, "spec": 0, "drift": 0})
