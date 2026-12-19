import numpy as np
from scripts.audit_signed_l_kerr_throat_tetrad import (
    audit, coframe, metric, frame_dragging, scalar_rotation_shift
)

def test_throat_coframe_is_lorentzian_and_regular():
    e=coframe(0.0,np.pi/2,1.0,0.6,2.0)
    g=metric(0.0,np.pi/2,1.0,0.6,2.0)
    assert np.all(np.isfinite(e))
    vals=np.linalg.eigvalsh(g)
    assert np.sum(vals<0)==1 and np.sum(vals>0)==3

def test_frame_dragging_is_odd_in_spin_and_even_in_l():
    ls=np.array([-2.,-1.,0.,1.,2.])
    p=frame_dragging(ls,np.pi/2,1.,.6,2.)
    n=frame_dragging(ls,np.pi/2,1.,-.6,2.)
    assert np.max(np.abs(p+n))<1e-12
    assert np.max(np.abs(p-p[::-1]))<1e-12

def test_rotation_odd_scalar_coupling_nonzero_at_throat():
    v=scalar_rotation_shift(.3,2,0.,np.pi/2,1.,.6,2.)
    vm=scalar_rotation_shift(.3,2,0.,np.pi/2,1.,-.6,2.)
    odd=.5*(v-vm)
    assert abs(odd)>1e-8
    assert np.isclose(odd,-2*.3*2*frame_dragging(0.,np.pi/2,1.,.6,2.)/
                      (coframe(0.,np.pi/2,1.,.6,2.)[0,0]**2))
