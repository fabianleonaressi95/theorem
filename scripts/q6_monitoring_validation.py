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


def sweep_tau_sigma(
    train_residuals, train_weights, validation_normal_residuals,
    validation_normal_weights, validation_perturbation_residuals,
    validation_perturbation_weights, tau_quantiles=(0.90, 0.95, 0.975, 0.99),
    sigma_etas=(1e-4, 1e-3, 1e-2, 5e-2, 1e-1, 0.25, 0.5),
):
    """Joint validation sweep; never accepts final-test data.

    tau candidates come from TRAIN-NORMAL residual quantiles. The baseline
    normalizer is fitted to TRAIN-NORMAL raw spectral pressure for each tau.
    Validation normal/perturbation are evaluation-only.
    """
    tr = _finite_1d(train_residuals, "train_residuals")
    vn = _finite_1d(validation_normal_residuals, "validation_normal_residuals")
    vp = _finite_1d(validation_perturbation_residuals, "validation_perturbation_residuals")
    tw = np.asarray(train_weights, float)
    nw = np.asarray(validation_normal_weights, float)
    pw = np.asarray(validation_perturbation_weights, float)
    if tw.shape != tr.shape or nw.shape != vn.shape or pw.shape != vp.shape:
        raise ValueError("each weight vector must match its residual vector")
    if not tau_quantiles or not sigma_etas or any(e <= 0 for e in sigma_etas):
        raise ValueError("invalid sweep grid")
    rows = []
    for q in tau_quantiles:
        if not 0.5 < q < 1:
            raise ValueError("tau quantiles must be in (0.5,1)")
        tau = float(np.quantile(tr, q, method="higher"))
        train_raw = np.maximum(0.0, tr - tau) * tw
        train_raw = train_raw / (np.sum(tw) + 1e-12)
        ref = robust_scale_reference(train_raw)
        train_center = float(np.median(train_raw))
        vn_raw = spectral_pressure(vn, nw, tau)
        vp_raw = spectral_pressure(vp, pw, tau)
        for eta in sigma_etas:
            floor = float(eta * ref)
            fit = {"median": train_center, "scale": max(
                1.4826 * np.median(np.abs(train_raw - train_center)),
                0.7413 * (np.quantile(train_raw, .75) - np.quantile(train_raw, .25)),
                floor), "floor_used": False}
            fit["floor_used"] = fit["scale"] == floor
            sn = max(0.0, (vn_raw - fit["median"]) / fit["scale"])
            sp = max(0.0, (vp_raw - fit["median"]) / fit["scale"])
            rows.append({"tau_quantile": float(q), "tau_res": tau,
                         "sigma_eta": float(eta), "sigma_min": floor,
                         "validation_normal_score": sn,
                         "validation_perturbation_score": sp,
                         "separation": sp - sn,
                         "floor_dominates": fit["floor_used"]})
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
    ix = np.flatnonzero(mask)
    return 0 if ix.size == 0 else 1 + int(np.sum(np.diff(ix) > merge_gap + 1))


def evaluate_alarm_channel(score, threshold, labels, events: Iterable[Event],
                           confirmation=2, merge_gap=1, dt_seconds=1.0):
    x = _finite_1d(score, "score")
    lab = np.asarray(labels)
    if lab.shape != x.shape:
        raise ValueError("labels must align with score")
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
        if not (0 <= ev.onset <= ev.end < len(x)):
            raise ValueError(f"invalid event bounds: {ev.name}")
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


def plateau_diagnostics(times, eta_cumulative, relative_range_limit=.05,
                        relative_slope_limit=.05, min_points=3):
    """Return all contiguous candidate windows; not a physical proof."""
    t = _finite_1d(times, "times")
    y = _finite_1d(eta_cumulative, "eta_cumulative")
    if t.shape != y.shape or np.any(np.diff(t) <= 0):
        raise ValueError("times and values must align; times strictly increase")
    if not 0 < relative_range_limit < 1 or not 0 < relative_slope_limit < 1:
        raise ValueError("relative limits must be in (0,1)")
    out = []
    for i in range(len(t) - min_points + 1):
        for j in range(i + min_points, len(t) + 1):
            yy, tt = y[i:j], t[i:j]
            scale = max(abs(float(np.median(yy))), 1e-12)
            rr = float(np.ptp(yy) / scale)
            slope = float(np.polyfit(tt, yy, 1)[0])
            rs = abs(slope) * float(tt[-1] - tt[0]) / scale
            if rr <= relative_range_limit and rs <= relative_slope_limit:
                out.append({"start": i, "end_exclusive": j,
                            "relative_range": rr, "relative_slope": rs,
                            "median": float(np.median(yy))})
    return out
