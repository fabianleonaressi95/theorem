#!/usr/bin/env python3
"""T170: exact octahedral Kiper symmetry + T098 gradient/barycentre audit."""
from __future__ import annotations
from itertools import combinations, product
import json
import numpy as np

A = 100.0
R = A / np.sqrt(2.0)
TOL = 2e-10


def face_vertices(s):
    return np.array([[s[0]*R, 0., 0.], [0., s[1]*R, 0.], [0., 0., s[2]*R]])


def face_center(s):
    return R * np.asarray(s, dtype=float) / 3.0


def edge_midpoint(x, y):
    return 0.5 * (x + y)


def kiper_edge_audit():
    signs = list(product((-1, 1), repeat=3))
    records = []
    for i, s in enumerate(signs):
        for t in signs[i+1:]:
            diff = [k for k in range(3) if s[k] != t[k]]
            if len(diff) != 1:
                continue
            k = diff[0]
            Os, Ot = face_center(s), face_center(t)
            Q = np.eye(3); Q[k, k] = -1.0
            common = [j for j in range(3) if j != k]
            m = np.zeros(3)
            m[common[0]] = s[common[0]] * R / 2.0
            m[common[1]] = s[common[1]] * R / 2.0
            records.append({
                "faces": [s, t],
                "mirror_coordinate": k,
                "reflection_residual": float(np.linalg.norm(Q @ Os - Ot)),
                "edge_fixed_residual": float(np.linalg.norm(Q @ m - m)),
                "equal_radius_residual": float(abs(np.linalg.norm(Os-m)-np.linalg.norm(Ot-m))),
                "radius": float(np.linalg.norm(Os-m)),
            })
    assert len(records) == 12
    return records


def cardan_and_hexagon_audit():
    rows = []
    for s in product((-1, 1), repeat=3):
        V = face_vertices(s)
        O = face_center(s)
        mids = [edge_midpoint(V[i], V[j]) for i, j in ((0,1),(0,2),(1,2))]
        cardans = []
        for i in range(3):
            j, k = [q for q in range(3) if q != i]
            A0 = edge_midpoint(V[i], V[j])
            B0 = edge_midpoint(V[i], V[k])
            C = (V[i] + A0 + B0) / 3.0
            cardans.append(C)
            assert np.allclose([np.linalg.norm(C-A0), np.linalg.norm(C-B0),
                                np.linalg.norm(C-V[i])], A/(2*np.sqrt(3)), atol=TOL)
        pts = np.vstack([mids, cardans])
        n = np.asarray(s, float) / np.sqrt(3.0)
        e1 = V[1]-V[0]; e1 /= np.linalg.norm(e1)
        e2 = np.cross(n, e1)
        z = pts - O
        ang = np.arctan2(z @ e2, z @ e1)
        cyc = pts[np.argsort(ang)]
        sides = np.linalg.norm(np.roll(cyc, -1, axis=0)-cyc, axis=1)
        radii = np.linalg.norm(pts-O, axis=1)
        rows.append({
            "face": s,
            "max_radius_error": float(np.max(np.abs(radii-R/np.sqrt(6.0)))),
            "max_hex_side_error": float(np.max(np.abs(sides-R/np.sqrt(6.0)))),
            "max_planarity_error": float(np.max(np.abs(z @ n))),
        })
    return rows


def boundary_mean_gradient(vertices, values):
    x = np.asarray(vertices, float); f = np.asarray(values, float)
    normal = np.cross(x[1]-x[0], x[2]-x[0])
    area = np.linalg.norm(normal)/2.0
    normal /= np.linalg.norm(normal)
    flux = np.zeros(3)
    for i, j in ((0,1),(1,2),(2,0)):
        edge = x[j]-x[i]
        length = np.linalg.norm(edge)
        outward = np.cross(edge/length, normal)
        flux += 0.5*(f[i]+f[j])*outward*length
    return flux/area


def t098_face_audit():
    g = np.array([0.7, -1.1, 0.4])
    intercept = 0.23
    records = []
    for s in product((-1,1), repeat=3):
        V = face_vertices(s)
        O = face_center(s)
        for i,j,k in ((0,1,2),(1,2,0),(2,0,1)):
            c1,c2,pplus = V[i],V[j],V[k]
            edge = c2-c1
            u = edge/np.linalg.norm(edge)
            midpoint = (c1+c2)/2.0
            normal = np.cross(V[1]-V[0], V[2]-V[0])
            normal /= np.linalg.norm(normal)
            perp = np.cross(normal,u)
            height = float(np.dot(pplus-midpoint,perp))
            if height < 0:
                perp = -perp; height = -height
            pminus = midpoint-height*perp
            bplus = (c1+c2+pplus)/3.0
            bminus = (c1+c2+pminus)/3.0
            expected_sep = A/np.sqrt(3.0)*perp
            f = V @ g + intercept
            tangent_g = g - normal*np.dot(normal,g)
            boundary_g = boundary_mean_gradient(V, f)
            records.append({
                "face": s, "edge": (i,j),
                "positive_centroid_error": float(np.linalg.norm(bplus-O)),
                "paired_centroid_separation_error": float(np.linalg.norm((bplus-bminus)-expected_sep)),
                "mean_gradient_error": float(np.linalg.norm(boundary_g-tangent_g)),
                "edge_length_error": float(abs(np.linalg.norm(edge)-A)),
            })
    assert len(records) == 24
    return records


def octahedral_tilt(g, tau):
    g = np.asarray(g, float)
    kappa = tau*R/3.0
    c = (R/3.0)*np.tanh(kappa*g)
    diag = (R**2/9.0)*(1.0/np.cosh(kappa*g)**2)
    return c, np.diag(diag)


def direct_tilt(g, tau):
    signs = np.array(list(product((-1,1), repeat=3)), float)
    points = (R/3.0)*signs
    phi = points @ np.asarray(g,float)
    w = np.exp(tau*phi - np.max(tau*phi))
    p = w/w.sum()
    c = p @ points
    d = points-c
    Sigma = (d.T*p) @ d
    return c, Sigma


def similarity_scale_fit(X0, X1, tol=1e-12):
    X0=np.asarray(X0,float); X1=np.asarray(X1,float)
    if X0.shape != X1.shape or X0.ndim != 2 or X0.shape[1] != 3:
        raise ValueError("X0 and X1 must have the same (N,3) shape")
    d0=[]; d1=[]
    for i,j in combinations(range(len(X0)),2):
        a=np.linalg.norm(X0[i]-X0[j]); b=np.linalg.norm(X1[i]-X1[j])
        if a > tol:
            d0.append(a); d1.append(b)
    a=np.asarray(d0); b=np.asarray(d1)
    lam=float(a@b/(a@a))
    residual=b-lam*a
    return {
        "scale": lam,
        "rms_relative": float(np.sqrt(np.mean(residual**2))/max(lam*np.sqrt(np.mean(a**2)),tol)),
        "max_relative": float(np.max(np.abs(residual)/np.maximum(lam*a,tol))),
    }


def audit():
    edges = kiper_edge_audit()
    cardan = cardan_and_hexagon_audit()
    t098 = t098_face_audit()
    g = np.array([0.7,-1.1,0.4])
    tilt_records=[]
    for tau in (-0.8, 0.0, 0.6, 1.2):
        c1,S1=octahedral_tilt(g,tau)
        c2,S2=direct_tilt(g,tau)
        derivative=(octahedral_tilt(g,tau+1e-6)[0]-octahedral_tilt(g,tau-1e-6)[0])/(2e-6)
        tilt_records.append({
            "tau":tau,
            "centroid_error":float(np.linalg.norm(c1-c2)),
            "covariance_error":float(np.linalg.norm(S1-S2)),
            "response_error":float(np.linalg.norm(S1@g-derivative)),
        })
    base=np.array([[1.,0,0],[-1,0,0],[0,1,0],[0,-1,0],[0,0,1],[0,0,-1]])
    th=0.37
    Q=np.array([[np.cos(th),-np.sin(th),0],[np.sin(th),np.cos(th),0],[0,0,1]])
    transformed=2.4*(base@Q.T)+np.array([3.,-2.,1.])
    positive=similarity_scale_fit(base,transformed)
    anisotropic=similarity_scale_fit(base,base@np.diag([2.0,1.0,0.7]))
    return {
        "audit":"T170_EXTENDED_JITTERBUG_BARYCENTRIC_GRADIENT",
        "reference":{"a_mm":A,"r_mm":float(R),"inradius_mm":float(R/np.sqrt(6.0)),"face_count":8,"edge_count":12},
        "kiper_edge_symmetry":{"count":len(edges),"max_reflection_residual":max(x["reflection_residual"] for x in edges),
                               "max_edge_fix_residual":max(x["edge_fixed_residual"] for x in edges),
                               "max_equal_radius_residual":max(x["equal_radius_residual"] for x in edges)},
        "cardan_hexagon":{"face_count":len(cardan),"max_radius_error":max(x["max_radius_error"] for x in cardan),
                          "max_side_error":max(x["max_hex_side_error"] for x in cardan),
                          "max_planarity_error":max(x["max_planarity_error"] for x in cardan)},
        "t098":{"face_edge_pairs":len(t098),"max_positive_centroid_error":max(x["positive_centroid_error"] for x in t098),
                "max_centroid_separation_error":max(x["paired_centroid_separation_error"] for x in t098),
                "max_mean_gradient_error":max(x["mean_gradient_error"] for x in t098)},
        "exponential_tilt":{"samples":tilt_records,"max_centroid_error":max(x["centroid_error"] for x in tilt_records),
                            "max_covariance_error":max(x["covariance_error"] for x in tilt_records),
                            "max_response_error":max(x["response_error"] for x in tilt_records)},
        "similarity_test":{"positive_control":positive,"anisotropic_negative_control":anisotropic},
        "epistemic_status":"EXACT_REFERENCE_GEOMETRY_AND_MOMENT_IDENTITIES; FINITE_BRANCH_HOMOTHETY_OPEN"
    }


if __name__ == "__main__":
    result=audit()
    print(json.dumps(result,indent=2))
    if (result["kiper_edge_symmetry"]["max_reflection_residual"] > TOL or
        result["kiper_edge_symmetry"]["max_edge_fix_residual"] > TOL or
        result["kiper_edge_symmetry"]["max_equal_radius_residual"] > TOL or
        result["cardan_hexagon"]["max_radius_error"] > TOL or
        result["cardan_hexagon"]["max_side_error"] > TOL or
        result["t098"]["max_centroid_separation_error"] > TOL or
        result["t098"]["max_mean_gradient_error"] > TOL or
        result["exponential_tilt"]["max_centroid_error"] > TOL or
        result["exponential_tilt"]["max_covariance_error"] > TOL or
        result["similarity_test"]["positive_control"]["max_relative"] > TOL or
        result["similarity_test"]["anisotropic_negative_control"]["max_relative"] < 1e-3):
        raise SystemExit("T170 audit failed")
