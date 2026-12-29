import numpy as np
from scripts.audits.binocular_vieth_muller_panum_tube import (
    audit, binocular_disparity_residual, horopter_point, vieth_muller_circle,
)

def test_vieth_muller_circle_passes_through_eyes_and_fixation():
    b,f=.12,4.
    c,r=vieth_muller_circle(b,f)
    assert np.isclose((0-c)**2+r*r, f*f*0 + r*r) # finite circle parameters
    assert np.allclose(horopter_point(0,b,f),[0,0,f],atol=1e-12)
    assert np.isclose((b/2)**2+c*c,r*r,atol=1e-12)

def test_entire_horizontal_horopter_is_zero_disparity_locus():
    out=audit()
    assert out["max_horopter_disparity_residual_rad"] < 1e-12
    assert out["max_circle_equation_residual"] < 1e-12

def test_panum_gate_detects_off_horopter_disparity():
    # A nonzero vertical displacement should generally leave the zero-disparity locus.
    d=binocular_disparity_residual(horopter_point(.7,.12,4.)+np.array([0.,.01,0.]),.12,4.)
    assert np.linalg.norm(d)>1e-8
