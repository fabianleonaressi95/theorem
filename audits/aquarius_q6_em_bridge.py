"""Discrete Q6 bridge for Aquarius A6-A8: Kirchhoff, Whitney wedge and SU(2).

The code is a finite cubical algebra audit, not a physical derivation of QED.
Conventions: D0 is edges x vertices, D1 is faces x edges;
boundary maps are B1=D0.T and B2=D1.T.
"""
from __future__ import annotations
import itertools
import numpy as np

N=6

def q6_complex():
    vertices=list(itertools.product((0,1), repeat=N))
    vid={v:i for i,v in enumerate(vertices)}
    edges=[]; eid={}
    for v in vertices:
        for d in range(N):
            if v[d]==0:
                w=list(v); w[d]=1; w=tuple(w)
                a,b=vid[v],vid[w]
                eid[(a,b)]=len(edges); edges.append((a,b,d))
    faces=[]
    for i,j in itertools.combinations(range(N),2):
        for v in vertices:
            if v[i] or v[j]: continue
            v1=list(v); v1[i]=1; v1=tuple(v1)
            v2=list(v1); v2[j]=1; v2=tuple(v2)
            v3=list(v); v3[j]=1; v3=tuple(v3)
            faces.append((vid[v],vid[v1],vid[v2],vid[v3]))
    D0=np.zeros((len(edges),len(vertices)),dtype=np.int64)
    for e,(a,b,_d) in enumerate(edges): D0[e,a],D0[e,b]=-1,1
    D1=np.zeros((len(faces),len(edges)),dtype=np.int64)
    for f,cyc in enumerate(faces):
        for a,b in zip(cyc,cyc[1:]+cyc[:1]):
            key=(a,b) if a<b else (b,a)
            D1[f,eid[key]] += 1 if a<b else -1
    return vertices,edges,faces,D0,D1

V,E,F,D0,D1=q6_complex()
B1=D0.T
B2=D1.T

def coboundary0(values):
    return D0 @ np.asarray(values)

def cubical_whitney_wedge(a,b):
    """Integrate Whitney-interpolated a wedge b over each oriented square.

    For face (v00,v10,v11,v01), the tensor-product Whitney integral is
    1/4[(a_bottom+a_top)(b_left+b_right)
       -(a_left+a_right)(b_bottom+b_top)].
    """
    a=np.asarray(a); b=np.asarray(b); out=[]
    edge_index={(u,v):k for k,(u,v,_d) in enumerate(E)}
    for v00,v10,v11,v01 in F:
        ab=a[edge_index[(v00,v10)]]
        ar=a[edge_index[(v10,v11)]]
        at=a[edge_index[(v01,v11)]]
        al=a[edge_index[(v00,v01)]]
        bb=b[edge_index[(v00,v10)]]
        br=b[edge_index[(v10,v11)]]
        bt=b[edge_index[(v01,v11)]]
        bl=b[edge_index[(v00,v01)]]
        out.append(0.25*((ab+at)*(bl+br)-(al+ar)*(bb+bt)))
    return np.asarray(out)

def face_curl_of_edge_cochain(a):
    return D1 @ np.asarray(a)

def su2_matrix(q):
    """Unit quaternion (a,b,c,d) -> SU(2) matrix."""
    a,b,c,d=map(float,q)
    return np.array([[a+1j*b,c+1j*d],[-c+1j*d,a-1j*b]],dtype=complex)

def qmul(p,q):
    a,b,c,d=p; e,f,g,h=q
    return (a*e-b*f-c*g-d*h,
            a*f+b*e+c*h-d*g,
            a*g-b*h+c*e+d*f,
            a*h+b*g-c*f+d*e)

def mm(A,B): return A@B

def audit():
    assert (len(V),len(E),len(F))==(64,192,240)
    assert np.array_equal(D1@D0,np.zeros((240,64),dtype=np.int64))
    # A6: constant susceptibility times a scalar gradient has zero face circulation.
    rng=np.random.default_rng(20261203)
    phi=rng.normal(size=64)
    dphi=coboundary0(phi)
    a6=float(np.max(np.abs(face_curl_of_edge_cochain(2.5*dphi))))
    # A7: Whitney wedge reproduces the exact oriented Jacobian on every square
    # for affine vertex fields chi=sum c_i x_i and phi=sum p_i x_i.
    c=np.array([0.3,-0.7,1.1,0.2,-0.4,0.9])
    p=np.array([-0.8,0.5,0.6,-1.2,0.1,0.4])
    chi=np.array([np.dot(c,np.array(v)) for v in V])
    pot=np.array([np.dot(p,np.array(v)) for v in V])
    wedge=cubical_whitney_wedge(coboundary0(chi),coboundary0(pot))
    expected=[]
    for _v00,_v10,_v11,_v01 in F:
        # Face orientations follow increasing coordinate pair.
        x00=np.asarray(vertices[_v00]); x10=np.asarray(vertices[_v10]); x01=np.asarray(vertices[_v01])
        i=int(np.flatnonzero(x00!=x10)[0])
        j=int(np.flatnonzero(x00!=x01)[0])
        expected.append(c[i]*p[j]-c[j]*p[i])
    a7=float(np.max(np.abs(wedge-np.asarray(expected))))
    # A8: every face-generated edge current is divergence-free (Kirchhoff).
    flux=rng.normal(size=240)
    current=B2@flux
    a8=float(np.max(np.abs(B1@current)))
    # Quaternion/SU(2): unit norm, unitarity, determinant, and product law.
    q=np.array([0.5,0.5,0.5,0.5])
    r=np.array([0.5,-0.5,0.5,-0.5])
    U,W=su2_matrix(q),su2_matrix(r)
    qerr=float(np.linalg.norm(su2_matrix(qmul(q,r))-U@W))
    unit=float(max(np.linalg.norm(U.conj().T@U-np.eye(2)),
                   abs(np.linalg.det(U)-1)))
    return {
        "q6_counts":(len(V),len(E),len(F)),
        "D1_D0_exact_zero":True,
        "A6_constant_chi_face_circulation_max":a6,
        "A7_whitney_wedge_affine_jacobian_max_error":a7,
        "A8_face_flux_current_divergence_max":a8,
        "quaternion_SU2_product_max_error":qerr,
        "SU2_unitarity_determinant_max_error":unit,
        "scope":"finite cubical identities; no continuum limit, Maxwell action, Dirac field or QED derived"
    }

if __name__=="__main__":
    for k,v in audit().items(): print(f"{k}: {v}")
