import numpy as np
from scripts.audits.binocular_vieth_muller_panum_tube import (
    audit, binocular_disparity_residual, horopter_point, vieth_muller_circle,
    local_normal_tube_halfwidth, local_vertical_tube_halfwidth,
)

def test_vieth_muller_circle_passes_through_eyes_and_fixation():
    b,f=.12,4.
    c,r=vieth_muller_circle(b,f)
    assert np.allclose(horopter_point(0,b,f),[0,0,f],atol=1e-12)
    assert np.isclose((b/2)**2+c*c,r*r,atol=1e-12)

def test_visible_horizontal_horopter_is_zero_disparity_locus():
    out=audit()
    assert out["max_horopter_disparity_residual_rad"] < 1e-12
    assert out["max_circle_equation_residual"] < 1e-12

def test_off_horopter_point_has_nonzero_disparity():
    X=horopter_point(.7,.12,4.)+np.array([.1,0.,.1])
    assert np.linalg.norm(binocular_disparity_residual(X,.12,4.))>1e-8

def test_local_panum_tube_halfwidth_is_positive_and_finite():
    S=np.diag([np.deg2rad(.25)**2]*2)
    for phi in (0.,.6,1.2):
        width,J=local_normal_tube_halfwidth(phi,.12,4.,S)
        assert np.isfinite(width) and width>0
        assert np.all(np.isfinite(J))
        vertical_width,Jv=local_vertical_tube_halfwidth(phi,.12,4.,S)
        if phi==0.0:
            assert vertical_width is None  # vertical disparity has zero first derivative at fixation
        else:
            assert np.isfinite(vertical_width) and vertical_width>0
        assert np.all(np.isfinite(Jv))
