import numpy as np
import pytest

from src.q6_lorentzian_q6_surface_geometry import (
    ETA, derive_null_normal_frames, identity_tetrad_edge_transport,
    edge_coframes_from_events, evaluate_flat_lorentzian_surface,
)


def tetra_data():
    # Four vertices of a spatial square at t=0. At each vertex the tangent
    # plane is the same spacelike x-y plane, with a common inertial observer.
    events = np.array([[0.,0.,0.,0.], [0.,1.,0.,0.],
                       [0.,1.,1.,0.], [0.,0.,1.,0.]])
    tangents = np.tile(np.array([[0.,1.,0.,0.], [0.,0.,1.,0.]]),
                       (4,1,1))
    edges = [(0,1),(1,2),(2,3),(3,0),(0,2)]
    triangles = [(0,1,2),(0,2,3)]
    # The square is explicitly split along its diagonal; the diagonal is
    # required by both triangular boundaries but carries zero perimeter flow.
    cycle = np.array([1.,1.,1.,1.,0.])
    return events, tangents, edges, triangles, cycle


def test_derived_null_frames_are_normalized_and_tangent_orthogonal():
    _, tangents, *_ = tetra_data()
    f = derive_null_normal_frames(tangents)
    ell, n = f["ell"], f["n"]
    assert np.allclose(np.einsum("vi,ij,vj->v", ell, ETA, ell), 0.)
    assert np.allclose(np.einsum("vi,ij,vj->v", n, ETA, n), 0.)
    assert np.allclose(np.einsum("vi,ij,vj->v", ell, ETA, n), -1.)
    assert f["tangent_orthogonality_residual"] < 1e-10


def test_spacelike_worldsheet_tangent_planes_are_required():
    bad = np.tile(np.array([[1.,0.,0.,0.], [0.,1.,0.,0.]]), (2,1,1))
    with pytest.raises(ValueError, match="spacelike"):
        derive_null_normal_frames(bad)


def test_common_cartesian_tetrad_gives_flat_transport_and_closed_coframes():
    events, tangents, edges, triangles, cycle = tetra_data()
    result = evaluate_flat_lorentzian_surface(
        events, tangents, edges, triangles, cycle
    )
    assert np.allclose(result["edge_transport"], np.eye(4)[None,:,:])
    assert result["teleparallel"]["flat_connection"]
    assert result["teleparallel"]["max_flatness_residual"] < 1e-12
    assert np.allclose(result["teleparallel"]["triangle_torsion_closure_defect"], 0.)
    assert np.allclose(result["normal_connection"], 0.)
    assert np.allclose(result["normal_curvature"], 0.)
    assert abs(result["cycle_angular_momentum_proxy"]) < 1e-12


def test_edge_coframes_are_event_differences():
    events, _, edges, _, _ = tetra_data()
    e = edge_coframes_from_events(events, edges)
    assert np.allclose(e[0], events[1]-events[0])
    assert np.allclose(e[1], events[2]-events[1])


def test_identity_transport_is_proper_time_oriented_lorentz():
    T = identity_tetrad_edge_transport([(0,1),(1,2)])
    assert T.shape == (2,4,4)
    assert np.allclose(T[0].T @ ETA @ T[0], ETA)
