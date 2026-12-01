"""Common Hodge-Green-Kubo-Koopman monitoring suite (Q6 / GK-P / MON IDs).

Structural Q6 regression, Green-Kubo plateau screening and three-channel
monitoring evaluation.  Passing these tests validates the numerical
machinery only; it does not establish physical viscosity, attack
attribution, or ledger validity.
"""
import numpy as np
import pytest

from audits.q6_face_cochain_green_kubo import build_report
from models.qc_chain_hodge import unfilled_square_complex
from scripts.q6_dynamical_monitor import (
    q6_boundaries, hodge_features, green_kubo_viscosity,
    causal_green_kubo, edmd_transition_split, fit_edmd,
)
from scripts.q6_monitoring_validation import (
    CHANNELS, Event, confirmed_alarm_mask, evaluate_alarm_channel,
    compare_hodge_gk_koopman, calibrate_alarm_threshold,
    moving_block_bootstrap_mean, plateau_diagnostics, plateau_window_report,
)


def _b1_b2():
    return q6_boundaries()


# ---------------- Q6 structural regression (Q6-01..Q6-10) ----------------

def test_Q6_01_cell_counts():
    b1, b2 = _b1_b2()
    assert b1.shape == (64, 192) and b2.shape == (192, 240)


def test_Q6_02_vertex_degree_six():
    b1, _ = _b1_b2()
    assert np.all(np.count_nonzero(b1, axis=1) == 6)


def test_Q6_03_canonical_orientations():
    _, b2 = _b1_b2()
    # every face boundary has two +1 and two -1 edge coefficients
    assert np.all(np.sum(b2 == 1, axis=0) == 2)
    assert np.all(np.sum(b2 == -1, axis=0) == 2)
    assert set(np.unique(b2)).issubset({-1, 0, 1})


def test_Q6_04_boundary_matrix_shapes_and_integrality():
    b1, b2 = _b1_b2()
    assert b1.dtype.kind == "i" and b2.dtype.kind == "i"
    assert b1.shape == (64, 192) and b2.shape == (192, 240)


def test_Q6_05_boundary_closes_exactly():
    b1, b2 = _b1_b2()
    assert np.array_equal(b1 @ b2, np.zeros((64, 240), dtype=int))


def test_Q6_06_boundary_ranks():
    # exact rational certificate is the ground truth; matrix_rank is only
    # a floating-point cross-check and cannot prove exact rank
    report = build_report()
    assert report["boundary_ranks_B1_B2_B3"] == {1: 63, 2: 129, 3: 111}
    b1, b2 = _b1_b2()
    assert np.linalg.matrix_rank(b1) == 63
    assert np.linalg.matrix_rank(b2) == 129


def test_Q6_07_betti_of_two_skeleton():
    # monitoring complex is the 2-skeleton: no 3-cells fill the faces.
    # Betti numbers are derived from the EXACT ranks certificate, not
    # from floating-point matrix_rank.
    report = build_report()
    ranks = report["boundary_ranks_B1_B2_B3"]
    beta0 = 64 - ranks[1]
    beta1 = 192 - ranks[1] - ranks[2]
    beta2 = 240 - ranks[2]
    assert (beta0, beta1, beta2) == (1, 0, 111)
    # floating-point cross-check (numerical only, not a proof)
    b1, b2 = _b1_b2()
    assert np.linalg.matrix_rank(b1) == ranks[1]
    assert np.linalg.matrix_rank(b2) == ranks[2]


def test_Q6_08_hodge_energy_nonnegative_and_operator_symmetric():
    b1, b2 = _b1_b2()
    rng = np.random.default_rng(3)
    for _ in range(3):
        h = hodge_features(rng.normal(size=192), b1, b2)
        assert np.all(h["energies"] >= -1e-12)
    delta1 = b1.T @ b1 + b2 @ b2.T
    assert np.allclose(delta1, delta1.T)
    assert np.linalg.eigvalsh(delta1.astype(float)).min() > -1e-8


def test_Q6_09_orientation_reversal_preserves_spectrum():
    b1, b2 = _b1_b2()
    rng = np.random.default_rng(11)
    signs = rng.choice([-1.0, 1.0], size=192)
    S = np.diag(signs)
    b1f, b2f = b1.astype(float), b2.astype(float)
    d0 = b1f.T @ b1f + b2f @ b2f.T
    d1 = (b1f @ S).T @ (b1f @ S) + (S @ b2f) @ (S @ b2f).T
    assert np.allclose(np.linalg.eigvalsh(d0), np.linalg.eigvalsh(d1),
                       atol=1e-8)


def test_Q6_10_unfilled_square_has_beta1():
    c = unfilled_square_complex()
    r1 = np.linalg.matrix_rank(c.B1)
    r2 = np.linalg.matrix_rank(c.B2) if c.B2.size else 0
    beta1 = c.B1.shape[1] - r1 - r2
    assert beta1 == 1


# ---------------- GK-P plateau sub-suite (GK-P01..GK-P08) ----------------

def _eta_from_exponential_correlation(times, tau):
    return tau * (1.0 - np.exp(-np.asarray(times, dtype=float) / tau))


def test_GK_P01_exponential_correlation_recovers_known_integral():
    tau = 2.0
    t = np.arange(0.0, 40.0, 0.5)
    eta = _eta_from_exponential_correlation(t, tau)
    analytic_plateau = tau * (1.0 - np.exp(-t[-1] / tau))
    report = plateau_window_report(
        t, eta, min_points=5, block_lengths=(4, 8), n_boot=200, seed=1,
        persistence_windows=3)
    accepted = [r for r in report["candidates"] if r["accepted"]]
    assert accepted
    assert abs(accepted[-1]["median_eta"] - analytic_plateau) / analytic_plateau < 0.05


def test_GK_P02_stable_plateau_produces_accepted_candidate():
    t = np.arange(60.0)
    eta = np.concatenate([np.linspace(0, 5, 20), np.full(40, 5.0)])
    report = plateau_window_report(
        t, eta, min_points=3, block_lengths=(4, 8), n_boot=200, seed=2,
        persistence_windows=3)
    assert report["n_accepted"] >= 1
    flat = [r for r in report["candidates"] if r["accepted"]]
    assert all(abs(r["median_eta"] - 5.0) < 1e-9 for r in flat)


def test_GK_P03_persistent_drift_is_not_a_plateau():
    # exponential growth: relative variation per window stays above the
    # stability limits at every scale, unlike a linear drift whose tail
    # can look locally flat under relative criteria
    t = np.arange(60.0)
    eta = np.exp(np.linspace(0.0, 3.0, 60))
    report = plateau_window_report(
        t, eta, min_points=3, block_lengths=(4, 8), n_boot=100, seed=3)
    assert report["n_accepted"] == 0


def _ar1(n, phi, rng):
    x = np.empty(n)
    x[0] = rng.normal()
    for i in range(1, n):
        x[i] = phi * x[i - 1] + rng.normal()
    return x


def _iid_bootstrap_ci_width(x, n_boot=500, seed=0):
    rng = np.random.default_rng(seed)
    est = [float(np.mean(rng.choice(x, size=len(x), replace=True)))
           for _ in range(n_boot)]
    lo, hi = np.quantile(est, [0.025, 0.975])
    return float(hi - lo)


def test_GK_P04_block_bootstrap_wider_than_iid_for_correlated_series():
    rng = np.random.default_rng(5)
    x = _ar1(400, 0.9, rng)
    block = moving_block_bootstrap_mean(x, 20, n_boot=500, seed=6)
    block_width = block["ci_high"] - block["ci_low"]
    iid_width = _iid_bootstrap_ci_width(x, n_boot=500, seed=6)
    assert block_width > iid_width


def test_GK_P05_block_length_sensitivity_is_reported_not_hidden():
    rng = np.random.default_rng(7)
    x = _ar1(400, 0.95, rng)
    short = moving_block_bootstrap_mean(x, 8, n_boot=400, seed=8)
    long = moving_block_bootstrap_mean(x, 32, n_boot=400, seed=8)
    w_short = short["ci_high"] - short["ci_low"]
    w_long = long["ci_high"] - long["ci_low"]
    assert w_long > w_short
    # plateau report exposes one bootstrap entry per usable block length
    t = np.arange(80.0)
    eta = np.concatenate([np.linspace(0, 4, 20), np.full(60, 4.0)])
    report = plateau_window_report(
        t, eta, min_points=4, block_lengths=(4, 16), n_boot=200, seed=9,
        persistence_windows=3)
    accepted = [r for r in report["candidates"] if r["accepted"]]
    assert accepted and len(accepted[-1]["bootstrap"]) == 2
    assert [b["block_length"] for b in accepted[-1]["bootstrap"]] == [4, 16]


def test_GK_P06_tensor_components_are_not_isotropically_averaged():
    t = np.arange(60.0)
    eta_a = np.concatenate([np.linspace(0, 3, 15), np.full(45, 3.0)])
    eta_b = np.concatenate([np.linspace(0, 7, 15), np.full(45, 7.0)])
    ra = plateau_window_report(t, eta_a, min_points=3, block_lengths=(4,),
                               n_boot=100, seed=10)
    rb = plateau_window_report(t, eta_b, min_points=3, block_lengths=(4,),
                               n_boot=100, seed=10)
    ma = [r["median_eta"] for r in ra["candidates"] if r["accepted"]]
    mb = [r["median_eta"] for r in rb["candidates"] if r["accepted"]]
    assert ma and mb and ma[-1] != mb[-1]
    with pytest.raises(ValueError):
        plateau_window_report(t, np.stack([eta_a, eta_b]), min_points=3,
                              block_lengths=(4,), n_boot=100)


def test_GK_P07_plateau_choice_does_not_depend_on_test_labels():
    t = np.arange(60.0)
    eta = np.concatenate([np.linspace(0, 5, 20), np.full(40, 5.0)])
    kwargs = dict(min_points=3, block_lengths=(4,), n_boot=100, seed=11,
                  persistence_windows=3)
    r1 = plateau_window_report(t, eta, **kwargs)
    # consume unrelated randomness; result must be identical (seeded, pure)
    np.random.default_rng(999).normal(size=5000)
    r2 = plateau_window_report(t, eta, **kwargs)
    assert r1 == r2
    # the report API takes no labels/events: plateau cannot see test data
    assert "labels" not in plateau_window_report.__code__.co_varnames


def test_GK_P08_viscosity_requires_explicit_stress_channel():
    rng = np.random.default_rng(12)
    stress = _ar1(500, 0.6, rng)
    with pytest.raises(ValueError):
        green_kubo_viscosity(None, 0.01, 50, 1.0, 300.0)
    with pytest.raises(ValueError):
        green_kubo_viscosity(np.full(500, np.nan), 0.01, 50, 1.0, 300.0)
    with pytest.raises(ValueError):
        green_kubo_viscosity(stress[:10], 0.01, 50, 1.0, 300.0)
    with pytest.raises(ValueError):
        green_kubo_viscosity(stress, 0.0, 50, 1.0, 300.0)
    eta = green_kubo_viscosity(stress, 0.01, 50, 1.0, 300.0)
    assert np.isfinite(eta) and eta > 0


# ---------------- MON three-channel comparison (MON-01..MON-10) ----------------

def _scores_with_event(n=40):
    rng = np.random.default_rng(21)
    base = {c: rng.normal(0, 0.2, n) for c in CHANNELS}
    for c in CHANNELS:
        base[c][20:26] += 5.0
    return base


def test_MON_01_channels_share_time_grid():
    scores = _scores_with_event()
    scores["gk"] = scores["gk"][:-3]  # misaligned
    labels = np.array(["stat"] * 20 + ["pert_seen"] * 6 + ["stat"] * 14)
    with pytest.raises(ValueError):
        compare_hodge_gk_koopman(
            scores, {c: 1.0 for c in CHANNELS}, labels,
            [Event("e", 20, 25)])


def test_MON_02_sensors_are_causal():
    rng = np.random.default_rng(22)
    x = rng.normal(size=60)
    mask_full = confirmed_alarm_mask(x, 1.0, confirmation=2)
    x2 = x.copy()
    x2[40:] = 100.0  # future perturbation must not change earlier mask
    mask_mod = confirmed_alarm_mask(x2, 1.0, confirmation=2)
    assert np.array_equal(mask_full[:40], mask_mod[:40])


def test_MON_03_thresholds_come_from_normal_validation():
    rng = np.random.default_rng(23)
    normal = rng.normal(0, 1, 500)
    thr = calibrate_alarm_threshold(normal, 0.01)
    assert thr == pytest.approx(
        float(np.quantile(normal, 0.99, method="higher")))


def test_MON_04_fpr_reported_per_regime():
    labels = np.array(["stat"] * 10 + ["load"] * 10 + ["shift"] * 10)
    score = np.zeros(30)
    score[10:14] = 5.0  # alarms only inside load regime
    r = evaluate_alarm_channel(score, 1.0, labels, [], confirmation=2)
    assert r["fpr"]["stat"] == 0.0
    assert r["fpr"]["shift"] == 0.0
    assert r["fpr"]["load"] > 0.0
    assert r["fpr"]["all_normal"] > 0.0


def test_MON_05_far_counts_episodes_with_merge_gap():
    labels = np.array(["stat"] * 30)
    score = np.zeros(30)
    score[2:4] = 5.0    # episode 1
    score[10:12] = 5.0  # episode 2, separated by gap > merge_gap
    score[20:30] = 5.0  # episode 3 contiguous
    r = evaluate_alarm_channel(score, 1.0, labels, [], confirmation=2,
                               merge_gap=1)
    episodes = r["fpr"]["far_per_1000_normal_windows"] * 30 / 1000.0
    assert episodes == pytest.approx(3.0)


def test_MON_06_ttd_and_missed_events_are_recorded():
    labels = np.array(["pert_seen"] * 5 + ["stat"] * 10)
    score = np.zeros(15)
    score[1:3] = 5.0  # confirms at index 2 -> alert at onset+1
    events = [Event("hit", 0, 4, reference=5),
              Event("miss", 5, 9, kind="pert_unseen")]
    labels = np.array(["pert_seen"] * 5 + ["pert_unseen"] * 5 + ["stat"] * 5)
    r = evaluate_alarm_channel(score, 1.0, labels, events,
                               confirmation=2, dt_seconds=0.5)
    hit, miss = r["events"]
    assert hit["detected"] and hit["ttd_windows"] == 2
    assert hit["ttd_seconds"] == pytest.approx(1.0)
    assert not miss["detected"] and miss["ttd_windows"] is None
    assert r["missed"] == 1 and r["detection_rate"] == 0.5


def test_MON_07_lead_requires_independent_reference():
    labels = np.array(["stat"] * 6 + ["pert_seen"] * 6)
    score = np.zeros(12)
    score[7:9] = 5.0
    events = [Event("with_ref", 6, 11, reference=10),
              Event("no_ref", 6, 11)]
    r = evaluate_alarm_channel(score, 1.0, labels, events, confirmation=2)
    assert r["events"][0]["lead_windows"] == 10 - r["events"][0]["alert"]
    assert r["events"][1]["lead_windows"] is None


def test_MON_08_unseen_events_never_feed_calibration():
    rng = np.random.default_rng(31)
    normal_scores = rng.normal(0, 1, 300)
    thr = calibrate_alarm_threshold(normal_scores, 0.01)
    # unseen perturbation region uses the same frozen threshold
    score = np.concatenate([normal_scores[:100], np.full(20, 50.0),
                            normal_scores[100:]])
    labels = np.array(["stat"] * 100 + ["pert_unseen"] * 20 +
                      ["stat"] * 200)
    events = [Event("unseen", 100, 119, kind="pert_unseen")]
    r = evaluate_alarm_channel(score, thr, labels, events, confirmation=2)
    assert r["events"][0]["detected"]
    assert thr == pytest.approx(
        float(np.quantile(normal_scores, 0.99, method="higher")))


def test_MON_09_ablation_channels_match_combined_report():
    scores = _scores_with_event()
    labels = np.array(["stat"] * 20 + ["pert_seen"] * 6 + ["stat"] * 14)
    events = [Event("e", 20, 25, reference=28)]
    thresholds = {c: 1.0 for c in CHANNELS}
    combined = compare_hodge_gk_koopman(scores, thresholds, labels, events,
                                        confirmation=2)
    for c in CHANNELS:
        single = evaluate_alarm_channel(scores[c], thresholds[c], labels,
                                        events, confirmation=2)
        assert single["events"] == combined["channels"][c]["events"]
        assert single["fpr"] == combined["channels"][c]["fpr"]


def test_MON_10_outputs_carry_no_validity_verdict():
    scores = _scores_with_event()
    labels = np.array(["stat"] * 20 + ["pert_seen"] * 6 + ["stat"] * 14)
    out = compare_hodge_gk_koopman(
        scores, {c: 1.0 for c in CHANNELS}, labels,
        [Event("e", 20, 25)], confirmation=2)
    forbidden = {"valid", "invalid", "violation", "attack_proof",
                 "block_accepted", "consensus"}
    for channel in out["channels"].values():
        assert not (set(channel) & forbidden)
    # alarm semantics: anomaly score only, never a validity bit
    for row in out["channels"]["hodge"]["events"]:
        assert set(row) <= {"name", "kind", "alert", "detected",
                            "ttd_windows", "ttd_seconds", "lead_windows"}


# ---------------- audit regression tests (external review findings) ----------------

def test_AUDIT_event_validation_rejects_bad_inputs():
    from scripts.q6_monitoring_validation import evaluate_alarm_channel, Event
    labels = np.array(["stat"] * 6)
    score = np.zeros(6)
    with pytest.raises(ValueError):
        evaluate_alarm_channel(score, 1.0, labels, [Event("e", 0, 5)],
                               confirmation=1, dt_seconds=-1.0)
    with pytest.raises(ValueError):
        evaluate_alarm_channel(score, 1.0, labels, [Event("e", 0, 5)],
                               confirmation=1, dt_seconds=np.nan)
    with pytest.raises(ValueError):
        evaluate_alarm_channel(score, np.nan, labels, [], confirmation=1)
    with pytest.raises(ValueError):
        evaluate_alarm_channel(score, 1.0, labels,
                               [Event("e", 0, 5, reference=99)],
                               confirmation=1)
    with pytest.raises(ValueError):
        evaluate_alarm_channel(score, 1.0, labels,
                               [Event("dup", 0, 2), Event("dup", 3, 5)],
                               confirmation=1)
    with pytest.raises(ValueError):
        evaluate_alarm_channel(score, 1.0, labels, [], confirmation=1,
                               merge_gap=-1)


def test_AUDIT_merge_gap_counts_inactive_windows():
    from scripts.q6_monitoring_validation import _episode_count
    # alarm indices 2 and 4 have exactly one inactive window (index 3)
    # between them: they merge iff merge_gap >= 1
    mask = np.zeros(6, dtype=bool); mask[[2, 4]] = True
    assert _episode_count(mask, merge_gap=0) == 2
    assert _episode_count(mask, merge_gap=1) == 1
    # indices 2 and 5 have two inactive windows between: need merge_gap>=2
    mask2 = np.zeros(7, dtype=bool); mask2[[2, 5]] = True
    assert _episode_count(mask2, merge_gap=1) == 2
    assert _episode_count(mask2, merge_gap=2) == 1


def test_AUDIT_chunk_stability_is_partition_origin_invariant():
    from scripts.q6_monitoring_validation import _chunk_stability
    t = np.arange(30.0)
    base = np.full(30, 5.0)
    base[10:13] = 1.0  # unstable patch
    a = _chunk_stability(t, base, .05, .05, 3)
    b = _chunk_stability(t[1:], base[1:], .05, .05, 3)
    # sliding windows: persistence is a run count of stable windows and
    # must not depend on an arbitrary partition origin
    assert a == b


def test_AUDIT_plateau_report_validates_parameters():
    t = np.arange(30.0); y = np.ones(30)
    with pytest.raises(ValueError):
        plateau_window_report(t, y, min_points=3, block_lengths=(4,),
                              n_boot=10)
    with pytest.raises(ValueError):
        plateau_window_report(t, y, min_points=1, block_lengths=(4,),
                              n_boot=100)
    with pytest.raises(ValueError):
        plateau_window_report(t, y, min_points=3, block_lengths=(4,),
                              n_boot=100, persistence_windows=0)
    # block length larger than any segment: reported, not silently accepted
    report = plateau_window_report(t, y, min_points=3,
                                   block_lengths=(100,), n_boot=100,
                                   persistence_windows=3)
    for row in report["candidates"]:
        assert row["usable_block_lengths"] == []
        assert not row["accepted"]


def test_AUDIT_load_bins_reject_nonfinite_hyperparameters():
    from scripts.q6_monitoring_validation import fit_load_binned_normalizers
    load = np.arange(40.0); sig = {"x": np.arange(40.0)}
    with pytest.raises(ValueError):
        fit_load_binned_normalizers(load, sig, shrinkage_kappa=np.nan)
    with pytest.raises(ValueError):
        fit_load_binned_normalizers(load, sig, sigma_min=np.nan)
    with pytest.raises(ValueError):
        fit_load_binned_normalizers(load, sig, n_bins=2.5)
    with pytest.raises(ValueError):
        fit_load_binned_normalizers(load, sig, n_bins=0)




# ---------------- targeted regressions (post-#640 audit follow-up) ----------------

def test_GK_DRIFT_01_late_linear_drift_is_not_a_plateau():
    # y(t)=t: relative range and relative slope on late windows both
    # vanish (~L/T), but the level grows without bound. The level-
    # consistency guard must reject every candidate as convergence.
    t = np.arange(200.0)
    y = t.copy()
    report = plateau_window_report(
        t, y, min_points=5, block_lengths=(8, 16), n_boot=200, seed=13,
        persistence_windows=3)
    assert report["n_accepted"] == 0
    # candidates may exist (locally flat windows) but must carry a large
    # level_deviation, never a silent acceptance
    for row in report["candidates"]:
        assert row["level_deviation"] > 0.5 or not row["accepted"]


def test_GK_DRIFT_02_stationary_noisy_plateau_still_accepted():
    rng = np.random.default_rng(14)
    t = np.arange(120.0)
    y = np.concatenate([np.linspace(0, 4, 25),
                        4.0 + rng.normal(0, 0.01, 95)])
    report = plateau_window_report(
        t, y, min_points=5, block_lengths=(8,), n_boot=200, seed=15,
        persistence_windows=3)
    assert report["n_accepted"] >= 1
    acc = [r for r in report["candidates"] if r["accepted"]]
    assert all(abs(r["median_eta"] - 4.0) < 0.05 for r in acc)


def test_GK_STRESS_01_drift_inflates_viscosity_estimate():
    from scripts.q6_dynamical_monitor import green_kubo_viscosity
    rng = np.random.default_rng(16)
    n = 2000
    stationary = rng.normal(0, 1, n)
    drifting = np.linspace(-5, 5, n) + rng.normal(0, 0.1, n)
    constant = np.ones(n)
    eta_stat = green_kubo_viscosity(stationary, 0.01, 100, 1.0, 300.0)
    eta_drift = green_kubo_viscosity(drifting, 0.01, 100, 1.0, 300.0)
    eta_const = green_kubo_viscosity(constant, 0.01, 100, 1.0, 300.0)
    assert eta_const == pytest.approx(0.0, abs=1e-12)
    # a trending stress series is NOT stationary: the estimator returns a
    # large positive value, demonstrating why drift must be rejected
    # upstream rather than trusted as a viscosity
    assert eta_drift > 10 * abs(eta_stat)


def test_EDMD_PURGE_01_index_sequences_and_required_embargo():
    from scripts.q6_dynamical_monitor import fit_edmd, edmd_required_embargo
    z = _edmd_series()
    m = fit_edmd(z, ridge=1e-3, embargo=4)
    n = len(z) - 1
    cut = max(20, int(.7 * n))
    # exposed index contract: train t in [0, train_end), purge
    # [train_end, val_start), validation t in [val_start, n)
    assert m.train_end == cut - 4
    assert m.val_start == cut + 4
    assert m.n_transitions == n
    assert m.val_start - m.train_end == 8  # 2*embargo transitions dropped
    assert m.val_start < m.n_transitions
    # required embargo derives from feature memory, not a magic constant
    assert edmd_required_embargo(3) == 3
    assert edmd_required_embargo(0) == 0
    with pytest.raises(ValueError):
        edmd_required_embargo(-1)
    with pytest.raises(ValueError):
        edmd_required_embargo(2.5)
    # fitting with the memory-derived embargo must succeed
    m2 = fit_edmd(z, ridge=1e-3, embargo=edmd_required_embargo(2))
    assert np.isfinite(m2.tau_res)


def test_EDMD_RIDGE_01_normal_equations_require_positive_ridge():
    from scripts.q6_dynamical_monitor import fit_edmd
    z = _edmd_series()
    with pytest.raises(ValueError):
        fit_edmd(z, ridge=0)
    with pytest.raises(ValueError):
        fit_edmd(z, ridge=np.nan)
    with pytest.raises(ValueError):
        fit_edmd(z, ridge=-1e-3)
    m = fit_edmd(z, ridge=1e-6)
    assert np.all(np.isfinite(m.matrix))


def test_GK_MAXLAG_01_causal_green_kubo_requires_integer_lag():
    from scripts.q6_dynamical_monitor import causal_green_kubo
    hist = np.random.default_rng(3).normal(size=(30, 6))
    with pytest.raises(ValueError):
        causal_green_kubo(hist, 0.1, 3.5)
    with pytest.raises(ValueError):
        causal_green_kubo(hist, 0.1, 0)
    out = causal_green_kubo(hist, 0.1, 3)
    assert out.shape == (6, 6) and np.all(np.isfinite(out))


def _edmd_series(n=90, seed=19):
    rng = np.random.default_rng(seed); z = np.zeros((n, 500)); x = 0.
    for t in range(n):
        x = .8 * x + .05 * rng.normal()
        z[t, 0] = x; z[t, 192] = x * x; z[t, 438] = abs(x)
    return z
# ---------------- targeted post-#640 audit regressions ----------------

def test_AUDIT_plateau_api_rejects_offset_linear_drift():
    t = np.arange(1.0, 201.0)
    y = 1000.0 + 0.05 * t
    # The relative range and relative slope alone are both below 1%.
    assert np.ptp(y) / np.median(y) < 0.01
    assert plateau_diagnostics(t, y, min_points=10) == []
    report = plateau_window_report(
        t, y, min_points=10, block_lengths=(8, 16), n_boot=100,
        persistence_windows=3)
    assert report["n_accepted"] == 0


def test_AUDIT_plateau_api_keeps_noisy_stationary_control():
    rng = np.random.default_rng(20261130)
    t = np.arange(200.0)
    y = 1000.0 + rng.normal(0.0, 2.0, size=t.size)
    report = plateau_window_report(
        t, y, min_points=20, block_lengths=(8, 16), n_boot=100,
        persistence_windows=3)
    assert report["n_accepted"] > 0


def test_AUDIT_causal_green_kubo_requires_integer_max_lag():
    history = np.random.default_rng(12).normal(size=(30, 6))
    with pytest.raises(ValueError):
        causal_green_kubo(history, 0.1, 3.5)
    with pytest.raises(ValueError):
        causal_green_kubo(history, 0.1, True)
    result = causal_green_kubo(history, 0.1, np.int64(3))
    assert result.shape == (6, 6) and np.all(np.isfinite(result))


def test_AUDIT_edmd_split_has_exact_purge_indices():
    train, purge, validation = edmd_transition_split(100, 70, embargo=3)
    assert np.array_equal(train, np.arange(0, 67))
    assert np.array_equal(purge, np.arange(67, 73))
    assert np.array_equal(validation, np.arange(73, 100))
    assert not np.intersect1d(train, validation).size
    with pytest.raises(ValueError):
        edmd_transition_split(100, 70, embargo=2.5)
    with pytest.raises(ValueError):
        edmd_transition_split(100, 70, embargo=True)


def test_AUDIT_edmd_split_zero_embargo_is_disjoint_but_unpurged():
    train, purge, validation = edmd_transition_split(100, 70, embargo=0)
    assert train[-1] == 69 and validation[0] == 70
    assert purge.size == 0
    # No transition index overlap; a temporal feature pipeline may still
    # require a nonzero embargo based on its support.
    assert train[-1] < validation[0]


def test_AUDIT_edmd_rejects_zero_ridge_before_singular_solve():
    z = np.zeros((30, 500), dtype=float)
    with pytest.raises(ValueError, match="strictly positive"):
        fit_edmd(z, ridge=0.0)
