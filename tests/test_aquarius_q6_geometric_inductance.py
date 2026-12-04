import numpy as np
import pytest
from audits.aquarius_q6_geometric_inductance import (
    q6_geometric_inductance_matrix,q6_projected_edge_segments,q6_wire_resistance_from_geometry)
P=np.array([[1,0,1,0,1,2],[0,1,1,2,1,0],[1,1,0,1,2,1]],dtype=float)

def test_projected_q6_edges_have_192_nonzero_oriented_segments():
    segments=q6_projected_edge_segments(P,scale=.2)
    assert segments.shape==(192,2,3)
    assert np.all(np.linalg.norm(segments[:,1]-segments[:,0],axis=1)>0)

def test_geometric_inductance_is_reciprocal_and_psd():
    segments=np.array([[[0.,0.,0.],[1.,0.,0.]],[[0.,.2,0.],[1.,.2,0.]],[[0.,0.,.3],[0.,1.,.3]]])
    L=q6_geometric_inductance_matrix(segments,wire_radius=.02,quadrature_order=10)
    np.testing.assert_allclose(L,L.T,atol=0.,rtol=0.)
    assert np.linalg.eigvalsh(L).min()>=-1e-14
    assert np.all(np.diag(L)>0)

def test_reversing_edge_reverses_mutual_sign_only():
    segments=np.array([[[0.,0.,0.],[1.,0.,0.]],[[0.,.2,0.],[1.,.2,0.]]])
    L=q6_geometric_inductance_matrix(segments,wire_radius=.03)
    rev=segments.copy(); rev[1]=rev[1,::-1]
    Lr=q6_geometric_inductance_matrix(rev,wire_radius=.03)
    np.testing.assert_allclose(np.diag(Lr),np.diag(L),rtol=1e-12)
    np.testing.assert_allclose(Lr[0,1],-L[0,1],rtol=1e-12,atol=1e-18)

def test_wire_resistance_formula():
    segments=np.array([[[0.,0.,0.],[2.,0.,0.]]])
    r=q6_wire_resistance_from_geometry(segments,resistivity=1.7e-8,wire_radius=1e-3)
    np.testing.assert_allclose(r,[1.7e-8*2/(np.pi*1e-6)])

def test_collapsed_projected_edges_are_rejected():
    with pytest.raises(ValueError,match="collapses Q6 edges"): q6_projected_edge_segments(np.zeros((3,6)))

def test_full_q6_geometric_matrix_is_192_by_192_and_finite():
    segments=q6_projected_edge_segments(P,scale=.1)
    L=q6_geometric_inductance_matrix(segments,wire_radius=.002,quadrature_order=6)
    assert L.shape==(192,192) and np.all(np.isfinite(L))
    np.testing.assert_allclose(L,L.T,atol=0.,rtol=0.)
    assert np.linalg.eigvalsh(L).min()>=-1e-12


def test_geometry_derived_r_and_l_drive_rotating_field_solver():
    from audits.aquarius_q6_geometric_inductance import (
        solve_rotating_field_q6_ac_from_geometry,
    )
    result = solve_rotating_field_q6_ac_from_geometry(
        P, 0.01, 50.0, wire_radius=0.002, resistivity=1.7e-8,
        scale=0.1, quadrature_order=6, face_indices=[0, 1, 2],
    )
    assert result["edge_resistance_ohm"].shape == (192,)
    assert result["edge_inductance_h"].shape == (192, 192)
    assert result["loop_currents"].shape == (3,)
    assert result["kcl_max_residual"] < 1e-10
    assert result["kvl_max_residual"] < 1e-8
    assert result["inductance_min_eigenvalue_h"] >= -1e-12
