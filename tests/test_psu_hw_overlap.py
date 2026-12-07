#!/usr/bin/env python3
"""Algebraic tests for the PSU<->HW overlap audit (no heavy FEEC run)."""
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from scripts.audit_psu_hw_sector_overlap import (
    embed_vertex, vertex_signs, antipode_edge_perm, parity_content)
from scripts.audit_q6_singular_feec_refinement import (
    build_q6_two_skeleton_refinement)
from scripts.psu_hourglass_vector_field import hourglass_radius


def test_embed_antipode_is_central_inversion():
    rng = np.random.default_rng(0)
    for _ in range(20):
        s = rng.choice([-1.0, 1.0], size=6)
        Xa = embed_vertex(s)
        Xb = embed_vertex(-s)
        assert np.allclose(Xb, -Xa, atol=1e-12)


def test_embed_on_surface_radius():
    s = np.ones(6)
    X = embed_vertex(s)
    z = X[2]
    r_hg = hourglass_radius(z, r_e=0.35, r_p=1.0, L=1.0, p=2.0)
    # |s5+s6|/2 = 1 -> modulation factor 1.10
    assert abs(np.hypot(X[0], X[1]) - 1.10 * r_hg) < 1e-12


def test_antipode_perm_is_involution():
    c = build_q6_two_skeleton_refinement(1)
    perm = antipode_edge_perm(c)
    assert np.array_equal(perm[perm], np.arange(len(perm)))
    assert not np.any(perm == np.arange(len(perm)))  # no fixed edges


def test_parity_content_pure_states():
    F = np.random.default_rng(1).normal(size=50)
    perm = np.random.default_rng(2).permutation(50)
    # make perm an involution for a clean test
    perm = np.argsort(perm)
    even, odd = parity_content(F, perm)
    assert abs(even + odd - 1.0) < 1e-12
