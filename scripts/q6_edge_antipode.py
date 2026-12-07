#!/usr/bin/env python3
"""Q6 edge antipode: permutation + sign of the Z2 cell symmetry.

Shared helper for audits that need the induced action of the vertex
antipode p -> 1-p on 1-cochains of the Q6 two-skeleton.

The bit-complement is order-reversing on vertex tuples, so the
canonical (sorted) edge key flips orientation for EVERY edge:
the induced action on 1-cochains is the SIGNED permutation
A1 = -P, not P.  Returns (perm, signs) with signs = -1.
"""
from __future__ import annotations

import numpy as np


def antipode_edge_perm(complex_):
    """Permutation of edge indices under vertex antipode p -> 1-p.

    Returns (perm, signs): (A1 F)_e = sign_e * F_{perm(e)}.
    """
    edges = complex_.edges
    eidx = {e: i for i, e in enumerate(edges)}
    perm = np.empty(len(edges), dtype=int)
    signs = np.empty(len(edges))
    for i, (a, b) in enumerate(edges):
        aa = tuple(1 - np.asarray(a))
        bb = tuple(1 - np.asarray(b))
        # canonical edges have a < b; complement reverses the order,
        # so aa > bb for EVERY edge -> the cochain sign is always -1
        assert aa > bb
        key, s = (bb, aa), -1.0
        perm[i] = eidx[key]
        signs[i] = s
    return perm, signs
