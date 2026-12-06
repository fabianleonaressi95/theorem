from __future__ import annotations

import importlib.util
from pathlib import Path


MODULE_PATH = (
    Path(__file__).resolve().parents[1]
    / "scripts"
    / "audit_icosahedral_q6_mixed_representation.py"
)
SPEC = importlib.util.spec_from_file_location(
    "audit_icosahedral_q6_mixed_representation", MODULE_PATH
)
MODULE = importlib.util.module_from_spec(SPEC)
assert SPEC is not None and SPEC.loader is not None
SPEC.loader.exec_module(MODULE)


def test_dodecahedron_dual_and_c3_character_multiplicities():
    result = MODULE.run_audit()
    assert result["dodeca_vertices"] == 20
    assert result["dodeca_edges"] == 30
    assert result["dodeca_C3_sector_dimensions"] == [8, 6, 6]


def test_truncated_icosahedron_and_c3_action():
    result = MODULE.run_audit()
    assert result["soccer_vertices"] == 60
    assert result["soccer_edges"] == 90
    assert result["soccer_faces"] == 32
    assert result["spatial_C3_orbits"] == 20


def test_nine_mixed_sectors_and_q6_sector_dimensions():
    result = MODULE.run_audit()
    assert len(result["mixed_sector_dimensions"]) == 9
    assert set(result["mixed_sector_dimensions"].values()) == {20}
    assert sorted(result["q6_sector_dimensions"].values()) == (
        [4, 4, 4, 4, 8, 8, 8, 8, 16]
    )


def test_q6_embeds_equivariantly_and_distinguishes_kun_from_constant():
    result = MODULE.run_audit()
    assert result["embedding_isometry_residual"] < 1e-10
    assert result["spatial_intertwining_residual"] < 1e-10
    assert result["internal_intertwining_residual"] < 1e-10
    assert result["constant_mode_intertwining_residual"] < 1e-10
    assert abs(result["kun_uniform_overlap"] - 1/8) < 1e-10
    assert result["kun_is_distinct_from_constant_mode"] is True
    assert result["laplacian_intertwining_claimed"] is False


def test_equivariant_chain_map_on_vertices_and_edges():
    result = MODULE.audit_equivariant_chain_map()
    assert result["source_chain_dimensions"] == [64, 192, 240]
    assert result["target_product_chain_dimensions"] == [180, 450, 366]
    assert result["source_boundary_squared_residual"] < 1e-10
    assert result["target_boundary_squared_residual"] < 1e-10
    assert result["degree_1_chain_map_residual"] < 1e-8
    assert result["face_boundary_annihilation_residual"] < 1e-8
    assert result["spatial_equivariance_residual"] < 1e-8
    assert result["internal_equivariance_residual"] < 1e-8
    assert result["source_boundary_ranks"] == [63, 129]
    assert result["source_cycle_space_dimension"] == 129
    assert result["source_betti_1"] == 0
    assert result["source_betti_2"] == 111
    assert result["transferred_source_cycle_rank"] == 0
