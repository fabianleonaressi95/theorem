import numpy as np
import pytest
from audits.aquarius_q6_em_bridge import D0,D1,V
from audits.aquarius_q6_winding_network import q6_winding_current_operator,q6_winding_spanning_face_chains,solve_q6_winding_network

def square_path():
    by_vertex={tuple(v):i for i,v in enumerate(V)}
    return [by_vertex[(0,0,0,0,0,0)],by_vertex[(1,0,0,0,0,0)],by_vertex[(1,1,0,0,0,0)],by_vertex[(0,1,0,0,0,0)]]
P=np.array([[1,0,1,0,1,2],[0,1,1,2,1,0],[1,1,0,1,2,1]],dtype=float)

def test_explicit_square_winding_is_closed_and_oriented():
    W=q6_winding_current_operator([square_path()])
    assert W.shape==(1,192) and np.count_nonzero(W)==4
    np.testing.assert_array_equal(D0.T@W.T,np.zeros((64,1)))

def test_spanning_face_chain_has_boundary():
    W=q6_winding_current_operator([square_path()])
    S=q6_winding_spanning_face_chains(W)
    np.testing.assert_allclose(D1.T@S[0],W[0],atol=1e-10,rtol=0)

def test_invalid_nonedge_path_is_rejected():
    with pytest.raises(ValueError,match="non-edge"): q6_winding_current_operator([[0,1,2,3]])

def test_duplicate_coils_are_rejected():
    p=square_path()
    with pytest.raises(ValueError,match="independent"): q6_winding_current_operator([p,p])

def test_end_to_end_winding_network_closes_kcl_kvl_and_power():
    result=solve_q6_winding_network([square_path()],P,np.array([.01+0j,0-.01j,0j]),50.,
        wire_radius=.002,resistivity=1.7e-8,scale=.1,quadrature_order=6)
    assert result["winding_current_operator"].shape==(1,192)
    assert result["winding_spanning_face_chains"].shape==(1,240)
    assert result["coil_currents"].shape==(1,)
    assert result["kcl_max_residual"]<1e-10
    assert result["kvl_max_residual"]<1e-8
    assert result["power_balance_abs_error"]<1e-10
    assert result["face_flux_3cell_compatibility_rel_residual"]<1e-10

def test_series_turn_count_scales_current_operator_and_flux():
    p=square_path(); field=np.array([.01+0j,0-.01j,0j])
    one=solve_q6_winding_network([p],P,field,50.,wire_radius=.002,resistivity=1.7e-8,scale=.1,turns=1,quadrature_order=6)
    two=solve_q6_winding_network([p],P,field,50.,wire_radius=.002,resistivity=1.7e-8,scale=.1,turns=2,quadrature_order=6)
    np.testing.assert_allclose(two["winding_current_operator"],2*one["winding_current_operator"])
    np.testing.assert_allclose(two["coil_flux_linkages"],2*one["coil_flux_linkages"])
