"""Geometry-derived Q6 edge inductance and DC wire resistance."""
from __future__ import annotations
import numpy as np
from numpy.polynomial.legendre import leggauss
from audits.aquarius_q6_em_bridge import E, V
MU0 = 4.0e-7 * np.pi

def q6_projected_edge_segments(projection, *, scale=1.0, origin=None):
    """Return oriented Q6 edge segments with shape (192,2,3), in metres."""
    p=np.asarray(projection,dtype=float)
    if p.shape!=(3,6) or not np.all(np.isfinite(p)): raise ValueError("projection must be a finite 3x6 matrix")
    scale=float(scale)
    if not np.isfinite(scale) or scale<=0: raise ValueError("scale must be finite and positive")
    o=np.zeros(3) if origin is None else np.asarray(origin,dtype=float)
    if o.shape!=(3,) or not np.all(np.isfinite(o)): raise ValueError("origin must be a finite 3-vector")
    xyz=scale*(np.asarray(V,dtype=float)@p.T)+o
    segments=xyz[np.asarray(E,dtype=int)[:,:2]]
    lengths=np.linalg.norm(segments[:,1]-segments[:,0],axis=1)
    if np.any(lengths<=1e-14*scale):
        raise ValueError(f"projection collapses Q6 edges {np.flatnonzero(lengths<=1e-14*scale).tolist()}")
    return segments

def q6_geometric_inductance_matrix(edge_segments, *, wire_radius, quadrature_order=12, mu0=MU0):
    """Softened-filament Neumann double integral, in henries."""
    seg=np.asarray(edge_segments,dtype=float)
    if seg.ndim!=3 or seg.shape[1:]!=(2,3) or not np.all(np.isfinite(seg)):
        raise ValueError("edge_segments must be finite with shape (n,2,3)")
    radius,mu0=float(wire_radius),float(mu0)
    if not np.isfinite(radius) or radius<=0: raise ValueError("wire_radius must be finite and positive")
    if not np.isfinite(mu0) or mu0<=0: raise ValueError("mu0 must be finite and positive")
    if isinstance(quadrature_order,bool) or int(quadrature_order)!=quadrature_order or quadrature_order<2:
        raise ValueError("quadrature_order must be an integer >= 2")
    delta=seg[:,1]-seg[:,0]
    if np.any(np.linalg.norm(delta,axis=1)<=0): raise ValueError("all edge segments must have positive length")
    nodes,weights=leggauss(int(quadrature_order)); u,w=.5*(nodes+1),.5*weights
    points=seg[:,0,None,:]+delta[:,None,:]*u[None,:,None]
    prefactor,n=mu0/(4*np.pi),len(seg)
    inductance=np.empty((n,n),dtype=float)
    for a in range(n):
        for b in range(a,n):
            diff=points[a,:,None,:]-points[b,None,:,:]
            kernel=1/np.sqrt(np.einsum("ijk,ijk->ij",diff,diff)+radius**2)
            integral=np.einsum("i,ij,j->",w,kernel,w)
            value=prefactor*float(np.dot(delta[a],delta[b]))*integral
            inductance[a,b]=inductance[b,a]=value
    return inductance

def q6_wire_resistance_from_geometry(edge_segments, *, resistivity, wire_radius):
    """Uniform-wire DC resistance rho*length/(pi*a^2), in ohms."""
    seg=np.asarray(edge_segments,dtype=float)
    if seg.ndim!=3 or seg.shape[1:]!=(2,3) or not np.all(np.isfinite(seg)):
        raise ValueError("edge_segments must be finite with shape (n,2,3)")
    rho,radius=float(resistivity),float(wire_radius)
    if not np.isfinite(rho) or rho<=0: raise ValueError("resistivity must be finite and positive")
    if not np.isfinite(radius) or radius<=0: raise ValueError("wire_radius must be finite and positive")
    lengths=np.linalg.norm(seg[:,1]-seg[:,0],axis=1)
    if np.any(lengths<=0): raise ValueError("all edge segments must have positive length")
    return rho*lengths/(np.pi*radius**2)

def solve_rotating_field_q6_ac_from_geometry(projection, phase_peak_tesla, omega, *,
    wire_radius, resistivity, scale=1.0, origin=None, turns=1, phase=0.0,
    quadrature_order=12, face_indices=None):
    """Solve rotating-field/Q6/Aquarius AC with geometry-derived R and L.

    Straight projected graph edges are idealized conductors. Crossings, joints,
    return paths, insulation, skin/proximity effects and an actual winding
    topology are not inferred.
    """
    from audits.aquarius_q6_projected_ac import solve_rotating_field_q6_ac
    segments=q6_projected_edge_segments(projection,scale=scale,origin=origin)
    resistance=q6_wire_resistance_from_geometry(segments,resistivity=resistivity,wire_radius=wire_radius)
    inductance=q6_geometric_inductance_matrix(segments,wire_radius=wire_radius,quadrature_order=quadrature_order)
    result=solve_rotating_field_q6_ac(projection,phase_peak_tesla,omega,resistance,inductance,
        scale=scale,origin=origin,turns=turns,phase=phase,face_indices=face_indices)
    result.update({
        "edge_segments_m":segments,"edge_resistance_ohm":resistance,"edge_inductance_h":inductance,
        "inductance_min_eigenvalue_h":float(np.linalg.eigvalsh(inductance).min()),
        "wire_radius_m":float(wire_radius),"resistivity_ohm_m":float(resistivity),
        "inductance_model":"softened-filament Neumann double integral",
        "resistance_model":"uniform-wire DC rho*length/(pi*a^2)",
        "geometry_scope":"straight projected Q6 graph edges; no physical winding, return-path, crossing, contact, skin or proximity model"})
    return result
