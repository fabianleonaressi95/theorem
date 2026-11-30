# SELF-CONTAINED REVIEW PROMPT — paste this entire file into Claude

You are an independent mathematical code auditor. You do NOT have repository
access; all material under audit is embedded below. Do not ask for the repo.

## Role
Audit the Python implementation of a Q6 (6-dimensional hypercube) monitoring
stack line-by-line against the mathematics it claims to implement. Find hidden
assumptions, implementation defects, and test-semantics gaps. Produce counter-
examples, not general warnings.

## Material under audit
Six files are embedded verbatim after this prompt, each delimited by
`===== FILE: <path> =====`:

1. `scripts/q6_dynamical_monitor.py` — Q6 boundary matrices, De Aquino
   response, pentagonal metric, Hodge features (SVD projectors), causal
   Green-Kubo integral, EDMD/Koopman fit and residuals, alarm components,
   `green_kubo_viscosity`.
2. `scripts/q6_monitoring_validation.py` — block bootstrap (quantile and
   mean), robust normalizers, tau/sigma sweep, Koopman aggregation, alarm
   latch `confirmed_alarm_mask`, `evaluate_alarm_channel`,
   `compare_hodge_gk_koopman`, `plateau_diagnostics`,
   `moving_block_bootstrap_mean`, `plateau_window_report`,
   `calibrate_alarm_threshold`, load-bin normalizers.
3. `tests/test_q6_dynamical_monitor.py`
4. `tests/test_q6_monitoring_validation.py`
5. `tests/test_q6_hgk_monitoring_suite.py` — Q6-01..10, GK-P01..08,
   MON-01..10 tagged tests.
6. `audits/q6_face_cochain_green_kubo.py` — exact rational audit of the
   cubical complex.

## Mathematical claims to verify (from the audit dossier)

- Q6 cubical complex: 64 vertices, 192 edges, 240 square faces, 160 cubes;
  B1 in Z^{64x192}, B2 in Z^{192x240}, B3 in Z^{240x160}; ranks 63/129/111;
  B1@B2=0, B2@B3=0; 2-skeleton Betti (1,0,111); H1=0 over Z (no torsion).
- Hodge: Delta1 = B1^T B1 + B2 B2^T is PSD; edge flow decomposes
  orthogonally into exact (im B1^T) + coexact (im B2) + harmonic
  (ker Delta1 = 0 for full Q6).
- Orientation covariance: flipping edge orientation e -> -e acts as
  B1' = B1 S, B2' = S B2 with S = diag(±1); Delta1' = S Delta1 S, so the
  spectrum is invariant.
- Green-Kubo: causal estimator uses only lags >= 0 with trapezoidal
  half-weight endpoints; eta_GK = V/(kB T) * integral.
- Block bootstrap: circular moving blocks preserve short-range dependence;
  valid as an estimator only under stationarity/weak dependence; finite CI
  width is NOT proof of convergence.
- plateau_window_report: bootstrap CI is for the MEAN of cumulative-integral
  values inside a selected window, NOT a CI for the infinite-time viscosity.
- EDMD: dictionary Phi, ridge least squares K_op = argmin ||Z' - K Z||_F,
  prediction residual, spectral residuals with tau_res threshold, modal
  drift; chronological holdout WITHOUT purge gap (known caveat).
- Alarm semantics: confirmed_alarm_mask latches after `confirmation`
  consecutive exceedances until first subthreshold sample; FPR per regime,
  FAR per episode with merge_gap, TTD in windows/seconds, lead vs reference.
- calibrate_alarm_threshold = empirical (1-target_fpr) quantile of
  validation-normal scores; NOT a finite-sample FPR guarantee under
  dependence or distribution shift.
- compare_hodge_gk_koopman checks array LENGTHS only, not timestamps;
  unseen-test isolation is a caller protocol, not enforced by types.

## Tasks (answer each explicitly)

1. EDMD: derive the ridge normal equations from the stated objective;
   verify row/column conventions, K orientation, left-eigenfunction use,
   controlled-input residual. Report any transpose/sign defect.
2. Robust normalizers: verify MAD factor 1.4826, IQR factor 0.7413,
   floor semantics, pooled-quantile use in sweep_tau_sigma, load-bin
   shrinkage edge cases (ties, constant channels, duplicate edges,
   empty/sparse bins).
3. Alarm latch: prove prefix-causality of confirmed_alarm_mask; then check
   whether upstream features/normalizers preserve causality (look-ahead
   through smoothing, normalization fitted on full series, etc.).
4. FPR/FAR/TTD/lead: audit definitions, episode merging (_episode_count),
   event bounds, dt_seconds validation, merge_gap semantics, duplicate
   event names.
5. plateau_window_report: verify the inclusion-maximal filter is correct
   (find a counterexample if not); check bootstrap block_length vs segment
   length edge cases; check _chunk_stability alignment.
6. green_kubo_viscosity / causal_green_kubo: verify the trapezoid weights,
   unbiased-vs-biased autocovariance normalization (divide by len(a) —
   is that consistent?), units contract.
7. Hidden leakage: find any path where test/unseen data influences fitted
   parameters, thresholds, or normalization.
8. For EVERY suspected bug: give a minimal executable counterexample
   (numpy code) and state whether current tests would catch it.

## Output format (mandatory)

- Prioritized bug list: CRITICAL / HIGH / MEDIUM / LOW.
- For each: file, function, line range, mathematical statement violated,
  minimal counterexample, suggested fix (diff or pseudocode), regression
  test that fails now and passes after fix.
- Explicit list of what you verified as CORRECT (so absence of comment is
  not misread as approval).
- State your model name/version and the date at the end.

Do not modify any repository. This is a read-only audit.

## EMBEDDED SOURCE FILES (verbatim)

===== FILE: scripts/q6_dynamical_monitor.py =====
"""NumPy-only Q6 nonlinear-response and dynamical-monitoring research scaffold."""
from __future__ import annotations
import itertools
from dataclasses import dataclass
from typing import Optional, Tuple, Dict
import numpy as np


def q6_boundaries() -> Tuple[np.ndarray, np.ndarray]:
    vertices=list(itertools.product((0,1), repeat=6))
    edges=[(v,i) for v in vertices for i in range(6) if v[i]==0]
    faces=[(v,i,j) for v in vertices for i in range(6) for j in range(i+1,6) if v[i]==v[j]==0]
    vi={v:k for k,v in enumerate(vertices)}; ei={e:k for k,e in enumerate(edges)}
    b1=np.zeros((64,192),dtype=np.int64); b2=np.zeros((192,240),dtype=np.int64)
    for k,(v,i) in enumerate(edges):
        w=list(v); w[i]=1; b1[vi[tuple(w)],k]=1; b1[vi[v],k]=-1
    for k,(v,i,j) in enumerate(faces):
        vi1=list(v); vi1[i]=1; vj1=list(v); vj1[j]=1
        b2[ei[(v,i)],k]=1; b2[ei[(tuple(vi1),j)],k]=1
        b2[ei[(v,j)],k]=-1; b2[ei[(tuple(vj1),i)],k]=-1
    return b1,b2


def de_aquino_response(xi):
    x=np.asarray(xi,dtype=float)
    if np.any(~np.isfinite(x)) or np.any(x<0): raise ValueError("xi must be finite and nonnegative")
    return 3.0-2.0*np.sqrt(1.0+x*x)


def de_aquino_observables(xi, xi_previous=None, dt=1.0):
    """Return [xi, F_DA(xi), delta-F, dxi/dt] as an optional feature block."""
    x=np.asarray(xi,dtype=float)
    f=de_aquino_response(x)
    if xi_previous is None:
        return np.stack([x,f,np.zeros_like(x),np.zeros_like(x)],axis=-1)
    xp=np.asarray(xi_previous,dtype=float)
    if dt<=0: raise ValueError("dt must be positive")
    fp=de_aquino_response(xp)
    return np.stack([x,f,f-fp,(x-xp)/dt],axis=-1)


def pentagonal_xi(q, gram5):
    q=np.asarray(q,dtype=float); g=np.asarray(gram5,dtype=float)
    if g.ndim!=2 or g.shape!=(q.shape[-1],q.shape[-1]) or not np.allclose(g,g.T):
        raise ValueError("gram5 must be symmetric and match q")
    if np.linalg.eigvalsh(g).min() < -1e-10: raise ValueError("gram5 must be positive semidefinite")
    return np.sqrt(np.maximum(np.einsum("...i,ij,...j->...",q,g,q),0.0))


def hodge_features(f,b1,b2,face_mask=None):
    f=np.asarray(f,dtype=float).reshape(-1); b1=np.asarray(b1,float); b2=np.asarray(b2,float)
    if b1.shape[1]!=f.size or b2.shape[0]!=f.size: raise ValueError("incompatible dimensions")
    if face_mask is not None:
        mask=np.asarray(face_mask,dtype=bool).reshape(-1)
        if mask.size!=b2.shape[1]: raise ValueError("face_mask must match face count")
        b2=b2[:,mask]
    if np.linalg.norm(b1@b2)>1e-9: raise ValueError("B1 @ B2 must vanish")
    tol=1e-10
    _,s,vh=np.linalg.svd(b1,full_matrices=False)
    keep=s>tol*s[0]
    vhk=vh[keep]
    pe=vhk.T@vhk
    u2,s2,_=np.linalg.svd(b2,full_matrices=False)
    keep2=s2>tol*s2[0] if s2.size else np.zeros(0,dtype=bool)
    pc=u2[:,keep2]@u2[:,keep2].T if keep2.any() else np.zeros((f.size,f.size))
    exact=pe@f; coexact=pc@f; harmonic=f-exact-coexact
    return {"exact":exact,"coexact":coexact,"harmonic":harmonic,
            "energies":np.array([exact@exact,coexact@coexact,harmonic@harmonic]),
            "divergence_energy":float(np.linalg.norm(b1@f)**2),
            "admitted_curl_energy":float(np.linalg.norm(b2.T@f)**2)}


def q6_snapshot(f,b1,b2,face_mask=None,memory_matrix=None):
    f=np.asarray(f,dtype=float).reshape(192); curl=np.asarray(b2,float).T@f
    hd=hodge_features(f,b1,b2,face_mask)
    d=np.r_[hd["energies"],hd["divergence_energy"],hd["admitted_curl_energy"]]
    vertices=list(itertools.product((0,1),repeat=6))
    edges=[(v,i) for v in vertices for i in range(6) if v[i]==0]
    phi=np.zeros(6); axis_e=np.zeros(6)
    for k,(_,a) in enumerate(edges): phi[a]+=f[k]; axis_e[a]+=f[k]**2
    pairs=list(itertools.combinations(range(6),2)); plane=np.zeros(15)
    faces=[(v,i,j) for v in vertices for i in range(6) for j in range(i+1,6) if v[i]==v[j]==0]
    for k,(_,i,j) in enumerate(faces): plane[pairs.index((i,j))]+=curl[k]**2
    h=np.r_[phi,axis_e,plane]
    g=np.zeros(36) if memory_matrix is None else np.asarray(memory_matrix,float).reshape(36)
    z=np.r_[f,d,curl,h,g]
    assert z.size==500
    return z,phi,hd


def causal_green_kubo(history,dt,max_lag):
    x=np.asarray(history,dtype=float)
    if x.ndim!=2 or x.shape[1]!=6 or x.shape[0]<max_lag+2: raise ValueError("history must be (n,6)")
    if dt<=0 or max_lag<1: raise ValueError("dt and max_lag must be positive")
    x=x-x.mean(axis=0,keepdims=True); cov=[]
    for lag in range(max_lag+1):
        a=x[lag:]; b=x[:len(x)-lag] if lag else x
        cov.append(a.T@b/len(a))
    return dt*(0.5*cov[0]+sum(cov[1:-1],np.zeros((6,6)))+0.5*cov[-1])


def robust_location_scale(x,floor=1e-9):
    x=np.asarray(x,dtype=float); med=np.nanmedian(x,axis=0)
    mad=1.4826*np.nanmedian(np.abs(x-med),axis=0)
    return med,np.maximum(mad,floor)


def calibrate_tau_res(validation_residuals,quantile=0.99):
    r=np.asarray(validation_residuals,dtype=float).reshape(-1); r=r[np.isfinite(r)]
    if r.size<20 or not 0.5<quantile<1: raise ValueError("need >=20 finite held-out residuals and quantile in (0.5,1)")
    return float(np.quantile(r,quantile,method="higher"))


def koopman_dictionary(z):
    x=np.asarray(z,dtype=float).reshape(-1)
    if x.size not in (500,504): raise ValueError("observable vector must have 500 base or 504 DA-augmented entries")
    selected=list(range(192,197))+list(range(438,459))+[0,1,2,31,32,63,64,95,96,127,128,159,160,191]
    q=x[selected]
    da=x[500:504] if x.size==504 else np.empty(0)
    return np.r_[1.0,x,q*q,np.sign(q)*np.log1p(np.abs(q)),da*da]


@dataclass
class EDMDModel:
    matrix: np.ndarray
    input_matrix: np.ndarray
    mean: np.ndarray
    scale: np.ndarray
    eigenvalues: np.ndarray
    eigenvectors: np.ndarray
    spectral_residuals: np.ndarray
    tau_res: float
    input_mean: np.ndarray
    input_scale: np.ndarray


def fit_edmd(z,inputs=None,ridge=1e-6,tau_quantile=0.99):
    z=np.asarray(z,dtype=float)
    if z.ndim!=2 or z.shape[1] not in (500,504) or z.shape[0]<30: raise ValueError("z must have shape (n>=30,500 or 504)")
    # Establish the chronological train/held-out boundary before fitting ANY
    # scale. Robust statistics must not see the held-out transitions.
    n=len(z)-1; cut=max(20,int(.7*n))
    if n-cut<5: raise ValueError("need at least five held-out transitions")
    mu,sd=robust_location_scale(z[:cut+1]); x=(z-mu)/sd
    psi=np.vstack([koopman_dictionary(row) for row in x])
    if inputs is None:
        u=np.empty((len(psi)-1,0)); am=np.empty(0); ass=np.empty(0)
    else:
        a=np.asarray(inputs,dtype=float)
        if a.shape[0]!=len(z)-1: raise ValueError("inputs must align with z[t] -> z[t+1]")
        am,ass=robust_location_scale(a[:cut]); u=(a-am)/ass
    xtr=np.hstack([psi[:cut],u[:cut]]); ytr=psi[1:cut+1]
    coef=np.linalg.solve(xtr.T@xtr+ridge*np.eye(xtr.shape[1]),xtr.T@ytr)
    k=coef[:psi.shape[1],:].T
    b=coef[psi.shape[1]:,:].T if u.shape[1] else np.zeros((psi.shape[1],0))
    # Koopman eigenfunctions are left eigenvectors of the fitted state-to-observable map.
    vals,vecs=np.linalg.eig(k.T); xv,yv=psi[cut:-1],psi[cut+1:]
    residuals=[]
    uval=u[cut:]
    for lam,w in zip(vals,vecs.T):
        forced=(uval@(b.T@w)) if u.shape[1] else 0.0
        residuals.append(np.linalg.norm(yv@w-lam*(xv@w)-forced)/(np.linalg.norm(xv@w)+1e-12))
    residuals=np.asarray(residuals,float)
    return EDMDModel(k,b,mu,sd,vals,vecs,residuals,calibrate_tau_res(residuals,tau_quantile),am,ass)


def koopman_prediction_residual(model,z_prev,z_now,input_now=None):
    p=koopman_dictionary((np.asarray(z_prev)-model.mean)/model.scale)
    y=koopman_dictionary((np.asarray(z_now)-model.mean)/model.scale)
    pred=model.matrix@p
    if input_now is not None and model.input_matrix.shape[1]:
        u=(np.asarray(input_now,float)-model.input_mean)/model.input_scale
        pred+=model.input_matrix@u
    return float(np.linalg.norm(y-pred)/(np.linalg.norm(p)+1e-12))


def green_kubo_viscosity(stress,dt,max_lag,volume,temperature,kB=1.0):
    """Scalar Green-Kubo estimate eta_GK = V/(kB T) * int_0^T C(t) dt.

    ``stress`` must be an explicit 1-D stress observable series; a dataset
    without a physical stress channel is rejected rather than silently
    reinterpreted.  This is a correlation-integral estimate: it does not
    by itself establish equilibrium or identify a physical viscosity.
    """
    if stress is None: raise ValueError("stress observable series is required")
    x=np.asarray(stress,dtype=float)
    if x.ndim!=1 or not np.all(np.isfinite(x)): raise ValueError("stress must be a finite 1-D series")
    if max_lag<1 or x.size<max_lag+2: raise ValueError("max_lag too large for series")
    if dt<=0 or volume<=0 or temperature<=0 or kB<=0: raise ValueError("dt, volume, temperature, kB must be positive")
    x=x-x.mean()
    cov=[]
    for lag in range(max_lag+1):
        a=x[lag:]; b=x[:len(x)-lag] if lag else x
        cov.append(float(a@b/len(a)))
    integral=dt*(0.5*cov[0]+sum(cov[1:-1])+0.5*cov[-1])
    return float(volume/(kB*temperature)*integral)


def koopman_alarm_components(prediction_residual,spectral_residuals,modal_weights,
                              spectral_drift,baseline,tau_res):
    sr=np.asarray(spectral_residuals,float); aw=np.asarray(modal_weights,float)
    if sr.shape!=aw.shape: raise ValueError("spectral residuals and weights must match")
    pressure=float(np.sum(aw*np.maximum(0,sr-tau_res))/(np.sum(aw)+1e-12))
    raw={"pred":prediction_residual,"spec":pressure,"drift":spectral_drift}; out={}
    for key,value in raw.items():
        med,scale=baseline[key]; out[key]=max(0.0,(float(value)-med)/(scale+1e-9))
    return out


def hodge_alarm(energies,baseline_median,baseline_mad):
    e=np.asarray(energies,float); m=np.asarray(baseline_median,float)
    s=np.maximum(np.asarray(baseline_mad,float),1e-9)
    return float(np.linalg.norm(np.maximum(0,(e-m)/s)))

===== FILE: scripts/q6_monitoring_validation.py =====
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
    if n_bins < 1 or min_bin_count < 1 or shrinkage_kappa < 0:
        raise ValueError("invalid bin/shrinkage settings")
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
                     min_points):
    """Count the longest run of adjacent length-min_points stable chunks."""
    best = run = 0
    n = len(values)
    for start in range(0, n - min_points + 1, min_points):
        yy = values[start:start + min_points]
        tt = times[start:start + min_points]
        scale = max(abs(float(np.median(yy))), 1e-12)
        rr = float(np.ptp(yy) / scale)
        slope = float(np.polyfit(tt, yy, 1)[0])
        rs = abs(slope) * float(tt[-1] - tt[0]) / scale
        stable = rr <= relative_range_limit and rs <= relative_slope_limit
        run = run + 1 if stable else 0
        best = max(best, run)
    return best


def plateau_window_report(times, eta_cumulative, relative_range_limit=.05,
                          relative_slope_limit=.05, min_points=3,
                          block_lengths=(4, 8, 16), n_boot=500, seed=0,
                          ci_relative_limit=.20, persistence_windows=3):
    """Screen plateau candidates with bootstrap CI, persistence, robustness.

    A candidate window is accepted only if (a) at least
    ``persistence_windows`` adjacent ``min_points`` chunks inside it are
    themselves stable, and (b) the relative bootstrap CI width of the
    window mean stays below ``ci_relative_limit`` for every block length.
    This is a screening diagnostic, not a proof of convergence or of
    physical equilibrium.
    """
    t = _finite_1d(times, "times")
    y = _finite_1d(eta_cumulative, "eta_cumulative")
    if t.shape != y.shape or np.any(np.diff(t) <= 0):
        raise ValueError("times and values must align; times strictly increase")
    if not block_lengths or any(b < 1 for b in block_lengths):
        raise ValueError("block_lengths must be positive")
    candidates = plateau_diagnostics(t, y, relative_range_limit,
                                     relative_slope_limit, min_points)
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
        accepted = (bool(boots) and persistence >= persistence_windows and
                    all(w <= ci_relative_limit for w in ci_widths))
        rows.append({"start": i, "end_exclusive": j,
                     "start_time": float(tt[0]), "end_time": float(tt[-1]),
                     "median_eta": float(np.median(seg)),
                     "relative_range": cand["relative_range"],
                     "relative_slope": cand["relative_slope"],
                     "persistence_chunks": int(persistence),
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
                           "persistence_windows": persistence_windows}}

===== FILE: tests/test_q6_dynamical_monitor.py =====
import numpy as np
import pytest
from scripts.q6_dynamical_monitor import (
    q6_boundaries,de_aquino_response,de_aquino_observables,pentagonal_xi,hodge_features,q6_snapshot,
    causal_green_kubo,calibrate_tau_res,fit_edmd,koopman_prediction_residual,
    koopman_alarm_components,
)

def test_q6_chain_and_ranks():
    b1,b2=q6_boundaries()
    assert b1.shape==(64,192) and b2.shape==(192,240)
    assert np.array_equal(b1@b2,np.zeros((64,240),dtype=int))
    assert np.linalg.matrix_rank(b1)==63 and np.linalg.matrix_rank(b2)==129

def test_full_q6_harmonic_one_space_is_zero():
    b1,b2=q6_boundaries(); rng=np.random.default_rng(7)
    for _ in range(3):
        h=hodge_features(rng.normal(size=192),b1,b2)
        assert np.linalg.norm(h["harmonic"])<1e-8

def test_masked_faces_can_leave_harmonic_residual():
    b1,b2=q6_boundaries(); mask=np.zeros(240,dtype=bool)
    h=hodge_features(np.random.default_rng(11).normal(size=192),b1,b2,mask)
    assert np.linalg.norm(h["harmonic"])>1e-8

def test_de_aquino_feature():
    xstar=np.sqrt(5)/2
    assert de_aquino_response(0)==pytest.approx(1)
    assert de_aquino_response(xstar)==pytest.approx(0,abs=1e-12)
    assert np.all(np.diff(de_aquino_response([0,.5,1]))<0)
    assert np.allclose(pentagonal_xi([[1,0],[0,1]],np.diag([1,4])),[1,2])
    da=de_aquino_observables(np.array([.5,1.]),np.array([.4,.9]),dt=.2)
    assert da.shape==(2,4) and np.all(np.isfinite(da))

def test_snapshot_and_causal_memory():
    b1,b2=q6_boundaries(); z,s,_=q6_snapshot(np.arange(192.),b1,b2)
    assert z.shape==(500,) and s.shape==(6,)
    memory=np.eye(6)
    zm,_,_=q6_snapshot(np.arange(192.),b1,b2,memory_matrix=memory)
    assert np.allclose(zm[-36:],np.eye(6).reshape(-1))
    k=causal_green_kubo(np.arange(120.).reshape(20,6),.1,4)
    assert k.shape==(6,6)

def test_tau_requires_heldout_samples():
    assert calibrate_tau_res(np.linspace(0,1,100),.99)==pytest.approx(1)
    with pytest.raises(ValueError): calibrate_tau_res(np.arange(10.))

def test_edmd_prediction_and_alarm_channels():
    rng=np.random.default_rng(19); z=np.zeros((90,500)); x=0.
    for t in range(len(z)):
        x=.8*x+.05*rng.normal(); z[t,0]=x; z[t,192]=x*x; z[t,438]=abs(x)
    model=fit_edmd(z,ridge=1e-3)
    assert np.isfinite(koopman_prediction_residual(model,z[-2],z[-1]))
    out=koopman_alarm_components(2.,np.array([.2,.8]),np.array([1.,2.]),.3,
        {"pred":(1.,.5),"spec":(0.,.1),"drift":(.1,.1)},.4)
    assert set(out)=={"pred","spec","drift"} and all(v>=0 for v in out.values())

===== FILE: tests/test_q6_monitoring_validation.py =====
import numpy as np
import pytest

from scripts.q6_monitoring_validation import (
    Event, moving_block_bootstrap_quantile, calibrate_tau_res_block_bootstrap, robust_scale_reference,
    spectral_pressure, fit_robust_normalizer, apply_robust_normalizer,
    sweep_tau_sigma, koopman_aggregate, confirmed_alarm_mask,
    evaluate_alarm_channel, compare_hodge_gk_koopman, plateau_diagnostics,
    fit_robust_scale, fit_load_binned_normalizers,
    apply_load_binned_normalizers, calibrate_alarm_threshold,
)


def test_block_bootstrap_is_reproducible_and_returns_interval():
    x = np.sin(np.arange(300) / 7.0) + np.random.default_rng(1).normal(0, .1, 300)
    a = moving_block_bootstrap_quantile(x, .95, 12, 200, seed=4)
    b = moving_block_bootstrap_quantile(x, .95, 12, 200, seed=4)
    assert a == b
    assert a["ci_low"] <= a["ci_high"] and np.isfinite(a["threshold"])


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
    assert r["events"][0]["ttd_windows"] == 1
    assert r["events"][0]["lead_windows"] == 2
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


def test_mad_iqr_hybrid_scale_ablation_and_floor():
    x = np.r_[np.zeros(80), np.ones(20)]
    mad = fit_robust_scale(x, 1e-4, "mad")
    iqr = fit_robust_scale(x, 1e-4, "iqr")
    hybrid = fit_robust_scale(x, 1e-4, "hybrid")
    assert mad["scale"] >= 1e-4
    assert iqr["scale"] >= 1e-4
    assert hybrid["scale"] == pytest.approx(max(mad["scale"], iqr["scale"]))
    assert fit_robust_scale(np.zeros(50), .01)["floor_used"]


def test_load_bins_shrinkage_and_global_fallback_are_explicit():
    load = np.r_[np.zeros(40), np.ones(40), np.full(5, 2.0)]
    signal = np.r_[np.zeros(40), np.ones(40), np.full(5, 3.0)]
    fit = fit_load_binned_normalizers(
        load, {"spec": signal}, n_bins=3, sigma_min=.01,
        min_bin_count=50, shrinkage_kappa=20, scale_method="hybrid")
    out = apply_load_binned_normalizers(load, {"spec": signal}, fit)["spec"]
    assert out["score"].shape == signal.shape
    assert "shrinkage" in set(out["fallback"])
    assert np.all(np.isfinite(out["score"]))


def test_alarm_threshold_is_validation_normal_quantile():
    x = np.arange(100.0)
    assert calibrate_alarm_threshold(x, .01) == 99
    with pytest.raises(ValueError):
        calibrate_alarm_threshold(x, 1.0)


def test_tau_sigma_sweep_accepts_window_by_mode_residuals():
    rng = np.random.default_rng(42)
    tr = rng.normal(0, .1, (100, 4))
    vn = rng.normal(0, .1, (40, 4))
    vp = rng.normal(.4, .1, (40, 4))
    rows = sweep_tau_sigma(
        tr, np.ones(4), vn, np.ones(4), vp, np.ones(4),
        tau_quantiles=(.9, .99), sigma_etas=(.01, .1))
    assert len(rows) == 4
    assert all(r["normal_q99"] >= 0 for r in rows)
    assert all(r["perturbation_activation_fraction"] if "perturbation_activation_fraction" in r else
               r["validation_perturbation_activation_fraction"] >= 0 for r in rows)


def test_tau_res_block_bootstrap_calibration_contract():
    x = np.sin(np.arange(240) / 5.0) + np.random.default_rng(8).normal(0, .05, 240)
    out = calibrate_tau_res_block_bootstrap(x, .95, block_length=10,
                                            n_boot=200, seed=3)
    assert out["quantile"] == .95
    assert out["block_length"] == 10
    assert out["ci_low"] <= out["ci_high"]

===== FILE: tests/test_q6_hgk_monitoring_suite.py =====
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
    b1, b2 = _b1_b2()
    assert np.linalg.matrix_rank(b1) == 63
    assert np.linalg.matrix_rank(b2) == 129


def test_Q6_07_betti_of_two_skeleton():
    # monitoring complex is the 2-skeleton: no 3-cells fill the faces
    b1, b2 = _b1_b2()
    r1 = np.linalg.matrix_rank(b1)
    r2 = np.linalg.matrix_rank(b2)
    beta0 = 64 - r1
    beta1 = 192 - r1 - r2
    beta2 = 240 - r2
    assert (beta0, beta1, beta2) == (1, 0, 111)
    # cross-check against the audited cubical report
    report = build_report()
    assert report["boundary_ranks_B1_B2_B3"] == {1: 63, 2: 129, 3: 111}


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

===== FILE: audits/q6_face_cochain_green_kubo.py =====
"""Exact incidence audit for the standard cubical 6-cube through degree 3.

No numerical linear algebra is used. Cells are oriented by increasing free
coordinate directions; boundary matrices have integer entries.
"""
from __future__ import annotations

from fractions import Fraction
from itertools import combinations, product
from math import comb


def cells(n: int, k: int) -> list[tuple[int, ...]]:
    """Encode a cell by a length-n tuple: -1 means free, 0/1 fixed."""
    out = []
    for free in combinations(range(n), k):
        free_set = set(free)
        fixed_axes = [i for i in range(n) if i not in free_set]
        for bits in product((0, 1), repeat=n-k):
            cell = [0] * n
            for i in free:
                cell[i] = -1
            for i, bit in zip(fixed_axes, bits):
                cell[i] = bit
            out.append(tuple(cell))
    return out


def boundary_columns(n: int, k: int):
    """Return k-cells, (k-1)-cells, and sparse columns of partial_k."""
    source = cells(n, k)
    target = cells(n, k - 1)
    target_index = {cell: i for i, cell in enumerate(target)}
    columns: list[dict[int, int]] = []
    for cell in source:
        free_axes = [i for i, value in enumerate(cell) if value == -1]
        col: dict[int, int] = {}
        for r, axis in enumerate(free_axes):
            sign = 1 if r % 2 == 0 else -1
            for side, coefficient in ((0, -sign), (1, sign)):
                face = list(cell)
                face[axis] = side
                idx = target_index[tuple(face)]
                col[idx] = col.get(idx, 0) + coefficient
        columns.append({i: v for i, v in col.items() if v})
    return source, target, columns


def exact_rank(columns: list[dict[int, int]]) -> int:
    """Exact column rank by sparse Fraction Gaussian elimination."""
    basis: dict[int, dict[int, Fraction]] = {}
    for raw in columns:
        v = {i: Fraction(x) for i, x in raw.items() if x}
        while v:
            pivot = min(v)
            if pivot not in basis:
                scale = v[pivot]
                basis[pivot] = {i: x / scale for i, x in v.items()}
                break
            factor = v[pivot]
            for i, x in basis[pivot].items():
                new = v.get(i, Fraction(0)) - factor * x
                if new:
                    v[i] = new
                else:
                    v.pop(i, None)
    return len(basis)


def composition_is_zero(left_columns, right_columns) -> bool:
    """Check (partial_{k-1} partial_k)=0 column by column."""
    for col in right_columns:
        result: dict[int, int] = {}
        for mid, coefficient in col.items():
            for row, value in left_columns[mid].items():
                result[row] = result.get(row, 0) + coefficient * value
        if any(result.values()):
            return False
    return True


def build_report() -> dict:
    data = {k: boundary_columns(6, k) for k in (1, 2, 3)}
    counts = {k: len(data[k][0]) for k in (1, 2, 3)}
    ranks = {k: exact_rank(data[k][2]) for k in (1, 2, 3)}
    identities = {
        "B1_B2_zero": composition_is_zero(data[1][2], data[2][2]),
        "B2_B3_zero": composition_is_zero(data[2][2], data[3][2]),
    }
    closed_2_cochain_dimension = counts[2] - ranks[3]
    # Derive the exact spectrum from tensor-product multiplicities:
    # m_p(2(p+j)) = C(6,p) C(6-p,j). For each positive eigenvalue,
    # exact degree-2 multiplicity = m_1(lambda) - m_0(lambda).
    closed_spectrum = {}
    for level in range(1, 7):
        eigenvalue = 2 * level
        m0 = comb(6, level)
        m1 = 6 * comb(5, level - 1)
        multiplicity = m1 - m0
        if multiplicity:
            closed_spectrum[eigenvalue] = multiplicity
    if sum(closed_spectrum.values()) != closed_2_cochain_dimension:
        raise ArithmeticError("tensor-product spectrum does not fill ker(B3^T)")
    green_kubo_trace = sum(
        (Fraction(multiplicity, eigenvalue)
         for eigenvalue, multiplicity in closed_spectrum.items()),
        Fraction(0, 1),
    )
    isotropic_green_kubo_coefficient = green_kubo_trace / closed_2_cochain_dimension
    return {
        "n": 6,
        "cell_counts_C1_C2_C3": counts,
        "boundary_ranks_B1_B2_B3": ranks,
        "boundary_identities": identities,
        "closed_2_cochain_dimension": closed_2_cochain_dimension,
        "harmonic_2_cochain_dimension": counts[2] - ranks[2] - ranks[3],
        "closed_2_hodge_spectrum": closed_spectrum,
        "green_kubo_trace_sum_m_over_lambda": str(green_kubo_trace),
        "isotropic_green_kubo_coefficient": str(isotropic_green_kubo_coefficient),
        "projector": "P_cl = I_240 - B3 (B3^T B3)^+ B3^T",
        "inner_product": "standard Euclidean inner product in the oriented cell bases",
        "arithmetic": "exact integers and rational Gaussian elimination",
    }


def main() -> None:
    import json
    report = build_report()
    print(json.dumps(report, indent=2))
    if not all(report["boundary_identities"].values()):
        raise SystemExit("boundary identity failed")
    if report["boundary_ranks_B1_B2_B3"] != {1: 63, 2: 129, 3: 111}:
        raise SystemExit("unexpected exact boundary ranks")
    if report["closed_2_cochain_dimension"] != 129:
        raise SystemExit("unexpected closed 2-cochain dimension")
    if report["harmonic_2_cochain_dimension"] != 0:
        raise SystemExit("unexpected H^2 dimension")


if __name__ == "__main__":
    main()

