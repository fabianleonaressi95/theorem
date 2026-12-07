import numpy as np

from src.q6_z2_constrained_ising import plaquette_fluxes
from src.q6_triangular_q6_refinement import (
    build_q6_triangular_refinement,
    reconstruct_square_fluxes,
    triangle_fluxes_from_links,
)


def test_refinement_counts_and_exact_chain_identities():
    d = build_q6_triangular_refinement()
    assert len(d["base"]["faces"]) == 240
    assert len(d["base"]["edges"]) == 192
    assert len(d["diagonals"]) == 240
    assert len(d["triangles"]) == 480
    assert d["D1_tri_gf2"].shape == (480, 432)
    assert d["D2_tri_gf2"].shape == (160, 480)
    assert np.all((d["D2_tri_gf2"] @ d["D1_tri_gf2"]) % 2 == 0)
    assert d["rank_D1_tri_gf2"] == 369
    assert d["rank_D2_tri_gf2"] == 111
    assert 480 - d["rank_D2_tri_gf2"] == d["rank_D1_tri_gf2"]


def test_both_diagonal_choices_have_same_exact_ranks():
    choices_a = np.zeros(240, dtype=np.uint8)
    choices_b = np.ones(240, dtype=np.uint8)
    a = build_q6_triangular_refinement(choices_a)
    b = build_q6_triangular_refinement(choices_b)
    assert (a["rank_D1_tri_gf2"], a["rank_D2_tri_gf2"]) == (369, 111)
    assert (b["rank_D1_tri_gf2"], b["rank_D2_tri_gf2"]) == (369, 111)
    assert np.all((b["D2_tri_gf2"] @ b["D1_tri_gf2"]) % 2 == 0)


def test_mixed_diagonal_pattern_preserves_chain_identity_and_ranks():
    rng = np.random.default_rng(20261208)
    choices = rng.integers(0, 2, size=240, dtype=np.uint8)
    d = build_q6_triangular_refinement(choices)
    assert d["rank_D1_tri_gf2"] == 369
    assert d["rank_D2_tri_gf2"] == 111


def test_triangle_holonomies_reconstruct_original_square_holonomies():
    rng = np.random.default_rng(20261209)
    links = rng.choice(np.array([-1, 1], dtype=np.int8), size=192)
    for choices in (np.zeros(240, dtype=np.uint8),
                    np.ones(240, dtype=np.uint8),
                    rng.integers(0, 2, size=240, dtype=np.uint8)):
        d = build_q6_triangular_refinement(choices)
        tri = triangle_fluxes_from_links(links, d)
        squares = reconstruct_square_fluxes(tri, d)
        assert np.array_equal(squares, plaquette_fluxes(links, d["base"]))
