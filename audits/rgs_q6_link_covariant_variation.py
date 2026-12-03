"""Link-covariant Q6 differential, plaquette curvature obstruction and exact link variation.

The construction uses independent SL(2,C) edge transports. No metric-compatible
or Levi-Civita connection is imposed. All matrix identities are finite exact
group formulas evaluated with floating-point test representatives.
"""
from __future__ import annotations
from audits import rgs_q6_link_cartan_feec as q

def add(A,B): return q.madd(A,B)
def sub(A,B): return q.msub(A,B)
def scale(a,A): return q.mscale(a,A)
def adjoint(G,X): return q.mm(q.mm(G,X),q.inv(G))

def covariant_edge_difference(u,v,section,links=q.LINKS):
    """(D_A phi)_uv = Ad(U_uv) phi_v - phi_u, based at u."""
    return sub(adjoint(q.link(u,v,links),section[v]),section[u])

def face_covariant_defect(face,section,links=q.LINKS):
    """Holonomy obstruction (D_A^2 phi)_f = Ad(H_f)phi_base - phi_base."""
    H=q.face_holonomy(face,links)
    return sub(adjoint(H,section[face[0]]),section[face[0]])

def face_holonomy_left_log_derivative(face,key,generator,links=q.LINKS):
    """Return delta H H^-1 for U_key(t)=exp(tX)U_key, exactly by insertion.

    key is the canonical oriented edge. Both forward and reverse face
    traversals are handled. For H=P U Q the insertion is Ad_P X;
    for H=P U^-1 Q it is -Ad_(P U^-1) X.
    """
    u0,v0=key
    P=q.I2
    result=((0j,0j),(0j,0j))
    hits=0
    for n in range(4):
        u,v=face[n],face[(n+1)%4]
        a,b,_=q.edge_key(u,v)
        if (a,b)==key:
            hits+=1
            if (u,v)==key:
                Y=adjoint(P,generator)
            else:
                Pinv=q.mm(P,q.inv(q.link(u,v,links)))
                Y=scale(-1,adjoint(Pinv,generator))
            result=add(result,Y)
        P=q.mm(P,q.link(u,v,links))
    if hits!=1:
        raise ValueError("the selected canonical edge must occur exactly once in the face")
    return result

def section_covariance_error(face,section,links,gauge):
    U2=q.gauge_transform_links(links,gauge)
    phi2={v:adjoint(gauge[v],x) for v,x in section.items()}
    for n in range(4):
        u,v=face[n],face[(n+1)%4]
        lhs=covariant_edge_difference(u,v,phi2,U2)
        rhs=adjoint(gauge[u],covariant_edge_difference(u,v,section,links))
        if q.err(lhs,rhs)>2e-8: return q.err(lhs,rhs)
    before=face_covariant_defect(face,section,links)
    after=face_covariant_defect(face,phi2,U2)
    expected=adjoint(gauge[face[0]],before)
    return q.err(after,expected)

def audit():
    edges=q.q6_edges(); faces=q.q6_faces()
    section={v:((0.001*(v+1),0.0002j),(-0.0002j,-0.001*(v+1)))
             for v in range(64)}
    gauge={v:q.mm(q.boost(v%3,0.001*((v%5)+1)),
                  q.rotation((v+1)%3,0.001*((v%7)+1))) for v in range(64)}
    max_gauge=max(section_covariance_error(f,section,q.LINKS,gauge) for f in faces)
    nonzero=max(q.err(face_covariant_defect(f,section),((0j,0j),(0j,0j))) for f in faces)
    # Test the exact insertion derivative on a face and its four edge occurrences.
    face=faces[17]
    basis=q.lorentz_sl2_basis()
    max_derivative_error=0.0
    for n in range(4):
        u,v=face[n],face[(n+1)%4]
        key=q.edge_key(u,v)[:2]
        X=basis[n+1]
        Y=face_holonomy_left_log_derivative(face,key,X)
        h=2e-7
        plus=q.perturb_link_values(q.LINKS,key,X,h)
        minus=q.perturb_link_values(q.LINKS,key,X,-h)
        Hp=q.face_holonomy(face,plus); Hm=q.face_holonomy(face,minus)
        H0=q.face_holonomy(face)
        dH=q.mscale(1/(2*h),q.msub(Hp,Hm))
        numerical=q.mm(dH,q.inv(H0))
        max_derivative_error=max(max_derivative_error,q.err(Y,numerical))
    return {
      "q6_edges":len(edges),"q6_faces":len(faces),
      "link_covariant_vertex_to_edge_differential":True,
      "plaquette_curvature_obstruction_nonzero":nonzero>1e-10,
      "gauge_covariance_max_error":max_gauge,
      "exact_left_link_insertion_vs_central_difference_max_error":max_derivative_error,
      "derivative_trivialization":"delta(H) H^{-1}, left-trivialized link U(t)=exp(tX)U",
      "levi_civita_imposed":False,
      "full_action_link_euler_lagrange_derived":False,
    }

if __name__=="__main__":
    for k,v in audit().items(): print(f"{k}: {v}")
