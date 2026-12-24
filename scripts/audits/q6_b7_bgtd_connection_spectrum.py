#!/usr/bin/env python3
"""Compute BGTD discrete Levi-Civita connection on the embedded heptagonal bipyramid.

Embedding: regular unit heptagon in z=0, apices (0,0,+1) and (0,0,-1).
Dual points: barycentres of triangles.
Implements the BGTD supplemental Algorithm 2 and Eq. (10) offset.
Outputs 21 oriented connection angles and the spectrum of the associated
SO(2)-twisted degree-one sheaf Laplacian.

Dependencies: numpy only.
"""
import json
import math
import numpy as np

N = 7
Q = [1., 6., 11., 8., 11., 6., 1.]
QA = QB = 3.
TAU = 2.0 * math.pi
J = np.array([[0., -1.], [1., 0.]])

# Vertex indices A=0, B=1, v_i=2+i.
verts = {0: np.array([0., 0., 1.]), 1: np.array([0., 0., -1.])}
for i in range(N):
    t = TAU * i / N
    verts[2+i] = np.array([math.cos(t), math.sin(t), 0.])

# Oriented outward faces; U_i=[A,v_i,v_{i+1}], L_i=[B,v_{i+1},v_i].
faces = []
for i in range(N):
    j = (i+1) % N
    faces.append((0, 2+i, 2+j))
for i in range(N):
    j = (i+1) % N
    faces.append((1, 2+j, 2+i))

def norm(x):
    return float(np.linalg.norm(x))

def corner_angle(a, b):
    c = np.dot(a, b) / (norm(a)*norm(b))
    return math.acos(max(-1., min(1., float(c))))

def face_frame(face):
    p0, p1, p2 = (verts[k] for k in face)
    ex = (p1-p0) / norm(p1-p0)
    normal = np.cross(p1-p0, p2-p0)
    normal /= norm(normal)
    ey = np.cross(normal, ex)
    return ex, ey

frames = {f: face_frame(f) for f in faces}
# Vertex angle sums Phi and defects K on the closed triangulated sphere.
Phi = {v: 0. for v in verts}
for f in faces:
    for s in range(3):
        v, a, b = f[s], f[(s+1)%3], f[(s+2)%3]
        Phi[v] += corner_angle(verts[a]-verts[v], verts[b]-verts[v])
K = {v: TAU-Phi[v] for v in verts}

# Enumerate primal edges in the same order as T386.3.
edges = []
for i in range(N):
    edges.append((2+i, 2+(i+1)%N, "e", i))
for i in range(N):
    edges.append((0, 2+i, "a", i))
for i in range(N):
    edges.append((1, 2+i, "b", i))

def oriented_boundary(face):
    return [(face[s], face[(s+1)%3]) for s in range(3)]

def planar_triangle_point(pu, pv, pw_len_u, pw_len_v, sign):
    L = norm(pv-pu)
    x = (pw_len_u**2 + L**2 - pw_len_v**2)/(2*L)
    y2 = max(0., pw_len_u**2-x*x)
    return np.array([x, sign*math.sqrt(y2)])

# For each edge get left face (boundary u->v) and right face (v->u),
# then unfold the two incident triangles into a common plane.
records = []
dual_area_at_vertex = {v: 0. for v in verts}
for u, v, typ, idx in edges:
    left = right = None
    for f in faces:
        bd = oriented_boundary(f)
        if (u, v) in bd:
            left = f
        if (v, u) in bd:
            right = f
    if left is None or right is None:
        raise RuntimeError(f"edge {(u,v)} does not have two oriented incident faces")
    k = next(x for x in left if x not in (u,v))
    ell = next(x for x in right if x not in (u,v))
    pu3, pv3 = verts[u], verts[v]
    L = norm(pv3-pu3)
    pk = planar_triangle_point(np.zeros(2), np.array([L,0.]),
        norm(verts[k]-pu3), norm(verts[k]-pv3), +1.)
    pl = planar_triangle_point(np.zeros(2), np.array([L,0.]),
        norm(verts[ell]-pu3), norm(verts[ell]-pv3), -1.)
    pu = np.zeros(2); pv = np.array([L,0.])
    cL = (pu+pv+pk)/3.
    cR = (pu+pv+pl)/3.
    viL, viR = cL-pu, cR-pu
    vjL, vjR = cL-pv, cR-pv
    cross_i = float(viR[0]*viL[1]-viR[1]*viL[0])
    cross_j = float(vjL[0]*vjR[1]-vjL[1]*vjR[0])
    Aui = 0.5*abs(cross_i)
    Avj = 0.5*abs(cross_j)
    phi_u = math.atan2(abs(cross_i), float(np.dot(viL,viR)))
    phi_v = math.atan2(abs(cross_j), float(np.dot(vjL,vjR)))
    dual_area_at_vertex[u] += Aui
    dual_area_at_vertex[v] += Avj

    # BGTD Algorithm 2: hinge connection in the chosen oriented face frames.
    exL, eyL = frames[left]
    exR, eyR = frames[right]
    dL = verts[v]-verts[u]
    dR = verts[u]-verts[v]
    zL = complex(float(np.dot(dL,exL)), float(np.dot(dL,eyL)))
    zR = complex(float(np.dot(dR,exR)), float(np.dot(dR,eyR)))
    eta = math.atan2((-zL/zR).imag, (-zL/zR).real)

    records.append(dict(u=u,v=v,typ=typ,idx=idx,left=left,right=right,
        Aui=Aui,Avj=Avj,phi_u=phi_u,phi_v=phi_v,eta=eta))

# BGTD Eq. (10): alpha^LC = eta + lambda, with barycentric dual.
alpha = []
for r in records:
    u,v = r["u"],r["v"]
    denom = r["Aui"]+r["Avj"]
    lam = (
        (r["Aui"]/dual_area_at_vertex[u])*K[u]
        -(r["Avj"]/dual_area_at_vertex[v])*K[v]
        -r["phi_u"]*K[u]/Phi[u]
        +r["phi_v"]*K[v]/Phi[v]
    )/denom
    r["lambda"] = lam
    r["alpha_lc"] = r["eta"]+lam
    alpha.append(r["alpha_lc"])

# Assemble the associated rank-two sheaf differentials.
# Edge frame = left-face frame. BGTD alpha maps right-frame coordinates
# to left-frame coordinates; hence edge->right-face restriction uses R(-alpha).
def rot(a):
    c,s = math.cos(a),math.sin(a)
    return np.array([[c,-s],[s,c]])

I = np.eye(2)
# Face adjacency carries the same BGTD connection used on edge->face maps.
# BGTD alpha maps right-face coordinates to left-face coordinates.
face_adj = {f: [] for f in faces}
for r, a in zip(records, alpha):
    L, R = r["left"], r["right"]
    face_adj[R].append((L, rot(a)))
    face_adj[L].append((R, rot(-a)))

def vertex_reference_face(v):
    return next(f for f in faces if v in f)

def transport_between_faces(v, source, target):
    """Parallel transport in the dual star of v, source-frame -> target-frame."""
    if source == target:
        return I.copy()
    queue = [source]
    parent = {source: None}
    step = {}
    for cur in queue:
        for nxt, T in face_adj[cur]:
            if v not in nxt or nxt in parent:
                continue
            parent[nxt] = cur
            step[nxt] = T
            queue.append(nxt)
    if target not in parent:
        raise RuntimeError(f"no dual-star path at vertex {v}")
    path = []
    cur = target
    while cur != source:
        path.append((cur, step[cur]))
        cur = parent[cur]
    P = I.copy()
    for _, T in reversed(path):
        P = T @ P
    return P

# A vertex stalk is framed by its canonical first incident face.
# An edge stalk is framed by its left face. D0 therefore includes the
# BGTD parallel transport along the vertex dual star to that left face.
D0 = np.zeros((42,18))
D1 = np.zeros((28,42))
qv = {0: QA, 1: QB}
qv.update({2+i: Q[i] for i in range(N)})
for edge_id, r in enumerate(records):
    u,v = r["u"],r["v"]
    left = r["left"]
    fu = vertex_reference_face(u)
    fv = vertex_reference_face(v)
    Pu = transport_between_faces(u, fu, left)
    Pv = transport_between_faces(v, fv, left)
    rr = slice(2*edge_id,2*edge_id+2)
    D0[rr,2*u:2*u+2] += -qv[v]*Pu
    D0[rr,2*v:2*v+2] += qv[u]*Pv

# Edge angle indexing: e_i= i, a_i=7+i, b_i=14+i.
# U_i: e_i and a_i plus incidence; a_i's other incidence U_{i-1}.
# L_i: -e_i and -b_i; b_i's plus incidence is L_{i-1}.
for i in range(N):
    j=(i+1)%N
    U=i; L=7+i
    Re=rot(-alpha[i])
    D1[2*U:2*U+2,2*i:2*i+2] += 3*I
    D1[2*L:2*L+2,2*i:2*i+2] += -3*Re

    Ra=rot(-alpha[7+i])
    D1[2*U:2*U+2,14+2*i:16+2*i] += Q[j]*I
    prev=(i-1)%N
    D1[2*prev:2*prev+2,14+2*i:16+2*i] += -Q[prev]*Ra

    Rb=rot(-alpha[14+i])
    # b_i has positive boundary incidence in L_{i-1}, negative in L_i.
    D1[2*(7+prev):2*(7+prev)+2,28+2*i:30+2*i] += Q[prev]*I
    D1[2*L:2*L+2,28+2*i:30+2*i] += -Q[j]*Rb

Delta1 = D0@D0.T + D1.T@D1
Delta1 = 0.5*(Delta1+Delta1.T)
eigs = np.linalg.eigvalsh(Delta1)
obstruction = np.linalg.norm(D1@D0)

# Flat-limit sanity check, with the same incidence convention.
def flat_chain_residual():
    # In the zero-angle case the weighted incidence matrices must compose to 0.
    D1flat = D1.copy()
    # Rebuild D1 with all transports identity by replacing rotated blocks.
    Z = np.zeros_like(D1)
    for i in range(N):
        j=(i+1)%N; U=i; L=7+i; prev=(i-1)%N
        Z[2*U:2*U+2,2*i:2*i+2] += 3*I
        Z[2*L:2*L+2,2*i:2*i+2] += -3*I
        Z[2*U:2*U+2,14+2*i:16+2*i] += Q[j]*I
        Z[2*prev:2*prev+2,14+2*i:16+2*i] += -Q[prev]*I
        Z[2*(7+prev):2*(7+prev)+2,28+2*i:30+2*i] += Q[prev]*I
        Z[2*L:2*L+2,28+2*i:30+2*i] += -Q[j]*I
    D0flat = np.zeros((42,18))
    for i in range(N):
        j=(i+1)%N
        D0flat[2*i:2*i+2,2*(2+i):2*(2+i)+2] += -Q[j]*I
        D0flat[2*i:2*i+2,2*(2+j):2*(2+j)+2] += Q[i]*I
        D0flat[14+2*i:16+2*i,0:2] += -Q[i]*I
        D0flat[14+2*i:16+2*i,2*(2+i):2*(2+i)+2] += QA*I
        D0flat[28+2*i:30+2*i,2:4] += -Q[i]*I
        D0flat[28+2*i:30+2*i,2*(2+i):2*(2+i)+2] += QB*I
    return np.linalg.norm(Z@D0flat)

out = {
    "embedding": "unit regular heptagon, apices z=+1 and z=-1",
    "dual": "barycentric face centroids",
    "edge_order": [f"e{i}" for i in range(7)] + [f"a{i}" for i in range(7)] + [f"b{i}" for i in range(7)],
    "angles_radians": [float(x) for x in alpha],
    "angles_degrees": [float(x*180/math.pi) for x in alpha],
    "edge_records": [{
        "edge": f'{r["typ"]}{r["idx"]}', "hinge_eta": r["eta"],
        "BGTD_offset_lambda": r["lambda"], "alpha_LC": r["alpha_lc"]
    } for r in records],
    "flat_chain_residual": flat_chain_residual(),
    "curved_covariant_obstruction_frobenius": float(obstruction),
    "laplacian_min_eigenvalue": float(eigs[0]),
    "laplacian_max_eigenvalue": float(eigs[-1]),
    "laplacian_kernel_dimension_tol_1e-9": int(np.sum(eigs < 1e-9)),
    "laplacian_eigenvalues": [float(x) for x in eigs],
    "gauss_bonnet_total_defect": float(sum(K.values())),
    "vertex_angle_defects": {str(v): float(K[v]) for v in K},
}
assert D0.shape == (42,18) and D1.shape == (28,42)
assert out["flat_chain_residual"] < 1e-9
assert np.min(eigs) > -1e-8
assert abs(sum(K.values())-4*math.pi) < 1e-8
print(json.dumps(out, indent=2, sort_keys=True))
