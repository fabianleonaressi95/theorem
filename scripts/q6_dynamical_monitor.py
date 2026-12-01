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
    if x.ndim!=2 or x.shape[1]!=6: raise ValueError("history must have shape (n,6)")
    if x.shape[0] < 3: raise ValueError("history must contain at least three samples")
    if not np.all(np.isfinite(x)): raise ValueError("history must be finite")
    if not np.isfinite(dt) or dt<=0 or not np.isfinite(max_lag) or not float(max_lag).is_integer() or max_lag<1: raise ValueError("dt and max_lag must be positive and finite; max_lag must be an integer")
    max_lag=int(max_lag)
    if not np.isfinite(dt) or dt<=0: raise ValueError("dt must be finite and positive")
    if isinstance(max_lag, (bool, np.bool_)) or not isinstance(max_lag, (int, np.integer)):
        raise ValueError("max_lag must be an integer")
    if max_lag < 1 or max_lag >= x.shape[0]-1:
        raise ValueError("max_lag must satisfy 1 <= max_lag < n-1")
    x=x-x.mean(axis=0,keepdims=True); cov=[]
    for lag in range(max_lag+1):
        a=x[lag:]; b=x[:len(x)-lag] if lag else x
        cov.append(a.T@b/len(a))
    return dt*(0.5*cov[0]+sum(cov[1:-1],np.zeros((6,6)))+0.5*cov[-1])


def robust_location_scale(x,floor=1e-9):
    x=np.asarray(x,dtype=float)
    if x.ndim!=2 or not np.all(np.isfinite(x)): raise ValueError("x must be a finite 2-D array")
    if not np.isfinite(floor) or floor<0: raise ValueError("floor must be finite and nonnegative")
    med=np.median(x,axis=0)
    mad=1.4826*np.median(np.abs(x-med),axis=0)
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
    train_end: int = -1
    val_start: int = -1
    n_transitions: int = -1


def edmd_required_embargo(feature_lag):
    """Minimum embargo (in transition units) for a feature pipeline whose
    observable at window t depends on raw data going back ``feature_lag``
    windows.  The purge must exceed the feature memory on BOTH sides of
    the split, so the required embargo equals the feature lag itself.
    """
    if not float(feature_lag).is_integer() or feature_lag < 0:
        raise ValueError("feature_lag must be a nonnegative integer")
    return int(feature_lag)


def edmd_transition_split(n_transitions, cut, embargo=0):
    """Return disjoint train, purge, validation transition indices.

    Transition t maps z[t] -> z[t+1]. The purge removes embargo transitions
    on each side of the chronological boundary. Its required size depends
    on the temporal support of the feature/label pipeline; this helper does
    not infer that support.
    """
    if not isinstance(n_transitions, (int, np.integer)) or n_transitions < 10:
        raise ValueError("n_transitions must be an integer >= 10")
    if not isinstance(cut, (int, np.integer)) or not 1 <= cut < n_transitions:
        raise ValueError("cut must be an integer inside transition range")
    if isinstance(embargo, (bool, np.bool_)) or not isinstance(embargo, (int, np.integer)) or embargo < 0:
        raise ValueError("embargo must be a nonnegative integer")
    train_end = int(cut) - int(embargo)
    validation_start = int(cut) + int(embargo)
    if train_end < 5 or n_transitions - validation_start < 5:
        raise ValueError("need at least five transitions on each side of the split")
    train = np.arange(0, train_end, dtype=int)
    purge = np.arange(train_end, validation_start, dtype=int)
    validation = np.arange(validation_start, n_transitions, dtype=int)
    return train, purge, validation


def fit_edmd(z,inputs=None,ridge=1e-6,tau_quantile=0.99,embargo=0):
    z=np.asarray(z,dtype=float)
    if z.ndim!=2 or z.shape[1] not in (500,504) or z.shape[0]<30: raise ValueError("z must have shape (n>=30,500 or 504)")
    if not np.all(np.isfinite(z)): raise ValueError("z must be finite")
    if isinstance(embargo, (bool, np.bool_)) or not isinstance(embargo, (int, np.integer)) or embargo < 0:
        raise ValueError("embargo must be a nonnegative integer")
    embargo=int(embargo)
    if not np.isfinite(ridge) or ridge<=0: raise ValueError("ridge must be finite and positive (normal equations need lambda>0)")
    if not np.isfinite(ridge) or ridge<=0: raise ValueError("ridge must be finite and strictly positive")
    # Establish the chronological train/held-out boundary before fitting ANY
    # scale. Robust statistics must not see the held-out transitions.
    # Transitions are indexed t = 0..n-1 mapping psi[t] -> psi[t+1].
    # Training uses t in [0, cut-embargo); validation uses
    # t in [cut+embargo, n). `embargo` drops transitions on BOTH sides of
    # the boundary, implementing a purge gap for feature pipelines with
    # memory longer than one step.
    n=len(z)-1; cut=max(20,int(.7*n))
    tr_idx, purge_idx, va_idx = edmd_transition_split(n, cut, embargo)
    tr_end = int(tr_idx[-1]) + 1
    va_start = int(va_idx[0])
    mu,sd=robust_location_scale(z[:tr_end+1]); x=(z-mu)/sd
    psi=np.vstack([koopman_dictionary(row) for row in x])
    if inputs is None:
        u=np.empty((len(psi)-1,0)); am=np.empty(0); ass=np.empty(0)
    else:
        a=np.asarray(inputs,dtype=float)
        if a.ndim==1: a=a.reshape(-1,1)
        if a.shape[0]!=len(z)-1: raise ValueError("inputs must align with z[t] -> z[t+1]")
        if not np.all(np.isfinite(a)): raise ValueError("inputs must be finite")
        am,ass=robust_location_scale(a[:tr_end]); u=(a-am)/ass
    xtr=np.hstack([psi[tr_idx],u[tr_idx]]); ytr=psi[tr_idx+1]
    coef=np.linalg.solve(xtr.T@xtr+ridge*np.eye(xtr.shape[1]),xtr.T@ytr)
    k=coef[:psi.shape[1],:].T
    b=coef[psi.shape[1]:,:].T if u.shape[1] else np.zeros((psi.shape[1],0))
    # Koopman eigenfunctions are left eigenvectors of the fitted state-to-observable map.
    vals,vecs=np.linalg.eig(k.T); xv,yv=psi[va_idx],psi[va_idx+1]
    residuals=[]
    uval=u[va_idx]
    for lam,w in zip(vals,vecs.T):
        forced=(uval@(b.T@w)) if u.shape[1] else 0.0
        residuals.append(np.linalg.norm(yv@w-lam*(xv@w)-forced)/(np.linalg.norm(xv@w)+1e-12))
    residuals=np.asarray(residuals,float)
    return EDMDModel(k,b,mu,sd,vals,vecs,residuals,calibrate_tau_res(residuals,tau_quantile),am,ass,
                     tr_end,va_start,n)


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
    if max_lag<1 or not float(max_lag).is_integer() or x.size<int(max_lag)+2: raise ValueError("max_lag must be a positive integer fitting the series")
    max_lag=int(max_lag)
    if not all(np.isfinite(v) and v>0 for v in (dt,volume,temperature,kB)): raise ValueError("dt, volume, temperature, kB must be finite and positive")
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
