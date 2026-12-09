"""Exact Q6 -> coordinate Q4 face inclusion and cubical FEEC prolongation.

The Q6 source is its canonical six-cube 2-skeleton.  We restrict to the
coordinate 4-face with axes 0..3 and axes 4,5 fixed to zero.  The inclusion
is exact in cochain degrees 0,1,2.  Higher Q4 cells are supplied by the
canonical cubical completion; they are not claimed to be stored in Q6's
2-skeleton.
"""
from __future__ import annotations

from itertools import combinations
import numpy as np

from src.rgs_q6_equivariant_cochains import build_q6_cochain_complex
from .mesh import CubicalMesh


def _cube_skeleton(dim):
    masks = tuple(1 << (dim - 1 - d) for d in range(dim))
    edges, edge_index = [], {}
    for v in range(1 << dim):
        for d, mask in enumerate(masks):
            w = v ^ mask
            if v < w:
                edge_index[(v, w)] = len(edges)
                edges.append((v, w, d))
    faces, face_index = [], {}
    for i in range(dim):
        for j in range(i + 1, dim):
            for v in range(1 << dim):
                if v & masks[i] or v & masks[j]:
                    continue
                cyc = (v, v ^ masks[i], v ^ masks[i] ^ masks[j],
                       v ^ masks[j])
                face_index[frozenset(cyc)] = len(faces)
                faces.append((v, i, j, cyc))
    d0 = np.zeros((len(edges), 1 << dim), dtype=np.int64)
    for e, (a, b, _axis) in enumerate(edges):
        d0[e, a], d0[e, b] = -1, 1
    d1 = np.zeros((len(faces), len(edges)), dtype=np.int64)
    for f, (_v, _i, _j, cyc) in enumerate(faces):
        for a, b in zip(cyc, cyc[1:] + cyc[:1]):
            d1[f, edge_index[(min(a, b), max(a, b))]] += (1 if a < b else -1)
    return {"edges": edges, "edge_index": edge_index,
            "faces": faces, "face_index": face_index, "D0": d0, "D1": d1}


def q6_coordinate_q4_inclusion():
    """Return exact inclusion matrices P0,P1,P2 and verify both chain squares."""
    q6 = build_q6_cochain_complex()
    q4 = _cube_skeleton(4)
    # The first four Q6 bit axes are the Q4 axes; the final two bits are 0.
    vertex_map = np.array([v << 2 for v in range(16)], dtype=int)
    P0 = np.zeros((64, 16), dtype=np.int64)
    P1 = np.zeros((192, 32), dtype=np.int64)
    P2 = np.zeros((240, 24), dtype=np.int64)
    P0[vertex_map, np.arange(16)] = 1

    for j, (a, b, axis) in enumerate(q4["edges"]):
        ga, gb = int(vertex_map[a]), int(vertex_map[b])
        P1[q6["edge_index"][(ga, gb)], j] = 1

    for j, (_v, _i, _k, cyc) in enumerate(q4["faces"]):
        gcyc = tuple(int(vertex_map[v]) for v in cyc)
        target = q6["face_index"][frozenset(gcyc)]
        # The coordinate inclusion preserves the ordered (i,j) orientation.
        P2[target, j] = 1

    # Chain-map identities hold on the image subcomplex: pull the ambient
    # coboundary back through the inclusion. The naive full-matrix
    # identities q6.Dk @ Pk == P{k+1} @ q4.Dk are FALSE: Q6 edges/faces
    # transverse to the coordinate slice contribute to the ambient
    # coboundary but have no Q4 preimage. Those transverse contributions
    # are measured below as the ambient defect, not asserted away.
    c0 = P1.T @ (q6["D0"] @ P0) - q4["D0"]
    c1 = P2.T @ (q6["D1"] @ P1) - q4["D1"]
    ambient_d0_defect = int(np.count_nonzero(q6["D0"] @ P0 - P1 @ q4["D0"]))
    ambient_d1_defect = int(np.count_nonzero(q6["D1"] @ P1 - P2 @ q4["D1"]))
    K6 = q6["D1"].T @ q6["D1"]
    K4 = q4["D1"].T @ q4["D1"]
    restricted = P1.T @ K6 @ P1
    ambient_maxwell_defect = restricted - K4
    assert np.count_nonzero(c0) == 0
    assert np.count_nonzero(c1) == 0
    return {
        "q4": q4, "P0": P0, "P1": P1, "P2": P2,
        "checks": {
            "D0_chain_map_exact_on_image": bool(np.array_equal(
                P1.T @ q6["D0"] @ P0, q4["D0"])),
            "D1_chain_map_exact_on_image": bool(np.array_equal(
                P2.T @ q6["D1"] @ P1, q4["D1"])),
        },
        "measured_defects": {
            "ambient_coboundary_d0_defect_nnz": ambient_d0_defect,
            "ambient_coboundary_d1_defect_nnz": ambient_d1_defect,
            "ambient_maxwell_restriction_defect_frobenius": float(
                np.linalg.norm(ambient_maxwell_defect)),
            "ambient_maxwell_restriction_defect_nnz": int(
                np.count_nonzero(ambient_maxwell_defect)),
        },
        "dimensions": {"Q4_C0": 16, "Q4_C1": 32, "Q4_C2": 24,
                       "Q6_C0": 64, "Q6_C1": 192, "Q6_C2": 240},
        "scope": "Exact coordinate 4-face inclusion in degrees 0..2 on the image subcomplex; Q6 3/4-cells are not part of the stored 2-skeleton. Ambient (transverse) coboundary and Maxwell contributions are reported as measured defects, not claimed to vanish."
    }


def cubical_whitney_prolongation(coarse: CubicalMesh, fine: CubicalMesh):
    """Tensor-product lowest-order cubical Whitney prolongations P_k.

    Coarse must be the unit 4-cube with N=1; fine a nested uniform mesh N.
    Matrix convention: fine cochain = P_k @ coarse cochain.
    """
    if coarse.dim != fine.dim or coarse.dim != 4:
        raise ValueError("only same-dimensional 4D meshes are supported")
    if any(n != 1 for n in coarse.Ns):
        raise ValueError("coarse mesh must be the unit 4-cube (N=1)")
    if len(set(fine.Ns)) != 1 or fine.Ns[0] < 1:
        raise ValueError("fine mesh must be uniform")
    N, d = fine.Ns[0], fine.dim
    Ps = []
    for k in range(d + 1):
        P = np.zeros((fine.nk[k], coarse.nk[k]), dtype=float)
        for fid, face in enumerate(fine.faces[k]):
            vary = tuple(face.vary)
            fixed = dict(face.fixed)
            choices = [tuple((a, b) for a in range(d) if a not in vary
                             for b in (0, 1))]
            # Enumerate coarse endpoint choices on every non-varying axis.
            from itertools import product
            axes = [a for a in range(d) if a not in vary]
            for bits in product((0, 1), repeat=d-k):
                coarse_fixed = tuple(sorted(zip(axes, bits)))
                cid = coarse.key2id[(k, vary, coarse_fixed, (0,) * k)]
                weight = float(N ** (-k))
                for ax, bit in zip(axes, bits):
                    x = fixed[ax] / N
                    weight *= (1.0 - x) if bit == 0 else x
                if weight:
                    P[fid, cid] = weight
        Ps.append(P)
    return Ps


def audit_q6_to_4d_feec_bridge(levels=(2, 4)):
    """Exact Q6 slice + numerical commuting FEEC prolongation checks."""
    inclusion = q6_coordinate_q4_inclusion()
    coarse = CubicalMesh(1, 4)
    rows = []
    for N in levels:
        fine = CubicalMesh(int(N), 4)
        Ps = cubical_whitney_prolongation(coarse, fine)
        residuals = []
        for k in range(4):
            lhs = fine.dmat[k] @ Ps[k]
            rhs = Ps[k + 1] @ coarse.dmat[k]
            residuals.append(float(np.max(np.abs(lhs - rhs))))
        rows.append({
            "N": int(N),
            "dof_counts": [int(n) for n in fine.nk],
            "commuting_residual_inf": residuals,
            "commuting_exact_to_roundoff": bool(max(residuals) < 1e-14),
            "prolongation_shapes": [list(P.shape) for P in Ps],
        })
    return {
        "audit": "Q6_COORDINATE_Q4_FEEC_BRIDGE",
        "inclusion": {k: v for k, v in inclusion.items() if k not in ("q4", "P0", "P1", "P2")},
        "refinement": rows,
        "epistemic_status": {
            "exact": ["Q6 coordinate 4-face inclusion is a chain map on the image subcomplex in degrees 0,1,2",
                      "tensor-product cubical prolongation commutes with the 4D incidence complex to floating-point roundoff"],
            "measured_not_claimed": ["ambient transverse coboundary and Maxwell-kernel contributions on the coordinate slice (see measured_defects)"],
            "open": ["Q6 stored 2-skeleton has no 3- or 4-cell incidence data",
                     "this coordinate face is not a nontrivial irrational cut-and-project",
                     "uniform FEEC boundedness/discrete compactness and operator convergence",
                     "identification of the resulting Euclidean 4D complex with a Lorentzian physical sector"]
        }
    }


if __name__ == "__main__":
    import json
    print(json.dumps(audit_q6_to_4d_feec_bridge(), indent=2))
