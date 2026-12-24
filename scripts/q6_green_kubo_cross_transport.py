"""Finite-window Green-Kubo estimator for PSU/Anti-Twin cross transport.

Input NPZ: time (nt,), currents (nt,ncurrent). No synthetic trajectory is generated.
"""
import argparse, json
import numpy as np

def green_kubo(time, currents, beta_over_volume=1.0, max_lag=None):
    t=np.asarray(time,dtype=float); j=np.asarray(currents,dtype=float)
    if t.ndim!=1 or j.ndim!=2 or len(t)!=j.shape[0] or len(t)<3:
        raise ValueError("time (nt,), currents (nt,nc), nt>=3 required")
    dt=np.diff(t)
    if np.any(dt<=0) or not np.allclose(dt,dt[0],rtol=1e-8,atol=1e-12):
        raise ValueError("time grid must be strictly increasing and uniform")
    if not np.all(np.isfinite(j)) or not np.isfinite(beta_over_volume) or beta_over_volume<=0:
        raise ValueError("finite currents and positive beta_over_volume required")
    j=j-j.mean(axis=0,keepdims=True)
    nt=len(t); nlag=nt//2 if max_lag is None else int(max_lag)+1
    if nlag<2 or nlag>nt: raise ValueError("invalid max_lag")
    corr=np.empty((nlag,j.shape[1],j.shape[1]))
    for k in range(nlag):
        corr[k]=j[k:].T@j[:nt-k]/(nt-k)
    tau=t[:nlag]-t[0]
    L=beta_over_volume*np.trapezoid(corr,x=tau,axis=0)
    return {"lag_time":tau,"correlation":corr,"onsager_matrix":L,
            "symmetric_part":.5*(L+L.T),"antisymmetric_part":.5*(L-L.T),
            "window_end":float(tau[-1]),
            "warning":"Finite-window estimate; validate stationarity, convergence, sampling errors and normalization."}

def onsager_casimir_residual(L_a,L_minus_a,parities):
    x=np.asarray(L_a,dtype=float); y=np.asarray(L_minus_a,dtype=float); e=np.asarray(parities,dtype=float)
    if x.shape!=y.shape or x.ndim!=2 or x.shape[0]!=x.shape[1] or e.shape!=(x.shape[0],):
        raise ValueError("incompatible matrices/parities")
    return float(np.linalg.norm(x-e[:,None]*e[None,:]*y.T,ord="fro"))

def main():
    p=argparse.ArgumentParser()
    p.add_argument("input",help="NPZ containing time and currents")
    p.add_argument("--beta-over-volume",type=float,default=1.)
    p.add_argument("--max-lag",type=int,default=None)
    a=p.parse_args(); z=np.load(a.input)
    r=green_kubo(z["time"],z["currents"],a.beta_over_volume,a.max_lag)
    print(json.dumps({"status":"NUMERIC_FROM_USER_SUPPLIED_TRAJECTORY",
      "window_end":r["window_end"],"onsager_matrix":r["onsager_matrix"].tolist(),
      "symmetric_part":r["symmetric_part"].tolist(),
      "antisymmetric_part":r["antisymmetric_part"].tolist(),"warning":r["warning"]},indent=2))
if __name__=="__main__": main()
