import numpy as np
from scripts.audits.citti_sarti_se2_two_point_kernel import (
    compose,inverse,relative_pose,solve_relative_kernel,interpolate_kernel,two_point_kernel)


def test_se2_inverse_and_left_invariance():
    g=np.array([.3,-.2,.7]); h=np.array([-.1,.4,1.2]); a=np.array([.5,.2,2.1])
    assert np.allclose(compose(g,inverse(g))[:2],[0,0],atol=1e-12)
    assert abs(np.angle(np.exp(1j*compose(g,inverse(g))[2])))<1e-12
    assert np.allclose(relative_pose(compose(a,g),compose(a,h)),relative_pose(g,h),atol=1e-12)


def test_mass_positivity_and_open_boundary_diagnostics():
    sol=solve_relative_kernel(nx=25,ny=25,ntheta=20,final_time=.025)
    assert sol["minimum_density"]>=-1e-12
    assert .90<sol["mass"]<=1.000001
    assert sol["boundary_cell_mass_fraction"]<.08


def test_symmetric_two_point_kernel_is_reciprocal():
    sol=solve_relative_kernel(nx=25,ny=25,ntheta=20,final_time=.025)
    g=[0,0,0]; h=[.1,-.05,.2]
    a=two_point_kernel(sol,g,h)["k_v1_symmetric"]
    b=two_point_kernel(sol,h,g)["k_v1_symmetric"]
    assert abs(a-b)<1e-12


def test_interpolation_vanishes_outside_box():
    sol=solve_relative_kernel(nx=17,ny=17,ntheta=16,final_time=.01)
    assert interpolate_kernel(sol,[100,0,0])==0.0
