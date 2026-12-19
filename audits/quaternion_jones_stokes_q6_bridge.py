"""Cross-audit quaternion SU(2), Stokes SO(3), and the existing Q6 obstruction."""
from __future__ import annotations
import json
import numpy as np
from models.quaternion_photon_ion import quaternion_normalize, quaternion_rotate, quaternion_to_su2
from scripts.audit_jones_stokes_q6_intertwiner import check_modified_involution, check_no_intertwiner, check_actions, check_explicit_d6_antiunitary

PAULI = (np.array([[0,1],[1,0]],complex), np.array([[0,-1j],[1j,0]],complex), np.array([[1,0],[0,-1]],complex))
I2 = np.eye(2,dtype=complex)

def stokes_density(vector):
    vector=np.asarray(vector,dtype=float)
    if vector.shape!=(3,) or not np.all(np.isfinite(vector)): raise ValueError("Stokes vector must be a finite 3-vector")
    if np.linalg.norm(vector)>1+1e-12: raise ValueError("physical normalized Stokes vector must have norm <= 1")
    return (I2+sum(x*s for x,s in zip(vector,PAULI)))/2

def density_to_stokes(rho):
    rho=np.asarray(rho,dtype=complex)
    if rho.shape!=(2,2): raise ValueError("rho must be 2x2")
    return np.array([float(np.trace(rho@s).real) for s in PAULI])

def check_su2_to_so3(samples=128,seed=20261218):
    rng=np.random.default_rng(seed); mr=mn=mh=0.0
    for _ in range(samples):
        q=quaternion_normalize(rng.normal(size=4))
        v=rng.normal(size=3); v/=max(1.0,np.linalg.norm(v))
        rho=stokes_density(v); u=quaternion_to_su2(q)
        out=u@rho@u.conj().T; observed=density_to_stokes(out)
        mr=max(mr,float(np.linalg.norm(observed-quaternion_rotate(q,v))))
        mn=max(mn,abs(float(np.linalg.norm(observed)-np.linalg.norm(v))))
        mh=max(mh,float(np.linalg.norm(out-out.conj().T)))
    return {"samples":samples,"max_stokes_rotation_residual":mr,"max_stokes_norm_residual":mn,"max_density_hermiticity_residual":mh,"su2_adjoint_matches_quaternion_rotation":mr<1e-10}

def check_double_cover(seed=20261218):
    rng=np.random.default_rng(seed); q=quaternion_normalize(rng.normal(size=4))
    rho=stokes_density([0.2,-0.3,0.4]); up=quaternion_to_su2(q); um=quaternion_to_su2(-q)
    op=up@rho@up.conj().T; om=um@rho@um.conj().T
    return {"operator_sign_residual":float(np.linalg.norm(up+um)),"density_action_residual":float(np.linalg.norm(op-om)),"double_cover_verified":bool(np.allclose(op,om,atol=1e-12))}

def run_audit():
    so3=check_su2_to_so3(); dc=check_double_cover(); direct=check_no_intertwiner()
    actions=check_actions(); modified=check_modified_involution(); d6=check_explicit_d6_antiunitary()
    passed=so3["su2_adjoint_matches_quaternion_rotation"] and dc["double_cover_verified"] and direct["only_trivial_intertwiner"] and modified["W_intertwiner"]
    return {
      "audit":"quaternion-jones-stokes-q6-bridge-v0.1","status":"PASS" if passed else "FAIL",
      "epistemic_status":{
        "su2_to_so3_stokes_adjoint":"NUMERICALLY_VERIFIED_STANDARD_REPRESENTATION",
        "quaternion_double_cover":"NUMERICALLY_VERIFIED",
        "direct_jones_to_q6_tau_intertwiner":"PROVED_IMPOSSIBLE_IN_EXISTING_AUDIT",
        "restricted_sigma0_intertwiner":"PROVED_IN_EXISTING_AUDIT",
        "full_d6_antiunitary_square_minus_one":"EXACT_CERTIFICATE_IN_EXISTING_AUDIT",
        "physical_q6_encoding_of_photon_states":"OPEN_NOT_DEFINED"},
      "su2_so3":so3,"double_cover":dc,
      "existing_q6_audit":{
        "direct_intertwiner_nullity":direct["nullity"],
        "direct_intertwiner_only_zero":direct["only_trivial_intertwiner"],
        "theta_square_minus_identity_residual":actions["theta_sq_minus_I"],
        "tau_square_identity_residual":actions["tau_sq_I"],
        "restricted_W_intertwiner_residual":modified["W_intertwiner_residual"],
        "restricted_sigma0_su2_rho_residual":modified["sigma0_su2_rho_residual"],
        "d6_commutant_dimension":d6["commutant_dim"],
        "d6_commutant_commutator_residual":d6["commutant_commutator_residual"]},
      "interpretation":[
        "Unit quaternions represent SU(2) polarization transformations.",
        "The adjoint action on normalized Stokes vectors is the SO(3) rotation.",
        "The map SU(2)->SO(3) is a double cover: q and -q give the same Stokes action.",
        "The existing direct antiunitary-to-unitary Q6 sheet-exchange intertwiner is obstructed.",
        "The existing restricted Sigma0 construction is not a full D6-covariant identification.",
        "No physical encoding of the 64 Q6 vertices is supplied by this audit."],
      "not_established":["experimental aircraft/ground polarization fit","atmospheric turbulence or adaptive-optics identification","q-plate spin-orbit dynamics","photon-ytterbium-ion interaction","predictive advantage of Q6 over continuous Stokes/SU(2) models"]}

if __name__=="__main__":
    result=run_audit(); print(json.dumps(result,indent=2,sort_keys=True))
    if result["status"]!="PASS": raise SystemExit("bridge audit failed")
