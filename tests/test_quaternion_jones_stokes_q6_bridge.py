import numpy as np
from audits.quaternion_jones_stokes_q6_bridge import check_double_cover,check_su2_to_so3,density_to_stokes,run_audit,stokes_density

def test_stokes_density_round_trip():
    v=np.array([0.2,-0.3,0.4])
    assert np.allclose(density_to_stokes(stokes_density(v)),v,atol=1e-12)

def test_su2_adjoint_is_quaternion_rotation():
    r=check_su2_to_so3(samples=64)
    assert r["su2_adjoint_matches_quaternion_rotation"]
    assert r["max_stokes_rotation_residual"]<1e-10

def test_double_cover_same_physical_action():
    r=check_double_cover()
    assert r["double_cover_verified"]
    assert r["operator_sign_residual"]<1e-12
    assert r["density_action_residual"]<1e-12

def test_q6_obstruction_remains_explicit():
    r=run_audit()
    assert r["status"]=="PASS"
    assert r["epistemic_status"]["direct_jones_to_q6_tau_intertwiner"]=="PROVED_IMPOSSIBLE_IN_EXISTING_AUDIT"
    assert r["epistemic_status"]["physical_q6_encoding_of_photon_states"]=="OPEN_NOT_DEFINED"
