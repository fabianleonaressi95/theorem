import numpy as np
import pytest

from src.q6_e8_utau_weitzenbock import (
    bochner_forman_report, projected_edge_data,
)
from src.q6_sheaf_vision import q6_edges


def _duplicated_sphere_directions():
    # 32 distinct generic rays, each with a two-state fiber above it.
    i = np.arange(32, dtype=float)
    z = 1.0 - 2.0 * (i + 0.5) / 32.0
    phi = i * np.pi * (3.0 - np.sqrt(5.0))
    r = np.sqrt(1.0 - z*z)
    base = np.column_stack((r*np.cos(phi), r*np.sin(phi), z))
    return np.vstack((base, base))


def test_projection_keeps_64_states_and_192_edge_fiber_labels():
    directions = _duplicated_sphere_directions()
    labels = np.arange(64) % 2
    sheaf, fiber = projected_edge_data(directions, labels)
    assert len(sheaf.transports) == 192
    assert len(fiber) == 192
    assert set(fiber.values()) <= {0, 1}
    # The two sheets are still distinct states even though their base rays coincide.
    assert np.allclose(directions[0], directions[32])
    assert len(directions) == 64


def test_orthogonal_spherical_connection_has_zero_forman_residual():
    sheaf, _ = projected_edge_data(_duplicated_sphere_directions())
    report = bochner_forman_report(sheaf)
    assert report["dimension"] == 128
    assert report["n_vertices"] == 64
    assert report["n_edges"] == 192
    assert report["reconstruction_error_fro"] < 1e-8
    assert report["forman_fro"] < 1e-8
    assert report["forman_max_abs"] < 1e-9
    assert report["bochner_min_eigenvalue"] > -1e-8
    # Curvature/holonomy is not the same object as the degree-zero Forman term.
    assert report["square_holonomy_energy"] > 1e-8
    assert report["operator_min_eigenvalue"] > -1e-8


def test_antipodal_neighbor_is_rejected_as_ambiguous():
    directions = _duplicated_sphere_directions()
    directions[1] = -directions[0]
    with pytest.raises(ValueError, match="antipodal"):
        projected_edge_data(directions)



def test_exact_e8_utau_projection_drives_spherical_weitzenboeck():
    from src.q6_e8_utau_weitzenbock import build_exact_e8_utau_sheaf

    sheaf, fiber_edges, projection = build_exact_e8_utau_sheaf()
    assert projection["positive_ray_count"] == 32
    assert projection["projective_line_count"] == 16
    assert projection["pair_hamming_counts"] == {1: 12, 3: 20}
    assert len(projection["directions"]) == 64
    assert len(fiber_edges) == 192
    assert set(fiber_edges.values()) <= {0, 1}
    report = bochner_forman_report(sheaf)
    assert report["reconstruction_error_fro"] < 1e-8
    assert report["forman_fro"] < 1e-8
    assert report["bochner_min_eigenvalue"] > -1e-8
