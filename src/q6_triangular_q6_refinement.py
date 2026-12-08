"""Diagonal triangulation of the 240 square faces of cubical Q6.

Each square is split into two triangles. The new diagonal is a derived
Z2 link (the product along one of the two boundary paths), not an
independent degree of freedom. All incidence identities are checked over GF(2).
"""
from __future__ import annotations

import numpy as np

from src.q6_z2_constrained_ising import build_q6_z2_gauge_data, gf2_rank


def _edge_key(a, b):
    return (min(int(a), int(b)), max(int(a), int(b)))


def build_q6_triangular_refinement(diagonal_choices=None):
    """Build the face-triangulated Q6 boundary complex.

    diagonal_choices[f] = 0 chooses (v0,v2); 1 chooses (v1,v3), where
    (v0,v1,v2,v3) is the stored cyclic ordering of square f.
    """
    base = build_q6_z2_gauge_data()
    faces = [tuple(map(int, f[3])) for f in base["faces"]]
    if diagonal_choices is None:
        choices = np.zeros(240, dtype=np.uint8)
    else:
        choices = np.asarray(diagonal_choices, dtype=np.uint8)
        if choices.shape != (240,) or not np.all(np.isin(choices, (0, 1))):
            raise ValueError("diagonal_choices must be a 240-vector of bits")

    original_edges = [_edge_key(a, b) for a, b, _ in base["edges"]]
    edge_set = set(original_edges)
    diagonals = []
    face_triangles = []
    for f, cyc in enumerate(faces):
        if len(cyc) != 4:
            raise ArithmeticError("each square face must have four vertices")
        if choices[f] == 0:
            diag = _edge_key(cyc[0], cyc[2])
            tris = ((cyc[0], cyc[1], cyc[2]),
                    (cyc[0], cyc[2], cyc[3]))
        else:
            diag = _edge_key(cyc[1], cyc[3])
            tris = ((cyc[0], cyc[1], cyc[3]),
                    (cyc[1], cyc[2], cyc[3]))
        if diag in edge_set:
            raise ArithmeticError("a face diagonal duplicates an existing edge")
        diagonals.append(diag)
        face_triangles.append(tris)
        edge_set.add(diag)

    refined_edges = original_edges + diagonals
    edge_index = {e: i for i, e in enumerate(refined_edges)}
    triangles = []
    face_triangle_indices = []
    for tris in face_triangles:
        ids = []
        for tri in tris:
            ids.append(len(triangles))
            triangles.append(tuple(map(int, tri)))
        face_triangle_indices.append(tuple(ids))

    d1_tri = np.zeros((len(triangles), len(refined_edges)), dtype=np.uint8)
    for ti, (a, b, c) in enumerate(triangles):
        for u, v in ((a, b), (b, c), (c, a)):
            d1_tri[ti, edge_index[_edge_key(u, v)]] = 1

    d2_tri = np.zeros((len(base["cubes"]), len(triangles)), dtype=np.uint8)
    for ci, cube_faces in enumerate(base["cubes"]):
        for fi in cube_faces:
            d2_tri[ci, list(face_triangle_indices[fi])] = 1

    if np.any((d2_tri @ d1_tri) & 1):
        raise ArithmeticError("triangulated cube boundary does not close over GF(2)")
    rank_d1 = gf2_rank(d1_tri)
    rank_d2 = gf2_rank(d2_tri)
    if (rank_d1, rank_d2) != (369, 111):
        raise ArithmeticError(f"unexpected refined ranks: {(rank_d1, rank_d2)}")
    if d2_tri.shape[1] - rank_d2 != rank_d1:
        raise ArithmeticError("im(d1_tri) != ker(d2_tri) dimensionally")

    return {
        "base": base,
        "diagonal_choices": choices,
        "edges": tuple(refined_edges),
        "diagonals": tuple(diagonals),
        "triangles": tuple(triangles),
        "face_triangle_indices": tuple(face_triangle_indices),
        "D1_tri_gf2": d1_tri,
        "D2_tri_gf2": d2_tri,
        "rank_D1_tri_gf2": rank_d1,
        "rank_D2_tri_gf2": rank_d2,
        "n_triangles": len(triangles),
    }


def triangle_fluxes_from_links(links, data=None):
    """Return triangle holonomies using derived diagonal links.

    The diagonal variable is defined as the product along one boundary
    two-edge path. It is not an independent gauge degree of freedom.
    """
    d = build_q6_triangular_refinement() if data is None else data
    s = np.asarray(links, dtype=np.int8)
    if s.shape != (192,) or not np.all(np.isin(s, (-1, 1))):
        raise ValueError("links must be a 192-vector with entries +/-1")
    refined = np.ones(len(d["edges"]), dtype=np.int8)
    refined[:192] = s
    edge_index = {e: i for i, e in enumerate(d["edges"])}
    for f, (_v, _i, _j, cyc) in enumerate(d["base"]["faces"]):
        v0, v1, v2, v3 = map(int, cyc)
        choice = int(d["diagonal_choices"][f])
        if choice == 0:
            path = (_edge_key(v0, v1), _edge_key(v1, v2))
        else:
            path = (_edge_key(v1, v2), _edge_key(v2, v3))
        refined[192 + f] = (
            s[edge_index[path[0]]] * s[edge_index[path[1]]]
        )
    return np.prod(
        np.where(d["D1_tri_gf2"] != 0, refined[None, :], 1),
        axis=1,
    ).astype(np.int8)


def reconstruct_square_fluxes(triangle_fluxes, data=None):
    """Multiply the two triangle holonomies in each square to recover W_f."""
    d = build_q6_triangular_refinement() if data is None else data
    t = np.asarray(triangle_fluxes, dtype=np.int8)
    if t.shape != (480,) or not np.all(np.isin(t, (-1, 1))):
        raise ValueError("triangle_fluxes must be a 480-vector with entries +/-1")
    return np.asarray([
        np.prod(t[list(pair)]) for pair in d["face_triangle_indices"]
    ], dtype=np.int8)
