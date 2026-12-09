import numpy as np
from scripts.audit_rgs_q6_triplet_residual_geometry import (
    classify_parent_face_intersection, _inverse_sqrt_psd,
)


def test_parent_face_intersection_classification():
    a = {(0, 0), (1, 0), (1, 1), (0, 1)}
    edge_neighbor = {(1, 0), (2, 0), (2, 1), (1, 1)}
    vertex_neighbor = {(1, 1), (2, 1), (2, 2), (1, 2)}
    disjoint = {(3, 3), (4, 3), (4, 4), (3, 4)}
    assert classify_parent_face_intersection(a, edge_neighbor) == "shared_edge"
    assert classify_parent_face_intersection(a, vertex_neighbor) == "shared_vertex"
    assert classify_parent_face_intersection(a, disjoint) == "disjoint"


def test_inverse_sqrt_psd_whitens_positive_definite_gram():
    gram = np.array([[4.0, 1.0], [1.0, 2.0]])
    inverse_root = _inverse_sqrt_psd(gram)
    whitened = inverse_root @ gram @ inverse_root
    assert np.allclose(whitened, np.eye(2), atol=1e-12)
