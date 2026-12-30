import numpy as np

from scripts.audits.binocular_3d_depth_homography_audit import (
    audit, conic_at_depth, pascal_residual, plane_homography,
    project, apply_H, fundamental_parallel, sampson,
)


def test_reference_plane_homography_is_exact_on_its_plane():
    baseline, z = 0.12, 4.0
    left_eye = np.array([-baseline/2, 0., 0.])
    right_eye = np.array([baseline/2, 0., 0.])
    H = plane_homography(baseline, z)
    scene = conic_at_depth(.7, .45, z, np.linspace(0, 2*np.pi, 6, endpoint=False))
    for X in scene:
        assert np.allclose(apply_H(H, project(X,left_eye)),
                           project(X,right_eye), atol=1e-13)


def test_same_depth_conic_satisfies_pascal_in_both_images():
    b, z = .12, 4.
    CL, CR = np.array([-b/2,0.,0.]), np.array([b/2,0.,0.])
    scene = conic_at_depth(.7,.45,z,np.array([0.,.7,1.8,2.7,4.1,5.5]))
    L = np.array([project(X,CL) for X in scene])
    R = np.array([project(X,CR) for X in scene])
    assert pascal_residual(L) < 1e-12
    assert pascal_residual(R) < 1e-12


def test_epipolar_constraint_survives_mixed_depth():
    b=.12
    CL, CR = np.array([-b/2,0.,0.]), np.array([b/2,0.,0.])
    F=fundamental_parallel(b)
    phases=np.array([0.,.7,1.8,2.7,4.1,5.5])
    depths=np.array([3.2,3.6,4.,4.5,5.2,6.])
    scene=np.array([[.7*np.cos(t),.45*np.sin(t),z] for t,z in zip(phases,depths)])
    for X in scene:
        assert sampson(project(X,CL),project(X,CR),F) < 1e-25


def test_one_plane_homography_fails_for_mixed_depth():
    result=audit()["mixed_depth_scene"]
    assert result["reference_plane_homography_max_error"] > 1e-4
    assert result["triangulated_depth_max_abs_error"] < 1e-12


def test_reference_homography_error_grows_off_reference_plane():
    result=audit()["constant_depth_conic_layers"]
    assert result["4.0"]["reference_plane_homography_max_error"] < 1e-13
    assert result["6.0"]["reference_plane_homography_max_error"] > 1e-4
