"""T097 extraction from externally measured, calibrated binocular landmarks.

Input is JSON containing two 3x4 camera projection matrices, reference 3-D
material landmarks, paired image observations, and panel boundary/centre IDs.
No synthetic camera, correspondence, or unobserved landmark is fabricated.
"""
from __future__ import annotations
import json
import numpy as np


def _finite_array(value, shape, name):
    a=np.asarray(value,dtype=float)
    if a.shape!=shape or not np.isfinite(a).all():
        raise ValueError(f"{name} must be finite with shape {shape}")
    return a


def _triangulate_dlt(uv_left,uv_right,P_left,P_right):
    rows=[]
    for uv,P in ((uv_left,P_left),(uv_right,P_right)):
        rows.extend([uv[0]*P[2]-P[0],uv[1]*P[2]-P[1]])
    A=np.asarray(rows,dtype=float)
    _,s,vt=np.linalg.svd(A)
    if s[-2] <= 1e-12*s[0]:
        raise ValueError("stereo rays are degenerate or nearly parallel")
    h=vt[-1]
    if abs(h[3])<1e-12:
        raise ValueError("triangulated point lies at infinity")
    return h[:3]/h[3]


def _project(P,X):
    h=P@np.r_[X,1.]
    if h[2]<=1e-12:
        raise ValueError("landmark projects behind a camera")
    return h[:2]/h[2]


def _unit(x):
    n=float(np.linalg.norm(x))
    if n<=1e-12: raise ValueError("degenerate panel chart")
    return np.asarray(x,dtype=float)/n


def _panel_chart(reference, boundary):
    p=np.asarray([reference[x] for x in boundary])
    e1=_unit(p[1]-p[0])
    normal=_unit(np.cross(p[1]-p[0],p[2]-p[0]))
    e2=_unit(np.cross(normal,e1))
    return p.mean(axis=0),np.column_stack((e1,e2))


def _triangle_gradient(x2,y3):
    dx=(x2[1:]-x2[0]).T
    if abs(float(np.linalg.det(dx)))<1e-12:
        raise ValueError("degenerate reference triangle")
    return (y3[1:]-y3[0]).T@np.linalg.inv(dx)


def extract_measured_t097(data):
    """Return triangulated material points, F=G+D, and dual D integrals."""
    if data.get("schema_version")!="soccerball-binocular-landmarks-v1":
        raise ValueError("unsupported schema_version")
    cameras=data["camera_projection_matrices"]
    PL=_finite_array(cameras["left"],(3,4),"left projection matrix")
    PR=_finite_array(cameras["right"],(3,4),"right projection matrix")
    reference={k:_finite_array(v,(3,),f"reference_landmarks[{k}]")
               for k,v in data["reference_landmarks"].items()}
    observations=data["observations"]
    if set(reference)!=set(observations):
        raise ValueError("every reference landmark must have exactly one paired observation")
    current={}; reprojection={}
    for key in sorted(reference):
        obs=observations[key]
        ul=_finite_array(obs["left"],(2,),f"{key}.left")
        ur=_finite_array(obs["right"],(2,),f"{key}.right")
        X=_triangulate_dlt(ul,ur,PL,PR)
        el=float(np.linalg.norm(_project(PL,X)-ul))
        er=float(np.linalg.norm(_project(PR,X)-ur))
        current[key]=X
        reprojection[key]={"left_px":el,"right_px":er,
                           "max_px":max(el,er)}
    panels=data["panels"]
    if not panels: raise ValueError("panels cannot be empty")
    triangles=[]; tri_panel=[]; tri_F=[]; tri_D=[]; tri_chart=[]
    panel_records=[]; edge_to_tri={}
    for pid,panel in enumerate(panels):
        boundary=panel["boundary_landmark_ids"]
        centre=panel["centre_landmark_id"]
        if len(boundary)<3 or centre not in reference or any(x not in reference for x in boundary):
            raise ValueError(f"panel {pid} has missing/insufficient landmarks")
        origin,E=_panel_chart(reference,boundary)
        ids=[centre]+boundary
        panel_tri=[]; panel_F=[]; panel_area=[]
        for k,a in enumerate(boundary):
            b=boundary[(k+1)%len(boundary)]
            tri=(centre,a,b)
            Xref=np.asarray([reference[x] for x in tri])
            Y=np.asarray([current[x] for x in tri])
            x2=(Xref-origin)@E
            F=_triangle_gradient(x2,Y)
            area=.5*abs(float(np.linalg.det((x2[1:]-x2[0]).T)))
            if area<=1e-12: raise ValueError(f"panel {pid} has degenerate fan triangle")
            tid=len(triangles)
            triangles.append(tri); tri_panel.append(pid)
            panel_tri.append(tid); panel_F.append(F); panel_area.append(area)
            tri_F.append(F); tri_chart.append((origin,E))
            for u,v in ((centre,a),(a,b),(b,centre)):
                edge=tuple(sorted((u,v)))
                edge_to_tri.setdefault(edge,[]).append(tid)
        w=np.asarray(panel_area)
        G=np.average(np.asarray(panel_F),axis=0,weights=w)
        theta_matrix=E.T@G
        u,_,vt=np.linalg.svd(theta_matrix)
        R=u@vt
        if np.linalg.det(R)<0:
            u[:,-1]*=-1; R=u@vt
        theta=float(np.arctan2(R[1,0]-R[0,1],R[0,0]+R[1,1]))
        panel_records.append({"panel_id":pid,"G":G.tolist(),
          "polar_angle_rad":theta,"reference_area":float(w.sum()),
          "area_weighted_residual_rms":float(np.sqrt(np.average(
             np.sum((np.asarray(panel_F)-G)**2,axis=(1,2)),weights=w)))})
        for tid,F in zip(panel_tri,panel_F): tri_D.append(F-G)
    dual_integrals={}; dual_records=[]
    for edge,adj in sorted(edge_to_tri.items()):
        if len(adj)!=2: continue
        f,g=sorted(adj); a,b=edge
        _,Ef=tri_chart[f]; _,Eg=tri_chart[g]
        mid=.5*(reference[a]+reference[b])
        cf=np.mean([reference[x] for x in triangles[f]],axis=0)
        cg=np.mean([reference[x] for x in triangles[g]],axis=0)
        integral=tri_D[f]@((mid-cf)@Ef)+tri_D[g]@((cg-mid)@Eg)
        # Keep the full 3-D line integral: no guessed tangent-frame identification.
        key=f"{f}:{g}"
        dual_integrals[key]=integral.tolist()
        dual_records.append({"dual_edge":[f,g],"primal_edge":list(edge),
          "integral_3d":integral.tolist(),"norm":float(np.linalg.norm(integral))})
    F=np.asarray(tri_F); D=np.asarray(tri_D)
    G=np.asarray([panel_records[p]["G"] for p in tri_panel])
    errors=np.asarray([v["max_px"] for v in reprojection.values()])
    return {
      "status":"NUMERIC_MEASURED_BINOCULAR_T097_EXTRACTION",
      "input_landmark_count":len(reference),
      "triangulated_landmark_count":len(current),
      "triangulated_landmarks_3d":{k:v.tolist() for k,v in current.items()},
      "stereo_reprojection":{"max_error_px":float(errors.max()),
        "rms_error_px":float(np.sqrt(np.mean(errors**2))),
        "per_landmark":reprojection},
      "decomposition":{"triangle_count":len(triangles),
        "panel_count":len(panels),"dual_edge_count":len(dual_integrals),
        "F_shape":list(F.shape),"D_shape":list(D.shape),
        "max_abs_F_minus_G_minus_D":float(np.max(np.abs(F-G-D))),
        "mismatch_frobenius_norm":float(np.linalg.norm(D))},
      "panels":panel_records,
      "dual_mismatch_integrals_3d":dual_integrals,
      "dual_edge_records":dual_records,
      "triangles_by_landmark_id": [list(t) for t in triangles],
      "triangles_by_panel":tri_panel,
      "epistemic_limits":[
        "Input observations and camera matrices must be independently calibrated and correctly corresponded.",
        "G is the declared area-weighted mean of the within-panel triangle gradients; it is a modelling convention.",
        "The exported dual integrals are 3-D vectors. Conversion to the T097/SE(2) target frame requires an explicitly supplied, validated frame convention.",
        "Stereo reconstruction uncertainty is summarized by reprojection residual only; no covariance propagation is claimed.",
        "No physical Frank/Burgers charge is certified by this numerical extraction alone."]}
    

def load_and_extract(path):
    with open(path,encoding="utf-8") as f: data=json.load(f)
    return extract_measured_t097(data)
