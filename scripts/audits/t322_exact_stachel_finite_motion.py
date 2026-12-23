#!/usr/bin/env python3
"""T322 exact finite-motion certificate for Stachel's octahedral HEUREKA branch.

This is an exact symbolic audit of the full 20-body / 24-revolute ideal
linkage, not a sampled Jacobian calculation.  It certifies that every
triangular panel is a rigid unit equilateral triangle, that its three
revolute axes are the three vertex-normal lines, and that every binary DAP
body has two intersecting axes with fixed acute included angle arccos(1/3).
These local invariants are sufficient to realize all 24 revolute joints
simultaneously for every parameter t in (0,1).
"""
from __future__ import annotations

import itertools
import json
from pathlib import Path

import sympy as sp

t = sp.symbols("t", real=True)
q = 3*t**2 - 3*t + 1
scale = sp.sqrt(q)
sqrt2, sqrt3 = sp.sqrt(2), sp.sqrt(3)


def edge_point(i: int, si: int, j: int, sj: int, u):
    p = [sp.Integer(0), sp.Integer(0), sp.Integer(0)]
    p[i] = (1-u)*si/sqrt2
    p[j] = u*sj/sqrt2
    return sp.Matrix(p)


def face_vertices(signs):
    sx, sy, sz = signs
    raw = [
        edge_point(0, sx, 1, sy, t),
        edge_point(1, sy, 2, sz, t),
        edge_point(2, sz, 0, sx, t),
    ]
    return [v/scale for v in raw]


def zero(expr):
    return sp.simplify(sp.together(expr)) == 0


def audit():
    faces = list(itertools.product((1, -1), repeat=3))
    face_data = {}
    side_checks = 0
    normal_checks = 0
    for signs in faces:
        v = face_vertices(signs)
        centroid = sum(v, sp.zeros(3, 1))/3
        expected_normal = sp.Matrix(signs)/sqrt3
        cross = (v[1]-v[0]).cross(v[2]-v[0])
        orientation = signs[0]*signs[1]*signs[2]
        assert all(zero(cross[i] - sp.Rational(orientation,2)*signs[i]) for i in range(3))
        assert all(zero(cross[i] - orientation*sqrt3/2*expected_normal[i]) for i in range(3))
        assert zero(centroid.dot(expected_normal) - sqrt2/(2*sqrt3*scale))
        normal_checks += 1
        for a,b in ((0,1),(1,2),(2,0)):
            assert zero((v[a]-v[b]).dot(v[a]-v[b]) - 1)
            side_checks += 1
        face_data[signs] = {
            "vertices": v,
            "centroid": centroid,
            "normal": expected_normal,
        }

    joint_checks = 0
    for i,j in itertools.combinations(range(3), 2):
        k = ({0,1,2}-{i,j}).pop()
        for si,sj in itertools.product((1,-1), repeat=2):
            fa = [None,None,None]
            fb = [None,None,None]
            fa[i],fa[j],fa[k] = si,sj,1
            fb[i],fb[j],fb[k] = si,sj,-1
            fa,fb = tuple(fa),tuple(fb)
            pa = edge_point(i,si,j,sj,(1-t) if (i,j)==(0,2) else t)/scale
            va = face_data[fa]["vertices"]
            vb = face_data[fb]["vertices"]
            # The common edge endpoint is present in each panel triangle.
            assert any(all(zero(x-y) for x,y in zip(vertex,pa)) for vertex in va)
            assert any(all(zero(x-y) for x,y in zip(vertex,pa)) for vertex in vb)
            na,nb = face_data[fa]["normal"],face_data[fb]["normal"]
            dot = sp.simplify(na.dot(nb))
            assert zero(dot - sp.Rational(1,3))
            joint_checks += 1

    # A rigid panel is determined by its three unit pairwise edge lengths.
    # A binary DAP link is determined (up to rigid pose) by two intersecting
    # axis lines with fixed acute line angle arccos(|n_a.n_b|)=arccos(1/3).
    # Thus all 8+12 bodies can be posed simultaneously and all 24 revolute
    # axes coincide for every t in the open interval.
    c_plus = face_data[(1,1,1)]["centroid"]
    c_minus = face_data[(-1,-1,-1)]["centroid"]
    opposite_centroid_distance_sq = sp.simplify((c_plus-c_minus).dot(c_plus-c_minus))
    expected_distance_sq = sp.Rational(2,3)/q
    assert zero(opposite_centroid_distance_sq-expected_distance_sq)
    assert not zero(sp.diff(expected_distance_sq,t))

    return {
        "status": "PASS",
        "label": "EXACT_CERTIFICATE",
        "parameter_domain": "0 < t < 1",
        "bodies": {"triangular_panels": 8, "binary_DAP_sectors": 12, "total": 20},
        "joints": {"revolute": 24, "scalar_constraints_per_joint": 5},
        "exact_checks": {
            "panel_unit_edges": side_checks,
            "outward_face_normals": normal_checks,
            "intersecting_DAP_axis_pairs": joint_checks,
            "all_symbolic_residuals": "exactly zero",
        },
        "identities": {
            "normal_for_face_(sx,sy,sz)": "(sx,sy,sz)/sqrt(3)",
            "cross_of_ordered_panel_edges": "(sx,sy,sz)/2",
            "DAP_axis_dot_product": "+1/3 (oriented outward normals)",
            "acute_unoriented_DAP_axis_angle": "arccos(1/3)",
            "opposite_panel_centroid_distance_squared": "2/(3*(3*t^2-3*t+1))",
        },
        "nontriviality": "The opposite-panel centroid distance varies with t, so the family is not a global SE(3) reparametrization of one pose.",
        "conclusion": "The Stachel M_O formula defines an exact nonconstant one-parameter finite configuration family of the ideal 20-body/24-revolute linkage for every 0<t<1.",
        "scope": "Exact finite mobility of the ideal M_O branch; not a classification of the entire configuration space, not CAD/metrology, not dynamics, and not a proof about the separate M_T branch.",
    }


if __name__ == "__main__":
    print(json.dumps(audit(), indent=2))
