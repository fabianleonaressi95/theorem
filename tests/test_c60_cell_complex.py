#!/usr/bin/env python3
"""Tests for the C60 cell complex (A8b-d)."""
import sys
from pathlib import Path

import numpy as np
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from scripts.c60_cell_complex import betti, build_c60, cell_complex


@pytest.fixture(scope="module")
def c60():
    faces, nv, _ = build_c60()
    edges, d1, d2 = cell_complex(faces, nv)
    return faces, nv, edges, d1, d2


def test_c60_counts(c60):
    faces, nv, edges, d1, d2 = c60
    sizes = [len(f) for f in faces]
    assert nv == 60 and len(edges) == 90 and len(faces) == 32
    assert sizes.count(5) == 12 and sizes.count(6) == 20


def test_boundary_squared_zero(c60):
    _, _, _, d1, d2 = c60
    assert np.abs(d1 @ d2).max() < 1e-12


def test_betti_sphere(c60):
    faces, nv, edges, d1, d2 = c60
    b = betti(d1, d2, nv, len(edges), len(faces))
    assert b == [1, 0, 1]
    assert nv - len(edges) + len(faces) == 2


def test_angular_defect_and_gb(c60):
    faces, nv, _, _, _ = c60
    sizes = [len(f) for f in faces]
    vfaces = {v: [] for v in range(nv)}
    for j, f in enumerate(faces):
        for v in set(f):
            vfaces[v].append(j)
    interior = {5: 108.0, 6: 120.0}
    defects = [360.0 - sum(interior[sizes[j]] for j in vfaces[v])
               for v in range(nv)]
    assert max(defects) - min(defects) < 1e-9
    assert abs(defects[0] - 12.0) < 1e-9
    pent = [j for j in range(len(faces)) if sizes[j] == 5]
    charges = [sum(defects[v] for v in set(faces[pj])) for pj in pent]
    assert all(abs(c - 60.0) < 1e-9 for c in charges)
    assert abs(sum(defects) - 720.0) < 1e-9  # 4 pi steradians
