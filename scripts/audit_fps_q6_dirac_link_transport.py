#!/usr/bin/env python3
"""Numerical FPS-derived Lorentz-spin transport on the two Q6 trigram factors.

A declared sampling convention embeds each T factor as the eight octant
directions of a spherical section r=3M of the FPS Kerr-Schild geometry.
The first factor uses the +a PSU chart; the second uses the -a Anti-Twin
chart pulled back by (theta,phi)->(pi-theta,-phi).  Edge links are path-
ordered products of the 4D Dirac spin connection along shortest spherical
arcs. This is a NUMERIC benchmark for this explicit embedding, not a unique
or embedding-independent Q6 operator.
"""
import json
import math
from pathlib import Path
import numpy as np
from scipy.special import erf
from scipy.linalg import expm

ETA = np.diag([-1.0, 1.0, 1.0, 1.0])
SIGMA = (
    np.array([[0, 1], [1, 0]], dtype=complex),
    np.array([[0, -1j], [1j, 0]], dtype=complex),
    np.array([[1, 0], [0, -1]], dtype=complex),
)
I2 = np.eye(2, dtype=complex)
GAMMA = (
    np.block([[np.zeros((2,2)), I2], [-I2, np.zeros((2,2))]]),
    np.block([[np.zeros((2,2)), SIGMA[0]], [SIGMA[0], np.zeros((2,2))]]),
    np.block([[np.zeros((2,2)), SIGMA[1]], [SIGMA[1], np.zeros((2,2))]]),
    np.block([[np.zeros((2,2)), SIGMA[2]], [SIGMA[2], np.zeros((2,2))]]),
)
GAMMA_AB = tuple(tuple((GAMMA[a]@GAMMA[b]-GAMMA[b]@GAMMA[a])/2
                       for b in range(4)) for a in range(4))


def fps_coframe(x, M=1.0, a=0.7, ell=1.0/3.0):
    t, r, y, phi = x
    sigma, dr, dy = r*r+y*y, r*r+a*a, a*a-y*y
    if r <= abs(y) or abs(y) >= abs(a):
        raise ValueError("point outside selected FPS exterior chart")
    mu = M/ell
    zeta = (r+1j*y)/(2*ell)
    Phi = float(mu*np.real(erf(zeta)/zeta))
    eb = np.diag([1.0, math.sqrt(sigma/dr), math.sqrt(sigma/dy),
                  math.sqrt(dr*dy)/a])
    eb_inv = np.diag([1.0, math.sqrt(dr/sigma), math.sqrt(dy/sigma),
                      a/math.sqrt(dr*dy)])
    l = np.array([-1.0, sigma/dr, 0.0, -dy/a])
    l_up = ETA @ eb_inv.T @ l
    E = eb + 0.5*Phi*np.outer(l_up, l)
    return E, np.linalg.inv(E)


def metric(x, a):
    E, _ = fps_coframe(x, a=a)
    return E.T @ ETA @ E


def metric_derivatives(x, a, h=2e-5):
    dg = [np.zeros((4,4)) for _ in range(4)]
    for mu in (1,2):
        xp, xm = list(x), list(x)
        xp[mu] += h
        xm[mu] -= h
        dg[mu] = (metric(xp,a)-metric(xm,a))/(2*h)
    return dg


def spin_connection_coordinate(x, a):
    E, e = fps_coframe(x, a=a)
    g = E.T @ ETA @ E
    gi = np.linalg.inv(g)
    dg = metric_derivatives(x,a)
    christ = np.zeros((4,4,4))
    for nu in range(4):
        for mu in range(4):
            for lam in range(4):
                christ[nu,mu,lam] = 0.5*sum(
                    gi[nu,rho]*(dg[mu][rho,lam]+dg[lam][rho,mu]
                                -dg[rho][mu,lam]) for rho in range(4))
    de = [np.zeros((4,4)) for _ in range(4)]
    h=2e-5
    for mu in (1,2):
        xp,xm=list(x),list(x)
        xp[mu]+=h; xm[mu]-=h
        de[mu]=(fps_coframe(xp,a=a)[1]-fps_coframe(xm,a=a)[1])/(2*h)
    omega = []
    for mu in range(4):
        om=np.zeros((4,4))
        for A in range(4):
            for B in range(4):
                om[A,B]=sum(E[A,nu]*(de[mu][nu,B]+sum(
                    christ[nu,mu,lam]*e[lam,B] for lam in range(4)))
                    for nu in range(4))
        omega.append(om)
    spin = []
    for mu in range(4):
        A=np.zeros((4,4),dtype=complex)
        for aa in range(4):
            for bb in range(4):
                omega_lower=ETA[aa,aa]*omega[mu][aa,bb]
                A += 0.25*omega_lower*GAMMA_AB[aa][bb]
        spin.append(A)
    return spin


def slerp(u,v,q):
    angle=math.acos(float(np.clip(np.dot(u,v),-1,1)))
    return (math.sin((1-q)*angle)*u+math.sin(q*angle)*v)/math.sin(angle)


def octant(bits):
    return np.array([1.0 if b else -1.0 for b in bits])/math.sqrt(3.0)


def edge_transporter(bits3, coordinate, cap, steps=16):
    target=list(bits3); target[coordinate]^=1
    u,v=octant(bits3),octant(tuple(target))
    # PSU: (theta,phi). Anti-Twin: theta->pi-theta, phi->-phi, a->-a.
    a=0.7 if cap==0 else -0.7
    U=np.eye(4,dtype=complex)
    qs=(np.arange(steps)+0.5)/steps
    previous=None
    for q in qs:
        z=slerp(u,v,float(q))
        theta=math.acos(float(np.clip(z[2],-1,1)))
        phi=math.atan2(float(z[1]),float(z[0]))
        if cap==1:
            theta=math.pi-theta
            phi=-phi
        y=a*math.cos(theta)
        x=np.array([0.0,3.0,y,phi])
        spin=spin_connection_coordinate(x,a)
        # Coordinate increment from local midpoint path derivative.
        dq=1e-5
        q0=max(0.0,float(q)-dq); q1=min(1.0,float(q)+dq)
        z0=slerp(u,v,q0); z1=slerp(u,v,q1)
        th0=math.acos(float(np.clip(z0[2],-1,1)))
        th1=math.acos(float(np.clip(z1[2],-1,1)))
        ph0=math.atan2(float(z0[1]),float(z0[0]))
        ph1=math.atan2(float(z1[1]),float(z1[0]))
        if cap==1:
            th0,th1=math.pi-th0,math.pi-th1
            ph0,ph1=-ph0,-ph1
        dx=np.array([0.0,0.0,a*(math.cos(th1)-math.cos(th0)),
                     (ph1-ph0+math.pi)%(2*math.pi)-math.pi])
        A=sum(spin[mu]*dx[mu]*steps/(q1-q0) for mu in range(4))
        U=expm(-A/steps)@U
    return U


def bits6(index):
    return tuple((index>>k)&1 for k in range(6))


def edge_links():
    links={}
    for cap in (0,1):
        for index3 in range(8):
            b=tuple((index3>>k)&1 for k in range(3))
            for k in range(3):
                if b[k]==0:
                    U=edge_transporter(b,k,cap)
                    low=index3
                    high=index3|(1<<k)
                    links[(cap,low,high)]=U
    return links


def link_for_edge(index,k,links):
    b=bits6(index)
    factor=k//3
    local=sum(b[factor*3+j]<<j for j in range(3))
    if b[k]==0:
        return links[(factor,local,local|(1<<(k%3)))]
    return np.linalg.inv(links[(factor,local^(1<<(k%3)),local)])


def build_audit():
    links=edge_links()
    edges=[]
    for v in range(64):
        b=bits6(v)
        for k in range(6):
            if b[k]==0:
                w=v|(1<<k)
                edges.append((v,w,k,link_for_edge(v,k,links)))
    L=np.zeros((256,256),dtype=complex)
    reverse_error=0.0
    for v,w,k,U in edges:
        sv=slice(4*v,4*v+4); sw=slice(4*w,4*w+4)
        L[sv,sv]+=np.eye(4)
        L[sw,sw]+=U.conj().T@U
        L[sv,sw]-=U
        L[sw,sv]-=U.conj().T
        reverse_error=max(reverse_error,float(np.linalg.norm(
            np.linalg.inv(U)@U-np.eye(4))))
    square=[]
    for i in range(6):
        for j in range(i+1,6):
            for v in range(64):
                b=bits6(v)
                if b[i] or b[j]: continue
                v1=v|(1<<i); v2=v1|(1<<j); v3=v|(1<<j)
                U01=link_for_edge(v,i,links)
                U12=link_for_edge(v1,j,links)
                U23=link_for_edge(v3,i,links)
                U30=link_for_edge(v,j,links)
                H=U01@U12@np.linalg.inv(U23)@np.linalg.inv(U30)
                square.append(float(np.linalg.norm(H-np.eye(4))))
    herm=float(np.linalg.norm(L-L.conj().T))
    eig=np.linalg.eigvalsh((L+L.conj().T)/2)
    return {
        "metric":"FPS GF1 Kerr-Schild, M=1, a=0.7, ell=1/3, r=3M",
        "cap_identification":"PSU +a; Anti-Twin -a with (theta,phi)->(pi-theta,-phi)",
        "edge_embedding":"shortest great-circle arcs between trigram octants on r=3M angular sections",
        "spinor_representation":"4-component Dirac spinor in Spin(1,3)",
        "configuration_vertices":64,"Q6_edges":len(edges),"Q6_square_faces":len(square),
        "spinor_fibre_dimension":4,"lifted_dimension_complex":256,
        "unique_cap_links":len(links),
        "max_reverse_inverse_residual":reverse_error,
        "max_square_holonomy_distance_from_identity":max(square),
        "min_square_holonomy_distance_from_identity":min(square),
        "nontrivial_square_holonomies":sum(x>1e-8 for x in square),
        "covariant_energy_matrix_hermiticity_residual":herm,
        "covariant_energy_matrix_min_eigenvalue":float(eig[0]),
        "covariant_energy_matrix_max_eigenvalue":float(eig[-1]),
        "positive_semidefinite_within_tolerance":bool(eig[0]>-1e-8),
        "status":"NUMERIC benchmark conditional on the stated embedding, finite-difference connection, and path discretization; not an exact solution of the nonlocal field equations.",
        "square_holonomy_distances":square,
        "spectrum":eig.tolist()
    }


if __name__=="__main__":
    result=build_audit()
    out=Path("research/data/FPS_Q6_DIRAC_LINK_TRANSPORT_2026-12-13.json")
    out.parent.mkdir(parents=True,exist_ok=True)
    out.write_text(json.dumps(result,indent=2)+"\n",encoding="utf-8")
    print(json.dumps({k:v for k,v in result.items()
                      if k not in ("square_holonomy_distances","spectrum")},indent=2))
