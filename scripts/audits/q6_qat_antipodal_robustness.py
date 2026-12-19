#!/usr/bin/env python3
"""Robustness controls for the Q6 antipodal magnetic phase-response toy model."""
from __future__ import annotations
import json
import numpy as np
from scipy.linalg import expm
N_BITS=6
N_VERTICES=64
ANTIPODE=63
TIMES=(0.1,0.25,0.5,1.0)
EPSILONS=(1e-3,1e-4,1e-5,1e-6)
PROFILES=((1,2),(1,3),(2,3))
def weight(v): return int(v).bit_count()
def cap_observable():
    return np.array([1. if weight(v)>=5 else -1. if weight(v)<=1 else 0. for v in range(64)])
A=cap_observable()
def initial_state(kind='cap_uniform'):
    x=np.zeros(64,dtype=complex)
    if kind=='cap_uniform': x[A!=0]=1.
    elif kind=='cap_weighted':
        for v in range(64):
            if A[v]: x[v]=1. if weight(v) in (0,6) else 0.45
    elif kind=='uniform_all': x[:]=1.
    elif kind=='random_symmetric':
        rng=np.random.default_rng(20261219)
        for v in range(64):
            if v <= (v^63):
                z=float(rng.normal()); x[v]=z; x[v^63]=z
    else: raise ValueError(kind)
    norm=np.linalg.norm(x)
    if norm==0: raise ValueError('zero state')
    x/=norm
    assert np.allclose(x[[v^63 for v in range(64)]],x)
    return x
def phase(v,bit,epsilon,profile=(1,2)):
    if bit!=0:return 0.
    i,j=profile; parity=((v>>i)&1)^((v>>j)&1)
    return epsilon*(-1. if parity else 1.)
def hamiltonian(epsilon,profile=(1,2),coupling=1.):
    h=np.zeros((64,64),complex)
    for v in range(64):
        for bit in range(6):
            if v>>bit&1: continue
            w=v|(1<<bit); a=phase(v,bit,epsilon,profile)
            h[v,w]=-coupling*np.exp(1j*a); h[w,v]=np.conjugate(h[v,w])
    return h
def polarization(epsilon,t,kind='cap_uniform',profile=(1,2)):
    psi=expm(-1j*hamiltonian(epsilon,profile)*t)@initial_state(kind)
    return float(np.real(np.vdot(psi,A*psi)))
def susceptibility(eps,t,kind='cap_uniform',profile=(1,2)):
    return (polarization(eps,t,kind,profile)-polarization(-eps,t,kind,profile))/(2*eps)
def audit():
    convergence=[]
    for t in TIMES:
        vals=[susceptibility(e,t) for e in EPSILONS]; ref=vals[-1]
        convergence.append({'time':t,'values':[{'epsilon':e,'chi':v} for e,v in zip(EPSILONS,vals)],
                            'finest':ref,'relative_change_1e-5_to_1e-6':abs(vals[-2]-ref)/max(abs(ref),1e-15)})
    states=[{'state':k,'chi_t_0_5':susceptibility(1e-5,.5,k)} for k in ('cap_uniform','cap_weighted','uniform_all','random_symmetric')]
    profiles=[{'transverse_bits':list(p),'chi_t_0_5':susceptibility(1e-5,.5,'cap_uniform',p)} for p in PROFILES]
    s=np.zeros((64,64))
    for v in range(64):s[v^63,v]=1.
    covariance=[{'transverse_bits':list(p),'max_error':float(np.max(np.abs(s@hamiltonian(.123,p)@s.T-hamiltonian(-.123,p))))} for p in PROFILES]
    return {'model':'unitary magnetic adjacency on Q6; exploratory toy model','vertices':64,'edges':192,
            'caps':{'W_plus':7,'W_minus':7,'intermediate':50},'finite_difference_convergence':convergence,
            'initial_state_controls':states,'phase_profile_controls':profiles,'antipodal_covariance_controls':covariance,
            'interpretation':{'epsilon_convergence':'NUMERICALLY_TESTED','initial_state_robustness':'NUMERICALLY_TESTED_NOT_ASSUMED',
            'phase_profile_robustness':'NUMERICALLY_TESTED_NOT_ASSUMED','antipodal_covariance':'EXACT_FOR_LISTED_PROFILES',
            'QAT_microphysics':'NOT_IMPLEMENTED','PSU_mapping':'OPEN'}}
if __name__=='__main__': print(json.dumps(audit(),indent=2,sort_keys=True))
