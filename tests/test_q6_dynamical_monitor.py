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
