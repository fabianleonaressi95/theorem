"""Leakage-aware calibration and evaluation for Q6 monitoring research.

All fit/calibration helpers accept training-normal or validation-normal data
explicitly. Test/unseen labels are consumed only by the final evaluator.
"""
from __future__ import annotations

from dataclasses import dataclass
from typing import Iterable, Mapping, Optional
import numpy as np


CHANNELS = ("hodge", "gk", "koopman")


def _finite_1d(x, name):
    a = np.asarray(x, dtype=float)
    if a.ndim != 1 or a.size == 0 or not np.all(np.isfinite(a)):
        raise ValueError(f"{name} must be a non-empty finite 1-D array")
    return a


def moving_block_bootstrap_quantile(
    values, quantile=0.95, block_length=8, n_boot=1000, seed=0
):
    """Quantile and percentile CI from circular moving-block bootstrap.

    Use only independent/held-out normal calibration trajectories. The
    circular construction is a finite-sample resampling convention, not a
    claim that the observed series is periodic.
    """
    x = _finite_1d(values, "values")
    if not 0.5 < quantile < 1:
        raise ValueError("quantile must be in (0.5, 1)")
    if not 1 <= block_length <= len(x) or n_boot < 100:
        raise ValueError("invalid block_length or n_boot (<100)")
    rng = np.random.default_rng(seed)
    n_blocks = int(np.ceil(len(x) / block_length))
    estimates = np.empty(n_boot)
    offsets = np.arange(block_length)
    for b in range(n_boot):
        starts = rng.integers(0, len(x), size=n_blocks)
        sample = np.concatenate([x[(s + offsets) % len(x)] for s in starts])[:len(x)]
        estimates[b] = np.quantile(sample, quantile, method="higher")
    point = float(np.quantile(x, quantile, method="higher"))
    lo, hi = np.quantile(estimates, [0.025, 0.975], method="higher")
    return {"threshold": point, "ci_low": float(lo), "ci_high": float(hi),
            "quantile": float(quantile), "block_length": int(block_length),
            "n_boot": int(n_boot)}


def calibrate_tau_res_block_bootstrap(normal_residuals, quantile=.95,
                                      block_length=8, n_boot=1000, seed=0):
    """Calibrate tau_res and uncertainty from normal calibration blocks only."""
    return moving_block_bootstrap_quantile(
        normal_residuals, quantile, block_length, n_boot, seed
    )


def robust_scale_reference(x, sigma_floor=0.0):
    """Positive training-only reference scale for a single channel."""
    a = _finite_1d(x, "x")
    if sigma_floor < 0:
        raise ValueError("sigma_floor must be nonnegative")
    med = float(np.median(a))
    mad = float(1.4826 * np.median(np.abs(a - med)))
    q25, q75 = np.quantile(a, [0.25, 0.75])
    iqr_scale = float(0.7413 * (q75 - q25))
    positive = np.abs(a - med)
    positive = positive[positive > 0]
    fallback = float(np.median(positive)) if positive.size else 1.0
    return max(mad, iqr_scale, fallback, float(sigma_floor), 1e-12)


def spectral_pressure(residuals, weights, tau_res, eps=1e-12):
    r = np.asarray(residuals, dtype=float)
    w = np.asarray(weights, dtype=float)
    if r.shape != w.shape or r.ndim != 1:
        raise ValueError("residuals and weights must be matching 1-D arrays")
    if not np.all(np.isfinite(r)) or not np.all(np.isfinite(w)):
        raise ValueError("residuals and weights must be finite")
    if np.any(w < 0) or tau_res < 0:
        raise ValueError("weights and tau_res must be nonnegative")
    return float(np.sum(w * np.maximum(0.0, r - tau_res)) /
                 (np.sum(w) + eps))


def fit_robust_normalizer(train_normal, sigma_min):
    """Fit median/MAD/IQR and floor using TRAIN-NORMAL values only."""
    x = _finite_1d(train_normal, "train_normal")
    if sigma_min <= 0 or not np.isfinite(sigma_min):
        raise ValueError("sigma_min must be finite and positive")
    median = float(np.median(x))
    mad = float(1.4826 * np.median(np.abs(x - median)))
    q25, q75 = np.quantile(x, [0.25, 0.75])
    iqr = float(0.7413 * (q75 - q25))
    scale = max(mad, iqr, float(sigma_min))
    return {"median": median, "mad_scale": mad, "iqr_scale": iqr,
            "scale": scale, "floor_used": bool(scale == sigma_min)}


def apply_robust_normalizer(values, fitted):
    x = np.asarray(values, dtype=float)
    if not np.all(np.isfinite(x)):
        raise ValueError("values must be finite")
    return np.maximum(0.0, (x - fitted["median"]) / fitted["scale"])


def _spectral_series(residuals, weights, tau):
    r = np.asarray(residuals, dtype=float)
    w = np.asarray(weights, dtype=float)
    if r.ndim == 1:
        if w.shape != r.shape:
            raise ValueError("1-D residuals require matching per-window weights")
        if np.any(w < 0) or not np.all(np.isfinite(r)) or not np.all(np.isfinite(w)):
            raise ValueError("invalid residuals/weights")
        return w * np.maximum(0.0, r - tau)
    if r.ndim == 2:
        if w.shape == (r.shape[1],):
            w = np.broadcast_to(w, r.shape)
        if w.shape != r.shape or np.any(w < 0):
            raise ValueError("2-D weights must be per-mode or match residual matrix")
        if not np.all(np.isfinite(r)) or not np.all(np.isfinite(w)):
            raise ValueError("invalid residuals/weights")
        return np.sum(w * np.maximum(0.0, r - tau), axis=1) / (np.sum(w, axis=1) + 1e-12)
    raise ValueError("residual arrays must be 1-D or 2-D")


def sweep_tau_sigma(
    train_residuals, train_weights, validation_normal_residuals,
    validation_normal_weights, validation_perturbation_residuals,
    validation_perturbation_weights, tau_quantiles=(0.90, 0.95, 0.975, 0.99),
    sigma_etas=(1e-4, 1e-3, 1e-2, 5e-2, 1e-1, 0.25, 0.5),
):
    """Joint validation sweep; tau from train-normal residuals only.

    Residual input may be (windows,) or (windows,modes). For the latter,
    weights are either one per mode or one per window/mode. Validation data
    evaluate frozen candidates and never fit centers/scales.

    NOTE: for 2-D residuals, ``tau_res`` pools ALL modes into a single
    quantile. This assumes modes share a comparable residual scale; if
    modes have heterogeneous scales, the largest-scale mode dominates
    tau and suppresses the others. Per-mode calibration is NOT currently
    implemented — normalize modes before sweeping or interpret results
    accordingly.
    """
    tr = np.asarray(train_residuals, dtype=float)
    vn = np.asarray(validation_normal_residuals, dtype=float)
    vp = np.asarray(validation_perturbation_residuals, dtype=float)
    if tr.ndim not in (1, 2) or vn.ndim != tr.ndim or vp.ndim != tr.ndim:
        raise ValueError("train/validation residual arrays must share 1-D or 2-D shape")
    if tr.shape[1:] != vn.shape[1:] or tr.shape[1:] != vp.shape[1:]:
        raise ValueError("train and validation mode dimensions must match")
    if not all(np.all(np.isfinite(x)) for x in (tr, vn, vp)):
        raise ValueError("residuals must be finite")
    if not tau_quantiles or not sigma_etas or any(e <= 0 for e in sigma_etas):
        raise ValueError("invalid sweep grid")
    rows = []
    for q in tau_quantiles:
        if not 0.5 < q < 1:
            raise ValueError("tau quantiles must be in (0.5,1)")
        tau = float(np.quantile(tr.reshape(-1), q, method="higher"))
        train_raw = _spectral_series(tr, train_weights, tau)
        normal_raw = _spectral_series(vn, validation_normal_weights, tau)
        perturb_raw = _spectral_series(vp, validation_perturbation_weights, tau)
        center = float(np.median(train_raw))
        mad = float(1.4826 * np.median(np.abs(train_raw - center)))
        q25, q75 = np.quantile(train_raw, [.25, .75])
        iqr = float(.7413 * (q75 - q25))
        ref = robust_scale_reference(train_raw)
        for eta in sigma_etas:
            floor = float(eta * ref)
            scale = max(mad, iqr, floor)
            sn = np.maximum(0.0, (normal_raw - center) / scale)
            sp = np.maximum(0.0, (perturb_raw - center) / scale)
            rows.append({
                "tau_quantile": float(q), "tau_res": tau,
                "sigma_eta": float(eta), "sigma_min": floor,
                "normal_q95": float(np.quantile(sn, .95)),
                "normal_q99": float(np.quantile(sn, .99)),
                "normal_max": float(np.max(sn)),
                "perturbation_median": float(np.median(sp)),
                "perturbation_q90": float(np.quantile(sp, .90)),
                "separation": float(np.median(sp) - np.quantile(sn, .99)),
                "floor_dominates": bool(scale == floor),
                "train_activation_fraction": float(np.mean(train_raw > 0)),
                "validation_normal_activation_fraction": float(np.mean(normal_raw > 0)),
                "validation_perturbation_activation_fraction": float(np.mean(perturb_raw > 0)),
            })
    return rows

def koopman_aggregate(scores, weights=(1/3, 1/3, 1/3), kappa=None):
    """Aggregate three nonnegative z-scores while preserving attribution."""
    names = ("pred", "spec", "drift")
    if set(scores) != set(names):
        raise ValueError("scores must contain pred, spec, drift")
    w = np.asarray(weights, float)
    if w.shape != (3,) or np.any(w < 0) or not np.isclose(w.sum(), 1.0):
        raise ValueError("weights must be nonnegative and sum to one")
    s = np.asarray([scores[n] for n in names], float)
    if not np.all(np.isfinite(s)) or np.any(s < 0):
        raise ValueError("scores must be finite and nonnegative")
    c = w * s
    total = float(c.sum())
    shares = c / total if total > 0 else np.zeros(3)
    result = {"A_koopman": total,
              "contributions": dict(zip(names, map(float, c))),
              "shares": dict(zip(names, map(float, shares)))}
    if kappa is not None:
        if kappa <= 0:
            raise ValueError("kappa must be positive")
        result["A_koopman_bounded"] = float(-np.expm1(-kappa * total))
    return result


@dataclass(frozen=True)
class Event:
    name: str
    onset: int
    end: int
    reference: Optional[int] = None
    kind: str = "pert_seen"


def confirmed_alarm_mask(score, threshold, confirmation=2):
    """Alarm latches after m consecutive exceedances until first subthreshold."""
    x = _finite_1d(score, "score")
    if threshold < 0 or confirmation < 1:
        raise ValueError("invalid threshold/confirmation")
    mask = np.zeros(len(x), dtype=bool)
    run_start = None
    active = False
    for i, value in enumerate(x):
        if value > threshold:
            if run_start is None:
                run_start = i
            if i - run_start + 1 >= confirmation:
                active = True
        else:
            run_start = None
            active = False
        mask[i] = active
    return mask


def _episode_count(mask, merge_gap=1):
    """Count alarm episodes; ``merge_gap`` = max consecutive INACTIVE
    windows tolerated between two alarm samples before they count as
    separate episodes.  Alarm indices i<j merge iff the number of inactive
    windows strictly between them (j-i-1) is <= merge_gap."""
    ix = np.flatnonzero(mask)
    return 0 if ix.size == 0 else 1 + int(np.sum(np.diff(ix) > merge_gap + 1))


def evaluate_alarm_channel(score, threshold, labels, events: Iterable[Event],
                           confirmation=2, merge_gap=1, dt_seconds=1.0):
    x = _finite_1d(score, "score")
    lab = np.asarray(labels)
    if lab.shape != x.shape:
        raise ValueError("labels must align with score")
    if not np.isfinite(threshold) or threshold < 0:
        raise ValueError("threshold must be finite and nonnegative")
    if not np.isfinite(dt_seconds) or dt_seconds <= 0:
        raise ValueError("dt_seconds must be finite and positive")
    if not isinstance(merge_gap, (int, np.integer)) or merge_gap < 0:
        raise ValueError("merge_gap must be a nonnegative integer")
    names = set()
    mask = confirmed_alarm_mask(x, threshold, confirmation)
    normal = np.isin(lab, ["stat", "load", "shift"])
    fpr = {}
    for regime in ("stat", "load", "shift"):
        ix = lab == regime
        fpr[regime] = float(mask[ix].mean()) if ix.any() else None
    fpr["all_normal"] = float(mask[normal].mean()) if normal.any() else None
    fpr["far_per_1000_normal_windows"] = (
        1000.0 * _episode_count(mask & normal, merge_gap) /
        max(1, int(normal.sum())))
    event_rows = []
    for ev in events:
        if ev.name in names:
            raise ValueError(f"duplicate event name: {ev.name}")
        names.add(ev.name)
        if not (0 <= ev.onset <= ev.end < len(x)):
            raise ValueError(f"invalid event bounds: {ev.name}")
        if ev.reference is not None and not (0 <= ev.reference < len(x)):
            raise ValueError(f"invalid event reference: {ev.name}")
        hits = np.flatnonzero(mask[ev.onset:ev.end+1])
        alert = int(ev.onset + hits[0]) if hits.size else None
        event_rows.append({
            "name": ev.name, "kind": ev.kind, "alert": alert,
            "detected": alert is not None,
            "ttd_windows": alert - ev.onset if alert is not None else None,
            "ttd_seconds": (alert - ev.onset) * dt_seconds if alert is not None else None,
            "lead_windows": ev.reference - alert
                if alert is not None and ev.reference is not None else None,
        })
    detected = [r["ttd_windows"] for r in event_rows if r["detected"]]
    return {"threshold": float(threshold), "fpr": fpr, "events": event_rows,
            "detection_rate": (sum(r["detected"] for r in event_rows) / len(event_rows)
                               if event_rows else None),
            "missed": sum(not r["detected"] for r in event_rows),
            "ttd_median": float(np.median(detected)) if detected else None,
            "ttd_q25": float(np.quantile(detected, .25)) if detected else None,
            "ttd_q75": float(np.quantile(detected, .75)) if detected else None}


def compare_hodge_gk_koopman(scores: Mapping[str, np.ndarray],
                             thresholds: Mapping[str, float], labels,
                             events: Iterable[Event], confirmation=2,
                             merge_gap=1, dt_seconds=1.0):
    if set(scores) != set(CHANNELS) or set(thresholds) != set(CHANNELS):
        raise ValueError(f"scores and thresholds must have exactly {CHANNELS}")
    evs = list(events)
    results = {c: evaluate_alarm_channel(scores[c], thresholds[c], labels, evs,
        confirmation, merge_gap, dt_seconds) for c in CHANNELS}
    deltas = {}
    for ev in evs:
        alerts = {}
        for c in CHANNELS:
            row = next(r for r in results[c]["events"] if r["name"] == ev.name)
            alerts[c] = row["alert"]
        h = alerts["hodge"]
        deltas[ev.name] = {c: alerts[c] - h
            if alerts[c] is not None and h is not None else None
            for c in ("gk", "koopman")}
    return {"channels": results, "alert_delta_vs_hodge": deltas}


def _linear_drift_score(times, values):
    """Fraction of increments aligned with the fitted trend direction.

    A deterministic monotone ramp has value 1 even when its relative slope
    becomes tiny at large offsets. Stationary noise is not expected to show
    persistent one-direction increments. This is a screening statistic,
    not a hypothesis test; dependence and low-SNR drift need separate study.
    """
    dy = np.diff(values)
    slope = float(np.polyfit(times, values, 1)[0])
    if slope == 0.0 or not dy.size:
        return 0.0
    directional_fraction = float(np.mean(np.sign(slope) * dy > 0.0))
    increment_cv = float(np.std(dy) / (abs(float(np.mean(dy))) + 1e-12))
    # A constant-slope ramp scores near 1; decaying increments in a
    # saturating cumulative curve, or noise-dominated increments, score lower.
    return directional_fraction * float(np.exp(-increment_cv))


def plateau_diagnostics(times, eta_cumulative, relative_range_limit=.05,
                        relative_slope_limit=.05, min_points=3,
                        trend_linearity_limit=.80):
    """Return contiguous plateau-screen candidates, never a proof of convergence.

    In addition to relative range/slope, reject windows whose increments are
    persistently aligned with a nonzero fitted trend. This prevents a linear
    ramp from becoming an apparent plateau merely because its offset is large.
    """
    t = _finite_1d(times, "times")
    y = _finite_1d(eta_cumulative, "eta_cumulative")
    if t.shape != y.shape or np.any(np.diff(t) <= 0):
        raise ValueError("times and values must align; times strictly increase")
    if not 0 < relative_range_limit < 1 or not 0 < relative_slope_limit < 1:
        raise ValueError("relative limits must be in (0,1)")
    if not isinstance(min_points, (int, np.integer)) or min_points < 2:
        raise ValueError("min_points must be an integer >= 2")
    if not np.isfinite(trend_linearity_limit) or not 0.5 < trend_linearity_limit <= 1:
        raise ValueError("trend_linearity_limit must be finite and in (0.5,1]")
    out = []
    for i in range(len(t) - min_points + 1):
        for j in range(i + min_points, len(t) + 1):
            yy, tt = y[i:j], t[i:j]
            scale = max(abs(float(np.median(yy))), 1e-12)
            rr = float(np.ptp(yy) / scale)
            slope = float(np.polyfit(tt, yy, 1)[0])
            rs = abs(slope) * float(tt[-1] - tt[0]) / scale
            tf = _linear_drift_score(tt, yy)
            if (rr <= relative_range_limit and rs <= relative_slope_limit
                    and tf < trend_linearity_limit):
                out.append({"start": i, "end_exclusive": j,
                            "relative_range": rr, "relative_slope": rs,
                            "linear_drift_score": tf,
                            "median": float(np.median(yy))})
    return out


def fit_robust_scale(values, sigma_min, method="hybrid"):
    """MAD, IQR or hybrid robust scale; all values must be training-normal."""
    x = _finite_1d(values, "values")
    if sigma_min <= 0:
        raise ValueError("sigma_min must be positive")
    med = float(np.median(x))
    mad = float(1.4826 * np.median(np.abs(x - med)))
    q25, q75 = np.quantile(x, [.25, .75])
    iqr = float(.7413 * (q75 - q25))
    if method == "mad":
        raw = mad
    elif method == "iqr":
        raw = iqr
    elif method == "hybrid":
        raw = max(mad, iqr)
    else:
        raise ValueError("method must be mad, iqr or hybrid")
    return {"median": med, "mad_scale": mad, "iqr_scale": iqr,
            "scale": max(raw, float(sigma_min)),
            "floor_used": bool(raw < sigma_min), "method": method}


def fit_load_binned_normalizers(load_train, signals_train, n_bins=4,
                                sigma_min=1e-6, min_bin_count=20,
                                shrinkage_kappa=20.0, scale_method="hybrid"):
    """Fit load quantiles and robust channel stats on training-normal only.

    signals_train maps channel -> 1-D array aligned to load_train. Sparse bins
    shrink toward global training stats; empty bins use global fallback.
    """
    load = _finite_1d(load_train, "load_train")
    if not isinstance(n_bins, (int, np.integer)) or n_bins < 1:
        raise ValueError("n_bins must be a positive integer")
    if not isinstance(min_bin_count, (int, np.integer)) or min_bin_count < 1:
        raise ValueError("min_bin_count must be a positive integer")
    if not np.isfinite(sigma_min) or sigma_min <= 0:
        raise ValueError("sigma_min must be finite and positive")
    if not np.isfinite(shrinkage_kappa) or shrinkage_kappa < 0:
        raise ValueError("shrinkage_kappa must be finite and nonnegative")
    if not signals_train:
        raise ValueError("signals_train cannot be empty")
    edges = np.unique(np.quantile(load, np.linspace(0, 1, n_bins + 1)))
    if edges.size < 2:
        edges = np.array([-np.inf, np.inf])
    bins = np.clip(np.digitize(load, edges[1:-1], right=False), 0, len(edges)-2)
    fitted = {"edges": edges.tolist(), "n_bins": int(len(edges)-1), "channels": {}}
    for name, values in signals_train.items():
        x = _finite_1d(values, f"signals_train[{name}]")
        if x.shape != load.shape:
            raise ValueError("all signal arrays must align with load_train")
        global_fit = fit_robust_scale(x, sigma_min, scale_method)
        local = []
        for b in range(len(edges)-1):
            xb = x[bins == b]
            n = len(xb)
            if n == 0:
                local.append({"median": global_fit["median"], "scale": global_fit["scale"],
                              "count": 0, "fallback": "global"})
                continue
            raw = fit_robust_scale(xb, sigma_min, scale_method)
            if n < min_bin_count:
                gamma = n / (n + shrinkage_kappa) if n + shrinkage_kappa else 1.0
                median = gamma * raw["median"] + (1-gamma) * global_fit["median"]
                scale = gamma * raw["scale"] + (1-gamma) * global_fit["scale"]
                fallback = "shrinkage"
            else:
                median, scale, fallback = raw["median"], raw["scale"], (
                    "floor" if raw["floor_used"] else None)
            local.append({"median": float(median), "scale": float(scale),
                          "count": n, "fallback": fallback})
        fitted["channels"][name] = {"global": global_fit, "bins": local}
    return fitted


def apply_load_binned_normalizers(load_values, signals, fitted):
    load = _finite_1d(load_values, "load_values")
    edges = np.asarray(fitted["edges"], dtype=float)
    bins = np.clip(np.digitize(load, edges[1:-1], right=False), 0, len(edges)-2)
    output = {}
    for name, values in signals.items():
        x = _finite_1d(values, f"signals[{name}]")
        if x.shape != load.shape:
            raise ValueError("signal and load arrays must align")
        cfg = fitted["channels"][name]
        z = np.empty_like(x)
        fallback = np.empty(len(x), dtype=object)
        for i, b in enumerate(bins):
            params = cfg["bins"][int(b)]
            z[i] = max(0.0, (x[i] - params["median"]) / params["scale"])
            fallback[i] = params["fallback"]
        output[name] = {"score": z, "fallback": fallback, "bin": bins.copy()}
    return output


def calibrate_alarm_threshold(normal_validation_scores, target_fpr=.01):
    """Freeze a per-channel threshold from normal validation only."""
    x = _finite_1d(normal_validation_scores, "normal_validation_scores")
    if not 0 < target_fpr < 1:
        raise ValueError("target_fpr must be in (0,1)")
    return float(np.quantile(x, 1-target_fpr, method="higher"))


def moving_block_bootstrap_mean(values, block_length, n_boot=1000, seed=0):
    """Bootstrap distribution of the sample mean via circular moving blocks.

    Returns the bootstrap mean/median and a percentile interval. Use only
    on series whose autocorrelation must be preserved; the circular
    construction is a resampling convention, not a periodicity claim.
    """
    x = _finite_1d(values, "values")
    if not 1 <= block_length <= len(x) or n_boot < 100:
        raise ValueError("invalid block_length or n_boot (<100)")
    rng = np.random.default_rng(seed)
    n_blocks = int(np.ceil(len(x) / block_length))
    offsets = np.arange(block_length)
    estimates = np.empty(n_boot)
    for b in range(n_boot):
        starts = rng.integers(0, len(x), size=n_blocks)
        sample = np.concatenate([x[(s + offsets) % len(x)] for s in starts])[:len(x)]
        estimates[b] = float(np.mean(sample))
    lo, med, hi = np.quantile(estimates, [0.025, 0.5, 0.975])
    return {"mean": float(np.mean(estimates)), "median": float(med),
            "ci_low": float(lo), "ci_high": float(hi),
            "block_length": int(block_length), "n_boot": int(n_boot)}


def _chunk_stability(times, values, relative_range_limit, relative_slope_limit,
                     min_points, trend_linearity_limit=.80):
    """Longest run of consecutive stable length-``min_points`` windows.

    Windows slide with stride 1, so persistence does not depend on an
    arbitrary chunk partition origin.
    """
    n = len(values)
    if n < min_points:
        return 0
    best = run = 0
    stable = np.zeros(n - min_points + 1, dtype=bool)
    for start in range(n - min_points + 1):
        yy = values[start:start + min_points]
        tt = times[start:start + min_points]
        scale = max(abs(float(np.median(yy))), 1e-12)
        rr = float(np.ptp(yy) / scale)
        slope = float(np.polyfit(tt, yy, 1)[0])
        rs = abs(slope) * float(tt[-1] - tt[0]) / scale
        tf = _linear_drift_score(tt, yy)
        stable[start] = (rr <= relative_range_limit and
                         rs <= relative_slope_limit and
                         tf < trend_linearity_limit)
    for flag in stable:
        run = run + 1 if flag else 0
        best = max(best, run)
    return best


def plateau_window_report(times, eta_cumulative, relative_range_limit=.05,
                          relative_slope_limit=.05, min_points=3,
                          block_lengths=(4, 8, 16), n_boot=500, seed=0,
                          ci_relative_limit=.20, persistence_windows=3,
                          level_consistency_limit=0.5,
                          tail_consistency_limit=0.05):
                          trend_linearity_limit=.80):
    """Screen plateau candidates with bootstrap CI, persistence, robustness.

    A candidate window is accepted only if (a) at least
    ``persistence_windows`` adjacent ``min_points`` chunks inside it are
    themselves stable, (b) the relative bootstrap CI width of the
    window mean stays below ``ci_relative_limit`` for every block length,
    and (c) the candidate level is consistent with the GLOBAL median of
    the whole series within ``level_consistency_limit`` (relative), and
    (d) the series TAIL is stationary: the last ~20% of samples split in
    two halves must have medians agreeing within
    ``tail_consistency_limit`` (relative).  Criterion (d) is the
    asymptotic-plateau guard: an asymptotic plateau must persist to the
    final observation, whereas a monotone drift keeps tilting even its
    flattest-looking late windows.

    Criteria (c)-(d) are anti-drift guards: purely relative range/slope
    criteria are scale-free, so a strictly monotone drift y(t)=t produces
    arbitrarily "flat" late windows (relative range ~ L/T -> 0) whose
    level keeps growing without bound.  A drift slower than the tail
    tolerance can still evade detection — this is a screening diagnostic,
    not a proof of convergence or of physical equilibrium.
    """
    t = _finite_1d(times, "times")
    y = _finite_1d(eta_cumulative, "eta_cumulative")
    if t.shape != y.shape or np.any(np.diff(t) <= 0):
        raise ValueError("times and values must align; times strictly increase")
    if not (0 < relative_range_limit < 1 and 0 < relative_slope_limit < 1):
        raise ValueError("relative limits must be in (0,1)")
    if not isinstance(min_points, (int, np.integer)) or min_points < 2:
        raise ValueError("min_points must be an integer >= 2")
    if not isinstance(persistence_windows, (int, np.integer)) \
            or persistence_windows < 1:
        raise ValueError("persistence_windows must be a positive integer")
    if not np.isfinite(ci_relative_limit) or ci_relative_limit <= 0:
        raise ValueError("ci_relative_limit must be finite and positive")
    if not np.isfinite(trend_linearity_limit) or not 0.5 < trend_linearity_limit <= 1:
        raise ValueError("trend_linearity_limit must be finite and in (0.5,1]")
    if not isinstance(n_boot, (int, np.integer)) or n_boot < 100:
        raise ValueError("n_boot must be an integer >= 100")
    if not block_lengths or any(
            not isinstance(b, (int, np.integer)) or b < 1
            for b in block_lengths):
        raise ValueError("block_lengths must be positive integers")
    if not np.isfinite(level_consistency_limit) \
            or level_consistency_limit <= 0:
        raise ValueError("level_consistency_limit must be finite and positive")
    if not np.isfinite(tail_consistency_limit) \
            or tail_consistency_limit <= 0:
        raise ValueError("tail_consistency_limit must be finite and positive")
    global_med = float(np.median(y))
    gscale = max(abs(global_med), 1e-12)
    # Tail stationarity: split the last ~20% (at least 4 points) in halves.
    n_pre = len(y)
    tail_n = max(4, n_pre // 5)
    tail_assessed = tail_n >= 2 * min_points and tail_n <= n_pre
    if tail_assessed:
        tail = y[-tail_n:]
        h = tail_n // 2
        tail_med_hi = float(np.median(tail[h:]))
        tail_scale = max(abs(tail_med_hi), 1e-12)
        tail_dev = abs(float(np.median(tail[:h])) - tail_med_hi) / tail_scale
        tail_stationary = tail_dev <= tail_consistency_limit
    else:
        tail_dev, tail_stationary = None, True
    candidates = plateau_diagnostics(t, y, relative_range_limit,
                                     relative_slope_limit, min_points,
                                     trend_linearity_limit)
    # Keep only inclusion-maximal candidates: a window strictly contained in
    # a larger stable window carries no additional plateau information and
    # would multiply the bootstrap cost by O(n^2).
    n = len(t)
    max_end = np.full(n, -1, dtype=int)
    for cand in candidates:
        max_end[cand["start"]] = max(max_end[cand["start"]],
                                     cand["end_exclusive"])
    prefix_max = np.maximum.accumulate(max_end)
    maximal = [cand for cand in candidates
               if cand["end_exclusive"] == max_end[cand["start"]]
               and (cand["start"] == 0
                    or prefix_max[cand["start"] - 1]
                    < cand["end_exclusive"])]
    rows = []
    for cand in maximal:
        i, j = cand["start"], cand["end_exclusive"]
        seg = y[i:j]
        tt = t[i:j]
        center = max(abs(float(np.median(seg))), 1e-12)
        usable = [int(bl) for bl in block_lengths if int(bl) <= len(seg)]
        boots = [moving_block_bootstrap_mean(seg, bl, n_boot, seed)
                 for bl in usable]
        ci_widths = [(b["ci_high"] - b["ci_low"]) / center for b in boots]
        persistence = _chunk_stability(tt, seg, relative_range_limit,
                                       relative_slope_limit, min_points)
        level_dev = abs(float(np.median(seg)) - global_med) / gscale
                                       relative_slope_limit, min_points,
                                       trend_linearity_limit)
        accepted = (bool(boots) and persistence >= persistence_windows and
                    all(w <= ci_relative_limit for w in ci_widths) and
                    level_dev <= level_consistency_limit and
                    tail_stationary)
        rows.append({"start": i, "end_exclusive": j,
                     "start_time": float(tt[0]), "end_time": float(tt[-1]),
                     "median_eta": float(np.median(seg)),
                     "level_deviation": float(level_dev),
                     "relative_range": cand["relative_range"],
                     "relative_slope": cand["relative_slope"],
                     "linear_drift_score": cand["linear_drift_score"],
                     "persistence_chunks": int(persistence),
                     "usable_block_lengths": usable,
                     "bootstrap": boots,
                     "ci_relative_widths": [float(w) for w in ci_widths],
                     "accepted": bool(accepted)})
    return {"candidates": rows,
            "n_candidates": len(rows),
            "n_accepted": sum(r["accepted"] for r in rows),
            "parameters": {"relative_range_limit": relative_range_limit,
                           "relative_slope_limit": relative_slope_limit,
                           "min_points": min_points,
                           "block_lengths": [int(b) for b in block_lengths],
                           "ci_relative_limit": ci_relative_limit,
                           "persistence_windows": persistence_windows,
                           "level_consistency_limit": level_consistency_limit,
                           "tail_consistency_limit": tail_consistency_limit,
                           "tail_stationary": bool(tail_stationary),
                           "tail_assessed": bool(tail_assessed),
                           "tail_drift_deviation": tail_dev,
                           "global_median": global_med}}
                           "trend_linearity_limit": trend_linearity_limit}}
