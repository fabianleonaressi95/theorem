"""Explicit graph-winding operator for projected Q6/Aquarius AC."""
from __future__ import annotations
import numpy as np
from audits.aquarius_q6_em_bridge import D0,D1,E,V
from audits.aquarius_q6_geometric_inductance import q6_projected_edge_segments,q6_geometric_inductance_matrix,q6_wire_resistance_from_geometry
from audits.q6_projected_face_flux import project_q6_square_faces,q6_face_flux_linkages
from audits.aquarius_rotating_field_flux import rotating_three_phase_field_phasor
from audits.q6_boundary_operators import q6_three_cell_boundary_operator

def q6_winding_current_operator(winding_paths):
    """Build W (n_coils x 192) from closed ordered vertex-index cycles."""
    paths=list(winding_paths)
    if not paths: raise ValueError("at least one winding path is required")
    edge_lookup={}
    for k,(u,v,_axis) in enumerate(E):
        edge_lookup[(int(u),int(v))]=(k,1)
        edge_lookup[(int(v),int(u))]=(k,-1)
    W=np.zeros((len(paths),len(E)),dtype=float)
    for c,path in enumerate(paths):
        vertices=[int(v) for v in path]
        if len(vertices)<4 or len(set(vertices))!=len(vertices):
            raise ValueError(f"winding {c} must contain at least four distinct vertices")
        if any(v<0 or v>=len(V) for v in vertices):
            raise ValueError(f"winding {c} contains a vertex index outside Q6")
        used=set()
        for u,v in zip(vertices,vertices[1:]+vertices[:1]):
            item=edge_lookup.get((u,v))
            if item is None: raise ValueError(f"winding {c} uses non-edge ({u},{v})")
            edge,sign=item
            if edge in used: raise ValueError(f"winding {c} traverses an edge more than once")
            used.add(edge); W[c,edge]+=sign
    if np.linalg.matrix_rank(W)!=len(paths):
        raise ValueError("winding paths must define linearly independent current cycles")
    if np.max(np.abs(D0.T@W.T))!=0:
        raise RuntimeError("constructed winding operator violates KCL")
    return W

def q6_winding_spanning_face_chains(winding_operator, *, tolerance=1e-10):
    """Find face-chain rows S with boundary D1.T @ S[c] = W[c]."""
    W=np.asarray(winding_operator,dtype=float)
    if W.ndim!=2 or W.shape[1]!=D0.shape[0] or not np.all(np.isfinite(W)):
        raise ValueError("winding_operator must be finite with 192 edge columns")
    if W.shape[0]==0 or np.linalg.matrix_rank(W)!=W.shape[0]:
        raise ValueError("winding_operator must contain independent non-empty cycles")
    B2=D1.T.astype(float); chains=[]
    for row in W:
        chain,*_=np.linalg.lstsq(B2,row,rcond=None)
        error=float(np.max(np.abs(B2@chain-row)))
        if error>tolerance: raise ValueError(f"winding is not a Q6 face boundary (residual {error:.3e})")
        chains.append(chain)
    return np.asarray(chains)

def solve_q6_winding_network(winding_paths,projection,magnetic_field_phasor,omega,*,
    wire_radius,resistivity,scale=1.0,origin=None,turns=1,quadrature_order=10):
    """Solve explicitly supplied Q6 graph windings with geometry-derived R,L."""
    W=q6_winding_current_operator(winding_paths); ncoil=W.shape[0]
    nturn=np.asarray(turns)
    if nturn.ndim==0: nturn=np.full(ncoil,int(nturn))
    if nturn.shape!=(ncoil,) or np.any(nturn<1) or np.any(nturn!=np.floor(nturn)):
        raise ValueError("turns must be a positive integer or one per winding")
    nturn=nturn.astype(float); W_eff=nturn[:,None]*W
    segments=q6_projected_edge_segments(projection,scale=scale,origin=origin)
    R=q6_wire_resistance_from_geometry(segments,resistivity=resistivity,wire_radius=wire_radius)
    L=q6_geometric_inductance_matrix(segments,wire_radius=wire_radius,quadrature_order=quadrature_order)
    projected=project_q6_square_faces(projection,scale=scale,origin=origin)
    flux_faces=q6_face_flux_linkages(projected,magnetic_field_phasor,turns=1)
    # A spanning 2-chain is not unique. Require the closed 3-cell relations
    # to carry zero flux, so changing S by a closed cubical 2-chain cannot
    # change the coil flux linkage.
    d3=q6_three_cell_boundary_operator()["D3"]
    compatibility=d3.T@flux_faces
    flux_scale=max(float(np.max(np.abs(flux_faces))),np.finfo(float).tiny)
    compatibility_rel=float(np.max(np.abs(compatibility)))/flux_scale
    if compatibility_rel>1e-10:
        raise ValueError(f"face flux violates cubical 3-cell compatibility ({compatibility_rel:.3e})")
    S=q6_winding_spanning_face_chains(W)
    coil_flux=nturn*(S@flux_faces)
    omega=float(omega)
    if not np.isfinite(omega) or omega<0: raise ValueError("omega must be finite and non-negative")
    Zedge=np.diag(R)+1j*omega*L
    Zcoil=W_eff@Zedge@W_eff.T
    emf=-1j*omega*coil_flux
    currents=np.linalg.solve(Zcoil,emf)
    edge_currents=W_eff.T@currents; voltage=Zedge@edge_currents
    kcl=D0.T@edge_currents; kvl=W_eff@voltage-emf
    psource=.5*float(np.real(np.vdot(currents,emf)))
    pjoule=.5*float(np.real(np.vdot(edge_currents,np.diag(R)@edge_currents)))
    return {"winding_current_operator":W_eff,"winding_spanning_face_chains":S,
        "coil_flux_linkages":coil_flux,"coil_emf":emf,"coil_currents":currents,
        "edge_currents":edge_currents,"edge_resistance_ohm":R,"edge_inductance_h":L,
        "coil_impedance":Zcoil,"kcl_max_residual":float(np.max(np.abs(kcl))),
        "kvl_max_residual":float(np.max(np.abs(kvl))),"source_average_power":psource,
        "joule_average_power":pjoule,"power_balance_abs_error":abs(psource-pjoule),
        "winding_count":ncoil,"turns_per_winding":nturn,
        "face_flux_3cell_compatibility_rel_residual":compatibility_rel,
        "scope":"explicit graph-edge winding paths; projected straight-edge conductor approximation; not a hardware winding layout"}

def solve_rotating_field_q6_winding_network(winding_paths,projection,phase_peak_tesla,omega,*,
    wire_radius,resistivity,scale=1.0,origin=None,turns=1,phase=0.0,quadrature_order=10):
    """Three-phase rotating-field wrapper for explicit Q6 graph windings."""
    field=rotating_three_phase_field_phasor(phase_peak_tesla,phase=phase)
    result=solve_q6_winding_network(winding_paths,projection,field,omega,
        wire_radius=wire_radius,resistivity=resistivity,scale=scale,origin=origin,
        turns=turns,quadrature_order=quadrature_order)
    result["magnetic_field_phasor"]=field; result["phase_peak_tesla"]=float(phase_peak_tesla)
    return result
