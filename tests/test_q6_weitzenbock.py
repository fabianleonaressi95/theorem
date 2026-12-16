import numpy as np
import pytest

from src.q6_sheaf_vision import Q6BinocularSheaf
from src.q6_weitzenbock import (
    block_bochner_weitzenboeck,
    dense_sheaf_laplacian,
)


def test_connection_sheaf_has_zero_vertex_forman_remainder():
    laplacian = dense_sheaf_laplacian(Q6BinocularSheaf.flat())
    split = block_bochner_weitzenboeck(laplacian, block_size=2)
    assert split.reconstruction_error < 1e-10
    assert split.bochner_min_eigenvalue > -1e-9
    assert np.linalg.norm(split.forman, ord="fro") < 1e-10


def test_orthogonal_coordinate_connection_also_has_zero_forman_term():
    sheaf = Q6BinocularSheaf.coordinate_rotations((0.1, -0.2, 0.3, -0.4, 0.5, -0.6))
    split = block_bochner_weitzenboeck(dense_sheaf_laplacian(sheaf), 2)
    assert split.reconstruction_error < 1e-10
    assert np.linalg.norm(split.forman, ord="fro") < 1e-9
    assert split.bochner_min_eigenvalue > -1e-8


def test_general_block_operator_has_nonzero_block_diagonal_remainder():
    # Scalar two-node example embedded as 1x1 blocks: A=[[5,-2],[-2,1]].
    a = np.array([[5.0, -2.0], [-2.0, 1.0]])
    split = block_bochner_weitzenboeck(a, block_size=1)
    expected_b = np.array([[2.0, -2.0], [-2.0, 2.0]])
    expected_f = np.diag([3.0, -1.0])
    assert np.allclose(split.bochner, expected_b)
    assert np.allclose(split.forman, expected_f)
    assert split.bochner_min_eigenvalue >= -1e-12
    assert split.reconstruction_error < 1e-12


def test_rejects_nonsymmetric_operator():
    with pytest.raises(ValueError, match="symmetric"):
        block_bochner_weitzenboeck(np.array([[1.0, 0.0], [1.0, 1.0]]))
