# SELF-CONTAINED ADVERSARIAL REVIEW PROMPT — paste this entire file into Grok

You are a red-team mathematician. You do NOT have repository access; all
material is embedded below. Your job is to BREAK the implementation, not to
praise it.

## Material under audit
Seven files embedded verbatim, delimited by `===== FILE: <path> =====`:

1. `scripts/q6_dynamical_monitor.py`
2. `scripts/q6_monitoring_validation.py`
3. `tests/test_q6_dynamical_monitor.py`
4. `tests/test_q6_monitoring_validation.py`
5. `tests/test_q6_hgk_monitoring_suite.py`
6. `audits/q6_face_cochain_green_kubo.py`
7. `research/Q6_FOUR_SUITE_MATHEMATICAL_AUDIT_2026-11-30.md` — the claims
   dossier itself (attack its theorems too).

## System description (claims to attack)

- Q6 = 6-cube {0,1}^6: 64 vertices, 192 edges, 240 faces, 160 cubes.
  Cellular chain complex with B1 (64x192), B2 (192x240), B3 (240x160),
  ranks 63/129/111, Betti of the 2-skeleton (1,0,111), H1=0 over Z.
- Edge 1-cochains get a Hodge decomposition via SVD projectors onto
  im(B1^T) and im(B2); harmonic part should vanish on full Q6.
- Monitoring: per-window scores from three channels (Hodge energy
  residuals, causal Green-Kubo correlation memory, EDMD/Koopman prediction
  residuals), robust-normalized against training-normal data, thresholds
  frozen on validation-normal data, alarms latched after `confirmation`
  consecutive exceedances.
- Plateau screening: cumulative Green-Kubo integral must show a stable
  window (relative range AND relative slope <= 5%) persisting over >=3
  adjacent chunks, with block-bootstrap CI width <=20% at several block
  lengths.

## Required attacks — construct MINIMAL NUMERIC COUNTEREXAMPLES

1. Q6/complex: orientation sign errors, duplicate or missing cells,
   face_mask subsets that change homology unexpectedly, weighted/star
   pathologies, rank tolerance flips between numpy versions.
2. Green-Kubo: linear drift producing a false plateau, logarithmic or
   slow drift, oscillatory tails, negative long-time correlations,
   nonstationarity, burn-in violations, wrong intensive/extensive stress
   convention, anisotropy hidden by averaging.
3. Bootstrap: dependence longer than block size, structural breaks, heavy
   tails, circular wrap-around artefacts, block_length ~= n, false
   confidence from a smooth cumulative curve.
4. EDMD/Koopman: ill-conditioned Gram, nonnormal K, nearly defective
   eigenvalues, dictionary misspecification, partial observability,
   omitted exogenous input, overlapping windows leaking across
   train/held-out.
5. Monitoring: same-length but time-shifted channels, future leakage
   through normalization/smoothing fitted on the full series, duplicate
   event names, dt<=0 or NaN thresholds, merge_gap boundary cases, class
   imbalance, unseen distribution shift.
6. plateau_window_report specifically: find inputs where the
   inclusion-maximal filter drops the TRUE plateau or keeps a spurious
   one; where _chunk_stability counts chunks that are not actually
   adjacent in time; where bootstrap CI is meaningless (e.g., segment
   length < block size handled? periodic/circular wrap creating fake
   stability).
7. Semantics: any code path or docstring that could let an anomaly score
   be misread as proof of attack, block invalidity, or consensus failure.

## Output format (mandatory)

For each attack: minimal numpy/python counterexample (executable), what it
falsifies (theorem / code claim / test claim / deployment assumption only),
severity (CRITICAL/HIGH/MEDIUM/LOW), and a regression-test specification.
End with a severity-ranked summary table. State model name/version and date.

## EMBEDDED SOURCE FILES AND CLAIMS DOSSIER (verbatim)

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

===== FILE: research/Q6_FOUR_SUITE_MATHEMATICAL_AUDIT_2026-11-30.md =====
# Mathematical audit of the four Q6 monitoring suites

**Date:** 30 November 2026  
**Scope:** mathematical reconstruction of the code merged in PR #631 and PR #633.  
**Status:** independent audit draft. It does not claim that every implementation detail has already been formally proved or physically validated.

## 0. Epistemic contract

This dossier separates five kinds of evidence:

1. **Theorem/proof:** follows from stated mathematical hypotheses by derivation.
2. **Exact certificate:** finite integer/rational computation, reproducible without floating-point rank decisions.
3. **Numerical regression:** floating-point computation with tolerances and specified software/runtime.
4. **Statistical diagnostic:** an estimator or screening rule whose inferential validity requires stochastic assumptions.
5. **Physical validation:** requires a specified physical model, observables, units, thermodynamic state and independent experiment/simulation.

A passing unit test is evidence for the implementation of a stated finite calculation. It is not, by itself, a proof of a theorem, a guarantee of statistical generalization, a physical measurement, or a blockchain validity/security certificate.

The four components are: **(I) Q6 cellular Hodge**, **(II) Green–Kubo and block-bootstrap plateau screening**, **(III) Koopman/EDMD**, and **(IV) anomaly-monitoring and event evaluation**.

---

# I. Q6 cubical chain complex and cellular Hodge theory

## I.1 Cells and dimensions

Let I=[0,1] be the unit interval as a one-dimensional CW complex, with two vertices and one oriented edge. The six-dimensional cube is Q6=I^6. A k-cell is specified by choosing k free coordinate directions and fixing each of the other 6-k coordinates to either 0 or 1. Therefore
\[
N_k=\binom{6}{k}2^{6-k}.
\]
In particular,
\[
N_0=2^6=64,\quad N_1=6\,2^5=192,\quad
N_2=\binom62 2^4=240,\quad N_3=\binom63 2^3=160.
\]
This proves the counts used by Q6-01. It also explains why the monitoring complex is specifically the 2-skeleton: it retains C0,C1,C2, but omits C3 and higher cells.

## I.2 Orientation and the boundary formula

Order the coordinate directions 1<...<6. If a k-cell has free directions i1<...<ik, orient it by dx_i1 wedge ... wedge dx_ik. Its cellular boundary is
\[
\partial_k [i_1,\ldots,i_k]
 =\sum_{r=1}^k(-1)^{r-1}
 \bigl([x_{i_r}=1]-[x_{i_r}=0]\bigr),
\]
with all other free directions and fixed coordinates retained.

For two distinct directions i_r,i_s, the codimension-two face obtained by fixing both coordinates occurs twice in ∂_{k-1}∂_k: once by fixing i_r first and then i_s, and once in the reverse order. The two coefficients differ by one transposition in the alternating sign, hence cancel. Every codimension-two face is obtained in exactly these two orders. Thus
\[
\boxed{\partial_{k-1}\partial_k=0.}
\]
In matrix notation this is B_{k-1}B_k=0. For the edge/face boundary matrices this gives B1 B2=0, the exact integer identity in Q6-05. The analogous identity B2 B3=0 is checked by the independent degree-three audit.

The entries 0,±1 and the two positive/two negative entries in each square boundary follow from this orientation convention (Q6-03/04); they are not independent physical assumptions.

## I.3 Exact ranks and Betti numbers

The rank statements can be derived without a floating-point SVD.

Over a field F, the cellular chain complex of Q6 is the tensor product of six copies of the interval chain complex. The interval has
\[
0\longrightarrow F
\xrightarrow{\partial_1}
F^2\longrightarrow0,\qquad
\partial_1(e)=v_1-v_0.
\]
Its only homology is one-dimensional in degree zero: ker ∂1=0 and F^2/im ∂1 is isomorphic to F. Since tensor products of chain complexes over a field obey the Künneth formula, the product cube has
\[
H_0(Q_6;F)\cong F,\qquad H_k(Q_6;F)=0\quad(k>0).
\]
The graph Q6^(1) is connected, so
\[
\operatorname{rank}B_1=N_0-\beta_0=64-1=63.
\]
Adding cells of dimension 3 cannot change H1, so the 2-skeleton also has β1=0. Rank-nullity gives
\[
\operatorname{rank}B_2
=\dim\ker B_1-\beta_1
=(192-63)-0=129.
\]
For the full cube, β2=0, and hence
\[
\operatorname{rank}B_3=\dim\ker B_2=240-129=111.
\]
For the 2-skeleton there are no 3-cells in its chain complex, so its second Betti number is instead
\[
\beta_2(Q_6^{(2)})=\dim\ker B_2=240-129=111.
\]
Thus
\[
\boxed{(\beta_0,\beta_1,\beta_2)_{Q_6^{(2)}}=(1,0,111)}
\]
while the full six-cube has zero higher Betti numbers. These are not contradictory: the 111 two-dimensional cycles are filled by 3-cells in the full cube.

The rank values 63,129,111 therefore have a topological derivation. The independent script audits/q6_face_cochain_green_kubo.py also computes the ranks by sparse rational Gaussian elimination (Fraction) and checks both boundary compositions exactly. In contrast, calls to numpy.linalg.matrix_rank in tests are floating-point cross-checks, not exact certificates. The proof and exact rational audit are the primary evidence; floating-point rank checks are secondary.

## I.4 Discrete Hodge decomposition

Equip each cellular chain/cochain space with the standard Euclidean inner product in the declared oriented basis. On edge cochains f in C1(Q6;R), define
\[
\Delta_1=B_1^\top B_1+B_2B_2^\top.
\]
For every f,
\[
\langle f,\Delta_1f\rangle
=\|B_1f\|_2^2+\|B_2^\top f\|_2^2\ge0.
\]
Therefore Δ1 is symmetric positive semidefinite (Q6-08).

The chain identity implies
\[
\operatorname{im}B_1^\top\perp\operatorname{im}B_2,
\]
because <B1^T u,B2 v>=<u,B1 B2 v>=0. Moreover
\[
\ker\Delta_1=\ker B_1\cap\ker B_2^\top.
\]
In finite dimension,
\[
\boxed{C^1
=\operatorname{im}B_1^\top
\oplus\operatorname{im}B_2
\oplus\ker\Delta_1.}
\]
These are respectively exact/gradient, coexact/curl, and harmonic components. This is the finite-dimensional discrete Hodge theorem. The dimensions of the harmonic spaces equal the Betti numbers for the corresponding finite complex with this inner product.

For the full Q6 2-skeleton, β1=0, so ker Δ1={0}. If faces are masked, the new complex has fewer 2-cells; its first homology can become nonzero, and the harmonic edge component can therefore be nonzero. Q6-10 uses the perimeter of a square without its filling face: its single independent cycle gives β1=1.

The SVD projectors in hodge_features are numerical realizations of the orthogonal projections onto im B1^T and im B2. The rank tolerance is a numerical parameter; it does not replace the exact rank proof above. The returned harmonic component is the complement after these two orthogonal projections.

## I.5 Orientation-gauge covariance

Reversing selected edge orientations is represented by S=diag(s_e), s_e in {-1,+1}. The same chain complex in the new edge basis has
\[
B'_1=B_1S,\qquad B'_2=SB_2.
\]
Consequently
\[
\Delta'_1=(B'_1)^\top B'_1+B'_2(B'_2)^\top
=S\Delta_1S.
\]
Since S^T=S and S^2=I, this is an orthogonal similarity transformation. Thus the spectrum is invariant. This proves the mathematical content of Q6-09.

### Q6 test-to-proof crosswalk

| Test | Mathematical statement | What passing does not prove |
|---|---|---|
| Q6-01 | N0=64,N1=192,N2=240 from cell counting | No physical interpretation of Q6 |
| Q6-02 | Each cube vertex has degree 6 | No dynamics or security |
| Q6-03 | Oriented square boundary has two +1, two -1 incidences | No uniqueness of a physical orientation |
| Q6-04 | Boundary matrices have integer entries in {0,±1} and declared dimensions | No exact rank by itself |
| Q6-05 | B1 B2=0 in exact integer arithmetic | No guarantee arbitrary imported data are a valid complex |
| Q6-06 | Ranks 63,129 | Floating matrix_rank is not an exact certificate; cite tensor-product proof/rational audit |
| Q6-07 | 2-skeleton Betti vector (1,0,111), cross-checked against B3 rank | Do not call β2=111 logical qubits |
| Q6-08 | Δ1 symmetric PSD and Hodge energies nonnegative | No continuum Hodge-star metric or physical energy law |
| Q6-09 | Edge-orientation changes preserve the spectrum | No invariance under arbitrary geometric deformation |
| Q6-10 | Unfilled square has β1=1 | No claim about arbitrary masked Q6 subcomplexes |

---

# II. Green–Kubo, finite-time integration and block-bootstrap plateau screening

## II.1 Physical Green–Kubo identity and its hypotheses

For an equilibrium system at temperature T, let P_xy(t) be an intensive off-diagonal microscopic pressure/stress component, with its equilibrium mean removed:
\[
\delta P_{xy}(t)=P_{xy}(t)-\langle P_{xy}\rangle.
\]
Under equilibrium statistical mechanics, linear response, suitable stationarity/ergodicity and integrability of the stress autocorrelation, the shear viscosity is
\[
\boxed{\eta
=\frac{V}{k_BT}\int_0^\infty
\langle\delta P_{xy}(t)\delta P_{xy}(0)\rangle\,dt.}
\]
The equivalent formula uses the extensive momentum flux Π_xy=V P_xy with prefactor 1/(V k_B T). One must not mix the intensive and extensive conventions. The formula is a linear-response relation between a transport coefficient and the equilibrium correlation of its conjugate flux; it is not a definition of viscosity for an arbitrary scalar time series.

The finite-time estimator implemented in green_kubo_viscosity first demeans the supplied one-dimensional series p_0,...,p_{N-1}, computes
\[
\widehat C_\ell
=\frac{1}{N-\ell}\sum_{j=0}^{N-\ell-1}
(p_{j+\ell}-\bar p)(p_j-\bar p),
\]
and uses the trapezoidal rule
\[
\widehat I_L
=\Delta t\left[
\frac12\widehat C_0+
\sum_{\ell=1}^{L-1}\widehat C_\ell+
\frac12\widehat C_L
\right],
\qquad
\widehat\eta_L=\frac{V}{k_BT}\widehat I_L.
\]
This is a finite-sample, finite-cutoff estimator. It is not the infinite-time integral unless a separate convergence argument or validated physical plateau justifies that approximation.

**Important code boundary:** the function checks that a finite 1-D array is supplied, that the lag is admissible and that Δt,V,T,k_B are positive. It cannot determine whether the array really is a microscopic stress tensor component, whether it has the correct units, whether the stress is intensive, whether the trajectory is equilibrated, or whether the ensemble and dynamics satisfy linear-response assumptions. GK-P08 proves only input rejection/acceptance behavior for this API, not the physical identity of the input.

## II.2 Cumulative integral and plateau screening

Define the cumulative estimate
\[
\widehat\eta(t_L)=\frac{V}{k_BT}
\int_0^{t_L}\widehat C(t)\,dt.
\]
A plateau is a finite interval on which this cumulative curve is approximately stable. In the implementation, a candidate window W=[i,j) is screened by
\[
R(W)=\frac{\max_{k\in W}y_k-\min_{k\in W}y_k}
{\max(|\operatorname{median}_{k\in W}y_k|,\epsilon)}
\]
and
\[
S(W)=\frac{|\widehat b_W|(t_{j-1}-t_i)}
{\max(|\operatorname{median}_{k\in W}y_k|,\epsilon)},
\]
where b_W is the least-squares slope of y against time on the window. A candidate is retained when R(W) and S(W) are below the supplied relative limits.

plateau_window_report then:
1. retains inclusion-maximal candidate windows to avoid bootstrapping every nested subwindow;
2. divides each candidate into adjacent, non-overlapping chunks of min_points and counts the longest consecutive run of stable chunks;
3. applies the circular moving-block bootstrap to the values of the cumulative-integral curve inside the candidate window for each usable block length;
4. calculates the percentile interval for the mean of those window values;
5. accepts a candidate only if the persistence count is at least persistence_windows and every relative interval width is below ci_relative_limit.

This is a transparent screening rule. It is not a theorem that the infinite-time integral converges, that the system is at equilibrium, or that the selected plateau is the correct physical viscosity.

**Inferential limitation:** the bootstrap interval currently computed is an interval for the mean of cumulative-integral values within a selected window. It is not automatically a confidence interval for η_infinity, the terminal value of the cumulative integral, nor for the physical transport coefficient. The output should call it a *window-mean stability interval*, unless the estimator is changed and separately justified.

## II.3 Circular moving-block bootstrap

For observations x_0,...,x_{n-1} and block length b, the code chooses m=ceil(n/b) start indices uniformly and independently from {0,...,n-1}, takes circular blocks
\[
(x_s,x_{s+1},\ldots,x_{s+b-1})\quad(\text{indices mod }n),
\]
concatenates them and truncates to length n. The bootstrap statistic is the resampled sample mean. Repeating this B times yields percentile limits from the empirical bootstrap distribution.

The resampling construction is exact as an algorithm. Its use for inferential confidence intervals requires assumptions: typically stationarity and sufficiently weak dependence/mixing, with a block length that grows with sample size but remains small relative to n, e.g. b→infinity, b/n→0, under conditions appropriate to the statistic. A fixed grid such as (4,8,16) and a finite number of replicates is a sensitivity analysis, not an asymptotic consistency proof. Circular wrap-around is a resampling convention; it does not assert that the observed physical trajectory is periodic.

The AR(1) tests GK-P04/05 demonstrate on selected seeded examples that the block-bootstrap interval can be wider than the iid-bootstrap interval and that block-length sensitivity is reported. They do not prove this inequality for all dependent processes.

## II.4 Counterexample: local flatness does not imply convergence

Let y(t)=t, a strictly increasing unbounded cumulative curve. On a late window [T,T+L],
\[
\frac{\operatorname{range}(y)}{|\operatorname{median}(y)|}
\sim\frac{L}{T+L/2}\longrightarrow0
\quad\text{as }T\to\infty
\]
for fixed L. The normalized slope statistic has the same order. Thus a monotone linear drift can satisfy any fixed positive relative-flatness threshold on a sufficiently late fixed-width window, even though no finite plateau exists.

The existing GK-P03 exponential-growth test does not catch this counterexample. An adversarial regression must include linear drift at late times and a slowly varying unbounded curve. This is a genuine limitation of the relative criteria, not a reason to relabel a failed test as success.

### GK-P test-to-proof crosswalk

| Test | What is actually checked | What it does not prove |
|---|---|---|
| GK-P01 | Synthetic exponential correlation has known finite integral; screening finds a candidate near the analytic value | Physical GK validity or asymptotic convergence |
| GK-P02 | A synthetic constant tail is accepted | That real trajectories reach equilibrium |
| GK-P03 | One exponential-growth curve is rejected | Rejection of linear/slow drift or all nonstationarity |
| GK-P04 | One seeded AR(1) has wider block than iid interval | Universal superiority or bootstrap consistency |
| GK-P05 | One seed shows sensitivity to block length and reports it | Optimal block length or valid coverage |
| GK-P06 | Two scalar channels remain distinct; matrix input is rejected | Correct tensorial GK implementation |
| GK-P07 | Deterministic output does not depend on unrelated RNG use or labels | Independence from all held-out/test information in the caller |
| GK-P08 | Missing/nonfinite/short stress input is rejected | That supplied values are physically meaningful stress |

The current causal_green_kubo routine in q6_dynamical_monitor.py is a six-channel finite-history lag-correlation/memory descriptor. It is not the physical viscosity estimator. It demeans using the supplied history as a whole and should not be described as a strictly online causal filter unless its use is restricted to past-only windows.

---

# III. Koopman observables and EDMD

## III.1 Koopman operator and finite dictionary

Let F:X→X be a discrete-time state map. The Koopman operator acts on scalar observables g:X→C by
\[
(\mathcal K g)(x)=g(F(x)).
\]
Choose a finite dictionary Ψ(x)=(ψ_1(x),...,ψ_p(x))^T. EDMD seeks a finite matrix K such that
\[
\Psi(F(x))\approx K\Psi(x).
\]
For training transitions x_0,...,x_M, form row matrices
X_{j,:}=Ψ(x_j)^T and Y_{j,:}=Ψ(x_{j+1})^T. The ridge least-squares problem is
\[
\min_A\|XA-Y\|_F^2+\lambda\|A\|_F^2,
\]
whose normal-equation solution for λ>0 is
\[
A=(X^\top X+\lambda I)^{-1}X^\top Y.
\]
The implementation stores K=A^T, so that the column-observable convention is Ψ(x_{t+1})≈KΨ(x_t). This transpose convention must be preserved when interpreting eigenvectors.

With control/input features u_t, the regression is Y≈XA+UB, and the state-observable map and input map are the corresponding transposed blocks. Ridge regularization makes the finite-dimensional solve well-defined for λ>0; it does not guarantee that the chosen dictionary is Koopman-invariant or that the resulting eigenvalues approximate the true Koopman spectrum.

## III.2 Training-only scaling and chronological holdout

fit_edmd fixes a chronological cut before fitting the robust center/scale. The normalization statistics use only z_0,...,z_cut. The EDMD regression uses transitions before the cut; the residual calibration uses later transitions. This avoids direct leakage of held-out feature values into the fitted center and scale.

However, if successive z_t are overlapping windows or include a memory vector built from a long history, a chronological split alone does not ensure statistical independence between train and held-out data. A purge gap at least as large as the maximum feature memory/window overlap must be enforced by the data-preparation layer. The current function has no explicit purge_gap parameter, so this is a caller-side contract, not an API-enforced property.

## III.3 Eigenfunction residuals

If K^T w=λw, then the linear observable φ_w(x)=w^T Ψ(x) is an approximate Koopman eigenfunction:
\[
\varphi_w(F(x))-\lambda\varphi_w(x)\approx0.
\]
For held-out transitions, the code computes a normalized residual of the form
\[
r_w=
\frac{\|Y_{\rm val}w-\lambda X_{\rm val}w-\text{input contribution}\|_2}
{\|X_{\rm val}w\|_2+\epsilon}.
\]
The empirical quantile of these residuals is used as a calibration threshold τ_res. This is an empirical threshold for the selected finite dictionary and trajectory, not a residual bound valid for all states, not a spectral perturbation theorem, and not a formal ResDMD certificate.

The EDMD convergence literature gives operator/Galerkin convergence under sampling and function-space hypotheses; it does not imply convergence for an arbitrary finite feature dictionary or arbitrary nonstationary data. The Q6 dictionary's selected coordinates, squares, signed logarithms and optional De Aquino block are a modelling choice. No theorem currently proves that this dictionary spans an invariant subspace or that the De Aquino features correspond to an established physical law.

## III.4 Koopman channel aggregation

For nonnegative normalized component scores s=(s_pred,s_spec,s_drift) and weights w_i≥0, sum_i w_i=1, define
\[
A=\sum_iw_i s_i,\qquad c_i=w_i s_i.
\]
If A>0, attribution shares are q_i=c_i/A and sum_i q_i=1. If A=0, the implementation returns all shares zero to avoid division by zero. The optional bounded score is
\[
A_\kappa=1-e^{-\kappa A},\qquad \kappa>0.
\]
It satisfies 0≤Aκ<1 and dAκ/dA=κe^{-κA}>0, so it is a monotone compression, not a calibrated probability. The weights and contribution decomposition preserve channel attribution; they do not prove causal attribution of an anomaly.

### EDMD/Koopman audit obligations

- Check the regression convention and transpose at every eigenpair calculation.
- Report dictionary size, condition number, ridge parameter and sensitivity to dictionary changes.
- Report eigenvector/eigenfunction conditioning; nonnormal matrices can have highly sensitive eigenvalues/eigenvectors.
- Keep training, calibration and final test trajectories disjoint with a purge gap appropriate to feature memory.
- Treat held-out residuals as empirical diagnostics; do not call them formal ResDMD certificates without the required operator-norm/residual machinery.

---

# IV. Monitoring, calibration and event metrics

## IV.1 Robust normalization and the two distinct thresholds

For training-normal observations x_1,...,x_n, define
\[
m=\operatorname{median}(x),\quad
s_{\rm MAD}=1.4826\,\operatorname{median}|x_i-m|,
\]
and
\[
s_{\rm IQR}=0.7413\,(Q_{0.75}-Q_{0.25}).
\]
The implementation chooses MAD, IQR or their maximum (hybrid), then applies the positive scale floor s=max(s_raw,σ_min). A normalized one-sided score is
\[
z_t=\max\left(0,\frac{x_t-m}{s}\right).
\]
This construction is deterministic given the training sample and method. The numerical constants are normal-consistency factors for Gaussian data; they do not make the underlying signal Gaussian.

The spectral excess threshold is a different operation. For nonnegative modal weights a_j and residuals r_j,
\[
S_{\rm spec}
=\frac{\sum_j a_j(r_j-\tau_{\rm res})_+}
{\sum_j a_j+\epsilon}.
\]
Thus τ_res determines which residual excesses enter the numerator; σ_min lower-bounds the scale in the subsequent normalization. They must be calibrated and reported separately. Increasing the floor cannot be described as changing the residual-exceedance set.

The joint sweep obtains τ_res from training-normal residual quantiles, constructs the raw spectral score, fits center/scale on training-normal values and evaluates frozen candidates on validation-normal and validation-perturbation data. It does not accept a final-test argument. This is a useful API design, but it does not prevent a caller from accidentally passing contaminated data as training-normal; provenance and split enforcement remain responsibilities of the orchestration layer.

## IV.2 Load-conditioned normalizers

Training load values are partitioned by empirical quantile edges. For each signal channel and bin, robust center/scale statistics are estimated from training-normal observations only. Empty bins use global training statistics. Sparse bins use
\[
\gamma_n=\frac{n}{n+\kappa},\qquad
m_b=\gamma_n m_b^{\rm local}+(1-\gamma_n)m^{\rm global},
\]
\[
s_b=\gamma_n s_b^{\rm local}+(1-\gamma_n)s^{\rm global}.
\]
For n=0, the implementation uses the explicit global fallback. This is a shrinkage rule, not a Bayesian posterior unless a probabilistic model/prior is specified. The chosen κ, bin count and minimum count are hyperparameters and must be selected without final-test feedback.

## IV.3 Alarm confirmation and latching

Let u_t=1{s_t>θ}, and let m≥1 be the confirmation count. Define the run length
\[
r_t=\begin{cases}
r_{t-1}+1,&u_t=1,\\
0,&u_t=0.
\end{cases}
\]
The confirmed alarm is a_t=1{r_t≥m}. This is causal: a_t depends only on s_0,...,s_t. The implementation's active flag remains true after confirmation until the first subthreshold score, which resets the run and alarm. For any two sequences agreeing through time T, their alarm masks agree through T. This is the formal statement behind MON-02.

Caution: the MON-02 test currently perturbs only the future values passed to confirmed_alarm_mask. It proves the recurrence is causal, not that every upstream feature generator (Hodge, GK, Koopman, load binning, smoothing, normalization) is causal. That requires an end-to-end future-perturbation test on the raw trajectory and full pipeline.

## IV.4 Threshold calibration and finite-sample false-alarm control

calibrate_alarm_threshold returns the empirical (1-α)-quantile of validation-normal scores using NumPy's method="higher". This freezes a threshold based on normal validation data. It does not by itself guarantee an out-of-sample false-positive probability at most α, particularly with temporal dependence, distribution shift or a small calibration sample.

Under exchangeability, a finite-sample conformal upper-tail threshold can be based on the order statistic with index
\[
k=\left\lceil(n+1)(1-\alpha)\right\rceil,
\]
with threshold +infinity if k>n, and alarm rule s_new>q_(k). Even this guarantee requires exchangeability between calibration and future normal scores; time-series dependence generally requires block/conformal methods and additional assumptions. The current quantile method should therefore be described as empirical validation quantile calibration, not conformal FPR control.

## IV.5 FPR, FAR, detection delay and lead time

Let a_t in {0,1} be the confirmed alarm mask, and let R be a subset of windows in a declared normal regime. The implementation reports window-level false-positive occupancy
\[
\operatorname{FPR}(R)=
\frac{\sum_{t\in R}a_t}{|R|}.
\]
It separately counts contiguous alarm episodes after applying the selected merge_gap convention and reports
\[
\operatorname{FAR}_{1000}
=1000\frac{N_{\rm false\ alarm\ episodes}}{N_{\rm normal\ windows}}.
\]
These two quantities are not interchangeable: FPR is the fraction of normal windows flagged, while FAR is an episode count normalized by exposure.

For a labelled event with onset t0 and end t1, the first alarm in the event window is
\[
t_a=\min\{t\in[t_0,t_1]:a_t=1\}.
\]
If no such t exists, the event is missed. Otherwise TTD=t_a-t0 and TTD_seconds=(t_a-t0)Δt. If an independently defined reference time t_ref is supplied, lead time is t_ref-t_a. It must not be inferred from the alarm itself.

The metric implementation is deterministic given scores, labels, events and parameters. Its interpretation depends on correct event annotations, a declared sampling interval, a defensible merge-gap convention and a representative evaluation set. An additional edge case needs explicit treatment: FAR is currently computed by applying the normal-regime mask to the alarm mask and then counting episodes. If a single alarm episode starts during a perturbation and remains latched into a normal regime, this intersection can count its normal fragment as a false-alarm episode. The intended episode attribution rule (episode onset in normal time versus any alarm occupancy in normal time) must be declared and tested.

## IV.6 Three-sensor comparison and time alignment

The Hodge, GK and Koopman channels are evaluated separately using their own frozen thresholds. The comparison reports their per-channel FPR/FAR/TTD/misses and alert-time differences relative to Hodge. It does not fuse them into a single validity bit, and no channel is allowed to certify a cryptographic or ledger state transition.

**Implementation gap:** compare_hodge_gk_koopman receives arrays and labels but no timestamp vectors. Its shape checks can detect different lengths, not two same-length arrays sampled on different time grids. MON-01 currently tests only a length mismatch. A mathematical assertion of common temporal alignment requires explicit timestamps or a shared immutable window-index object, plus equality/monotonicity checks.

**Protocol gap:** unseen-test isolation is described in the register and reflected in the function signatures, but the code cannot prove the caller did not fit a threshold on unseen values and then pass it as normal_validation_scores. Add split provenance or a pipeline object that owns immutable train/validation/test partitions.

### MON test-to-proof crosswalk

| Test | Actual statement checked | Limitation |
|---|---|---|
| MON-01 | Different array lengths are rejected | Same-length timestamp mismatch is not detected |
| MON-02 | Confirmation/latch recurrence is prefix-causal | Upstream feature pipeline not tested for leakage |
| MON-03 | Threshold equals the requested empirical normal quantile | No finite-sample out-of-sample FPR guarantee |
| MON-04 | FPR is separately reported by declared regime | Depends on correct labels and sample representativeness |
| MON-05 | Episode counter obeys selected merge-gap rule on one example | No universal event-segmentation correctness; onset-regime attribution at normal/perturbation boundaries remains unspecified |
| MON-06 | TTD, seconds, misses and detection rate match a constructed example | Depends on event-window annotations |
| MON-07 | Lead time is computed only when an external reference is supplied | Does not establish that reference is physically meaningful |
| MON-08 | The test constructs a frozen threshold before adding an unseen event | API does not enforce data provenance |
| MON-09 | Single-channel and combined-report outputs agree | Does not prove sensor independence or superiority |
| MON-10 | Output schema contains no validity/consensus verdict | No guarantee downstream consumers will not misuse scores |

---

# V. Consolidated issues and required next tests

The following are open audit findings, not reasons to conceal or reinterpret the green CI:

1. **GK linear-drift counterexample:** add a late-window linear drift and slow unbounded drift regression; revise the plateau acceptance rule or explicitly report its false-positive limitation.
2. **Plateau uncertainty target:** rename the current bootstrap interval as a window-mean stability interval; if an interval for the plateau endpoint/physical η is required, define that estimator and bootstrap the estimator under justified assumptions.
3. **Physical stress typing:** introduce an explicit stress-observable contract containing tensor component, intensive/extensive convention, units, V,T,k_B,Δt, source/provenance and equilibrium/linear-response declarations. Validation can check metadata consistency but cannot prove the physical simulation was equilibrated.
4. **Time-grid identity:** pass timestamps/window IDs into the three-channel comparison; reject same-length but nonidentical grids.
5. **End-to-end causality:** perturb future raw observations, rerun all feature extraction and normalization, and prove the prefix scores/alarms are unchanged.
6. **Purged EDMD split:** expose a purge gap or accept pre-separated transition sets; test overlapping windows and memory features.
7. **Threshold uncertainty:** report calibration sample size and order-statistic index; consider conformal/block-conformal calibration only with explicit dependence assumptions.
8. **Event schema:** validate unique event names, bounds, positive dt_seconds, nonnegative merge gap and finite thresholds. Define whether false-alarm episodes are attributed by their onset regime or by any overlap with normal windows; test an alarm episode that crosses a perturbation/normal boundary.
9. **Exact ranks:** keep the Fraction-based exact audit as the certificate; do not elevate NumPy rank output to an exact theorem.
10. **Downstream semantics:** maintain the invariant anomaly detection ≠ attack attribution ≠ proof of violation ≠ ledger validity.

---

# VI. Literature crosswalk (DOI-first)

1. **Cellular Hodge decomposition:** Hansen & Ghrist, *Toward a spectral theory of cellular sheaves*, Journal of Applied and Computational Topology (2019), DOI https://doi.org/10.1007/s41468-019-00038-7. Supports the finite-dimensional Hilbert chain-complex decomposition and harmonic representatives. The Q6 proof above specializes the theorem to the ordinary cellular complex with Euclidean inner products.
2. **Hodge/combinatorial Laplacians:** Ribando-Gros et al., *Combinatorial and Hodge Laplacians: Similarities and Differences*, SIAM Review 66 (2024), DOI https://doi.org/10.1137/22M1482299. Important distinction: a purely combinatorial Laplacian uses incidence data; geometric Hodge stars/weights encode metric information. The present Q6 matrices use the standard unweighted Euclidean cell basis.
3. **Linear response:** R. Kubo, *Statistical-Mechanical Theory of Irreversible Processes. I*, Journal of the Physical Society of Japan 12 (1957), DOI https://doi.org/10.1143/JPSJ.12.570. Foundational response/correlation framework.
4. **Viscosity Green–Kubo:** Ryckaert, Bellemans, Ciccotti & Paolini, *Evaluation of transport coefficients of simple fluids by molecular dynamics: Comparison of Green–Kubo and nonequilibrium approaches for shear viscosity*, Physical Review A 39(1) (1989), 259–267, DOI https://doi.org/10.1103/PhysRevA.39.259. Provides an independent NEMD comparison under a sufficiently small velocity gradient/linear-response regime.
5. **Cumulative viscosity plateaus:** *Sampling the Bulk Viscosity of Water with Molecular Dynamics Simulation in the Canonical Ensemble*, Journal of Physical Chemistry B (2023), DOI https://doi.org/10.1021/acs.jpcb.2c06035. Explicitly describes stress-tensor autocorrelation, cumulative integrals and finite-time plateau selection; useful for checking the physical observable and plateau interpretation.
6. **Moving-block bootstrap:** H. R. Künsch, *The Jackknife and the Bootstrap for General Stationary Observations*, Annals of Statistics 17 (1989), 1217–1241, DOI https://doi.org/10.1214/aos/1176347265. Consistency requires assumptions and a block-length regime; fixed finite block sizes alone are not a theorem.
7. **Stationary bootstrap alternative:** Politis & Romano, *The Stationary Bootstrap*, JASA 89 (1994), 1303–1313, DOI https://doi.org/10.1080/01621459.1994.10476870. Useful alternative when random block lengths and conditional stationarity are desired.
8. **EDMD:** Williams, Kevrekidis & Rowley, *A Data–Driven Approximation of the Koopman Operator: Extending Dynamic Mode Decomposition*, Journal of Nonlinear Science 25 (2015), 1307–1346, DOI https://doi.org/10.1007/s00332-015-9258-5. Establishes the Galerkin/sampling interpretation and highlights limitations from incomplete observables.
9. **EDMD convergence:** Korda & Mezić, *On Convergence of Extended Dynamic Mode Decomposition to the Koopman Operator*, Journal of Nonlinear Science 28(2) (2018), 687–710, DOI https://doi.org/10.1007/s00332-017-9423-0. Convergence statements depend on sampling and approximation hypotheses; they are not automatic for a fixed arbitrary dictionary.
10. **Anomaly metric selection:** Sørbø & Ruocco, *Navigating the metric maze: a taxonomy of evaluation metrics for time series anomaly detection*, Data Mining and Knowledge Discovery 38 (2024), 1027–1068 (published online 18 November 2023), DOI https://doi.org/10.1007/s10618-023-00988-8. Supports the need to distinguish event/window metrics and to choose metrics according to task semantics.

**Bibliographic verification status:** DOI and publisher/index records were located for the sources above. This is not yet a full text-by-text citation-context audit. The external literature reviewer must check theorem statements, assumptions and page/equation numbers against the full papers before publication.

---

# VII. Reproducibility and source mapping

Primary implementation:
- scripts/q6_dynamical_monitor.py
- scripts/q6_monitoring_validation.py
- audits/q6_face_cochain_green_kubo.py
- models/qc_chain_hodge.py

Regression suites:
- tests/test_q6_dynamical_monitor.py
- tests/test_q6_monitoring_validation.py
- tests/test_q6_hgk_monitoring_suite.py

CI:
- .github/workflows/q6-dynamical-monitor.yml

PR #633 is merged (merge commit eb4f4136bf403bee6acb6ac525bd32c0307b3d3b). Its head commit f9435b6627bebc30e4b33f88fb548ba71b4f329c has a successful q6-dynamical-monitor check (Actions run 46446186144). GitHub Actions run 46446186144 was inspected directly: NumPy 2.5.5 / Python 3.12.16; 51 passed in 2.59 s.
