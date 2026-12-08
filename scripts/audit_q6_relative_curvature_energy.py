#!/usr/bin/env python3
"""T184: relative-curvature energy and Hodge decomposition on Q6.

Part 1 -- relative plaquette energy.
  Q_f = W_f^+ (W_f^R)^dagger  in SU(2), gauge-covariant by conjugation
  at the base vertex (T183).  For SU(2), Q = cos(a) I + i sin(a) n.sigma
  with a = arccos(Re Tr Q / 2) in [0, pi];  Log Q = i a n.sigma and
      ||Log Q||_F^2 = 2 a^2.
  Energy (declared convention, uniform weights w_f = 1):
      E_rel = sum_f a_f^2 ,   E_wilson = sum_f (1 - cos a_f).
  No coupling g is fixed; we report the geometric sums only.

Part 2 -- Hodge decomposition of the curvature 2-cochain.
  The relative angle a_f (and the Wilson density) are scalar fields on
  the 240 faces, i.e. elements of C^2 of the cubical complex.  With no
  3-cells, C^2 = im(d1) (+) ker(d1^T): the "exact" part is the image of
  the edge coboundary d1, the "harmonic" part is ker(d1^T).  We measure
  what fraction of the curvature field is exact (gauge-like) versus
  harmonic (potentially topological).  Unweighted Euclidean projection;
  mass-weighted Hodge is a declared future refinement.

Also reports polar vs non-polar split of both energies and of the
harmonic component.

Outputs audits/Q6_RELATIVE_CURVATURE_ENERGY.json.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from scripts.audit_q6_discrete_cartan import (
    reconstruct_seed, spatial_coframes, q6_squares)
from scripts.audit_q6_singular_feec_refinement import (
    build_q6_two_skeleton_refinement)
import scripts.audit_q6_spinor_relative_holonomy as T181
import scripts.audit_q6_spinorial_gauge_sensitivity as T182
import scripts.audit_q6_covariant_plaquette_holonomy as T183


def run():
    X, edges = reconstruct_seed()
    T181.edges_g, T181.edges_h, T181.edges_ax = (
        edges[:, 0], edges[:, 1], edges[:, 2])
    nv = len(X)
    E = spatial_coframes(X)
    Q, _, _, _ = T181.coframe_frames(X)
    deg = set(T182.degenerate_sites(E))
    squares = [tuple(int(t) for t in sq) for sq in q6_squares()]

    eidx, links3 = T181.oriented_edge_data(X, edges)
    phases = T181.link_phases()
    up, um = T182.build_oriented_links(eidx, links3, phases,
                                       T181.edges_g, T181.edges_h,
                                       T181.edges_ax, nv)
    S = [T181.so3_to_su2(Q[i]) for i in range(nv)]
    R = {(a, b): S[a] @ um[(a, b)] @ S[b].conj().T for (a, b) in um}

    Wp = T183.plaquette_product(up, squares)
    Wr = T183.plaquette_product(R, squares)

    # ---- Part 1: Q_f and energies ------------------------------------
    a_rel = np.empty(len(squares))
    wilson_rel = np.empty(len(squares))
    for i, (Wp_f, Wr_f) in enumerate(zip(Wp, Wr)):
        Qf = Wp_f @ Wr_f.conj().T
        tr2 = float(np.real(np.trace(Qf)) / 2.0)
        a = float(np.arccos(np.clip(tr2, -1.0, 1.0)))
        a_rel[i] = a
        wilson_rel[i] = 1.0 - tr2  # = 1 - cos a

    touch = np.array([any(v in deg for v in sq) for sq in squares])

    E_rel = float(np.sum(a_rel ** 2))
    E_wilson = float(np.sum(wilson_rel))
    report1 = {
        "convention": "Q_f = W_f^+ (W_f^R)^dag; a_f = arccos(ReTr/2); "
                      "E_rel = sum a_f^2; E_wilson = sum (1 - cos a_f); "
                      "uniform weights",
        "E_rel_total": E_rel,
        "E_wilson_total": E_wilson,
        "a_rel_mean": float(a_rel.mean()),
        "a_rel_max": float(a_rel.max()),
        "E_rel_touching": float(a_rel[touch].__pow__(2).sum()),
        "E_rel_untouched": float(a_rel[~touch].__pow__(2).sum()),
        "E_wilson_touching": float(wilson_rel[touch].sum()),
        "E_wilson_untouched": float(wilson_rel[~touch].sum()),
        "n_touching": int(touch.sum()),
    }

    # ---- Part 2: Hodge decomposition of curvature 2-cochain -----------
    c = build_q6_two_skeleton_refinement(1)
    d1 = c.d1.toarray() if hasattr(c.d1, "toarray") else np.asarray(c.d1)
    # map c.faces order -> my squares order via vertex-int sets
    def face_key(face):
        ints = []
        for v in face:
            ints.append(sum(int(b) << k for k, b in enumerate(v)))
        return tuple(sorted(ints))
    sq_key = {tuple(sorted(sq)): i for i, sq in enumerate(squares)}
    order = []
    for f in c.faces:
        order.append(sq_key[face_key(f)])
    assert len(set(order)) == 240

    # curvature fields in c.faces order
    a_field = a_rel[np.array(order)]
    w_field = wilson_rel[np.array(order)]

    # im(d1): exact 2-cochains; ker(d1^T): harmonic (no 3-cells)
    U, sv, Vt = np.linalg.svd(d1, full_matrices=False)
    rank = int(np.sum(sv > 1e-10))
    P_im = U[:, :rank] @ U[:, :rank].T          # projector onto im(d1)
    # harmonic = complement within R^240
    res = {}
    for name, field in (("alpha_rel", a_field), ("wilson", w_field)):
        f = field - field.mean() * 0.0  # keep raw field (no mean removal)
        exact = P_im @ f
        harm = f - exact
        res[name] = {
            "exact_fraction": float(np.sum(exact ** 2)
                                    / np.sum(f ** 2)),
            "harmonic_fraction": float(np.sum(harm ** 2)
                                       / np.sum(f ** 2)),
            "harmonic_norm": float(np.linalg.norm(harm)),
            "exact_norm": float(np.linalg.norm(exact)),
        }
    # harmonic content polar vs untouched: need touch flags in c order
    touch_c = touch[np.array(order)]
    # harmonic part of alpha field, split
    f = a_field
    exact = P_im @ f
    harm = f - exact
    res["alpha_rel"]["harmonic_norm_touching"] = float(
        np.linalg.norm(harm[touch_c]))
    res["alpha_rel"]["harmonic_norm_untouched"] = float(
        np.linalg.norm(harm[~touch_c]))
    res["alpha_rel"]["harmonic_mean_touching"] = float(
        harm[touch_c].mean())
    res["alpha_rel"]["harmonic_mean_untouched"] = float(
        harm[~touch_c].mean())

    report2 = {
        "d1_shape": list(d1.shape),
        "rank_d1": rank,
        "harmonic_dim_C2": 240 - rank,
        "decomposition": res,
        "note": "unweighted Euclidean Hodge; mass-weighted refinement "
                "declared OPEN",
    }

    out = {"part1_relative_energy": report1,
           "part2_hodge_decomposition": report2}
    path = Path(__file__).resolve().parent.parent / "audits" / \
        "Q6_RELATIVE_CURVATURE_ENERGY.json"
    path.write_text(json.dumps(out, indent=2))
    print(json.dumps(out, indent=2))


if __name__ == "__main__":
    run()
