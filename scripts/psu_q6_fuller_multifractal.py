#!/usr/bin/env python3
"""PSU-Q6-Fuller symbolic multifractal and discrete Cartan audit.

Dependency: numpy only.
Run:
  python scripts/psu_q6_fuller_multifractal.py
  python scripts/psu_q6_fuller_multifractal.py --spectrum
"""
from __future__ import annotations

import argparse
import math
import numpy as np

PHI = (1.0 + math.sqrt(5.0)) / 2.0
A = np.array([
    [-1.0 / PHI, 1.0 / PHI, PHI**2],
    [-PHI**2, 1.0 / PHI, -1.0 / PHI],
    [PHI**2, 1.0 / PHI, 1.0 / PHI],
], dtype=float)
T = np.array([1.0, -1.0, -PHI])
GAMMA = math.sqrt(5.0 / (16.0 + 8.0 * PHI))
DELTA = math.sqrt(5.0 / 8.0)
G = np.diag([GAMMA, GAMMA, DELTA])
PARENT_DIAMETER = 4.0
KAPPA = 1.0

# Six cuboctahedral/Vector-Equilibrium edge axes.
M = np.array([
    [1, 1, 0], [1, -1, 0], [1, 0, 1],
    [1, 0, -1], [0, 1, 1], [0, 1, -1],
], dtype=float) / math.sqrt(2.0)


def bits3(k: int) -> tuple[int, int, int]:
    return ((k >> 2) & 1, (k >> 1) & 1, k & 1)


def base_vectors() -> np.ndarray:
    return np.array([G @ (T + A @ np.array(bits3(b), dtype=float))
                     for b in range(8)])


def full_states(p: np.ndarray) -> np.ndarray:
    return np.array([
        np.array([(-1.0)**x for x in bits3(s)]) * p[b]
        for b in range(8) for s in range(8)
    ])


def build_edges(p: np.ndarray):
    """Directed edges (v,w,L,family,j,axis,orientation_sign)."""
    edges = []
    for b in range(8):
        for s in range(8):
            v = 8*b+s
            for j in range(3):
                bit = 1 << (2-j)
                lb = float(np.linalg.norm(G @ A[:, j]))
                lf = float(2.0*abs(p[b,j]))
                bsign = 1 if (b & bit) == 0 else -1
                ssign = 1 if (s & bit) == 0 else -1
                edges.append((v, 8*(b ^ bit)+s, lb, "base", j, j, bsign))
                edges.append((v, 8*b+(s ^ bit), lf, "fibre", j, j+3, ssign))
    return edges


def transition_probabilities(edges):
    by_source = {v: [] for v in range(64)}
    for e in edges:
        by_source[e[0]].append(e)
    probabilities = {}
    conductance_sums = np.zeros(64)
    for v, row in by_source.items():
        c = np.array([1.0/e[2] for e in row])
        conductance_sums[v] = c.sum()
        for e, prob in zip(row, c/c.sum()):
            probabilities[(e[0], e[1])] = float(prob)
    return probabilities, conductance_sums


def transfer_matrix(q, tau, edges, probabilities):
    matrix = np.zeros((64,64), dtype=float)
    for v,w,L,*_ in edges:
        r = L/PARENT_DIAMETER
        matrix[v,w] += probabilities[(v,w)]**q * r**(-tau)
    return matrix


def rho(matrix):
    return float(np.max(np.abs(np.linalg.eigvals(matrix))))


def tau_of_q(q, edges, probabilities):
    f = lambda tau: rho(transfer_matrix(q,tau,edges,probabilities))-1.0
    lo, hi = -100.0, 100.0
    flo, fhi = f(lo), f(hi)
    if not (flo < 0.0 < fhi):
        raise RuntimeError(f"pressure root not bracketed for q={q}: {flo}, {fhi}")
    for _ in range(100):
        mid = 0.5*(lo+hi)
        if f(mid) > 0.0: hi = mid
        else: lo = mid
    return 0.5*(lo+hi)


def cross_matrix(a):
    return np.array([[0,-a[2],a[1]],[a[2],0,-a[0]],[-a[1],a[0],0]])


def edge_lookup(edges):
    return {(e[0],e[1]):e for e in edges}


def connection(edge, lookup):
    e = lookup[edge]
    L, axis = e[2], e[5]
    r = L/PARENT_DIAMETER
    theta = KAPPA*math.log(r)*e[6]
    K = cross_matrix(M[axis])
    return np.eye(3) + math.sin(theta)*K + (1.0-math.cos(theta))*(K@K)


def coframe(edge, lookup):
    e = lookup[edge]
    return e[6]*e[2]*M[e[5]]


def cartan_face_audit(edges):
    """Audit each of the 240 positively based Q6 square faces once."""
    lookup = edge_lookup(edges)
    curvatures, torsions = [], []
    for v in range(64):
        for i in range(6):
            bi = 1 << (5-i)
            if v & bi:
                continue
            vi = v ^ bi
            for j in range(i+1,6):
                bj = 1 << (5-j)
                if v & bj:
                    continue
                vj, vij = v ^ bj, vi ^ bj
                Oi = connection((v,vi),lookup)
                Oj = connection((v,vj),lookup)
                O_j_i = connection((vi,vij),lookup)
                O_i_j = connection((vj,vij),lookup)
                # Path maps source frame to opposite corner.
                path_ij = O_j_i @ Oi
                path_ji = O_i_j @ Oj
                # Holonomy based at v: inverse(path_ji) followed by path_ij.
                H = np.linalg.inv(path_ji) @ path_ij
                curvatures.append(float(np.linalg.norm(H-np.eye(3))))
                # Compare the two coframe path displacements in the source frame.
                d_ij = coframe((v,vi),lookup) + np.linalg.inv(Oi) @ coframe((vi,vij),lookup)
                d_ji = coframe((v,vj),lookup) + np.linalg.inv(Oj) @ coframe((vj,vij),lookup)
                torsions.append(float(np.linalg.norm(d_ij-d_ji)))
    return np.array(curvatures), np.array(torsions)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--spectrum", action="store_true")
    parser.add_argument("--calibrate-dimension", choices=("3", "4"),
                        help="choose parent diameter so symbolic support dimension is 3 or 4")
    args = parser.parse_args()

    global PARENT_DIAMETER
    p = base_vectors()
    x = full_states(p)
    edges = build_edges(p)
    if args.calibrate_dimension:
        target = int(args.calibrate_dimension)
        def calibration(log_scale):
            scale = math.exp(log_scale)
            mat = np.zeros((64,64), dtype=float)
            for e in edges:
                mat[e[0],e[1]] = (e[2]/scale)**target
            return rho(mat)-1.0
        lower = math.log(max(e[2] for e in edges)) + 1e-10
        lo, hi = lower, math.log(100.0)
        if not (calibration(lo) > 0.0 > calibration(hi)):
            raise RuntimeError("ambient-dimension calibration root is not bracketed")
        for _ in range(100):
            mid = 0.5*(lo+hi)
            if calibration(mid) > 0.0: lo = mid
            else: hi = mid
        PARENT_DIAMETER = math.exp(0.5*(lo+hi))
    probs, C = transition_probabilities(edges)

    assert len(x)==64 and len({tuple(np.round(z,12)) for z in x})==64
    assert len(edges)==384
    assert len(edges)//2==192
    assert math.comb(6,2)*2**4==240
    assert 192-64+1==129

    covariance = x.T@x/64
    np.testing.assert_allclose(covariance,1.25*np.eye(3),atol=1e-12)
    np.testing.assert_allclose(covariance/5,.25*np.eye(3),atol=1e-12)

    base_lengths=sorted({round(e[2],6) for e in edges if e[3]=="base"})
    fibre_lengths=sorted({round(e[2],6) for e in edges if e[3]=="fibre"})
    assert len(base_lengths)==3 and len(fibre_lengths)==10
    assert len(set(base_lengths+fibre_lengths))==13
    row_sums=np.zeros(64)
    for (v,_w),prob in probs.items(): row_sums[v]+=prob
    np.testing.assert_allclose(row_sums,np.ones(64),atol=1e-14)

    # Fuller tight frame and weighted isotropy repair:
    # conductance c_e=1/L_e; use c_e*L_e=1 as the frame weight.
    np.testing.assert_allclose(M.T@M,2*np.eye(3),atol=1e-14)
    frame_defects=[]
    raw_conductance_defects=[]
    for v in range(64):
        Gframe=np.zeros((3,3)); Graw=np.zeros((3,3))
        for e in edges:
            if e[0]!=v: continue
            dyad=np.outer(M[e[5]],M[e[5]])
            Gframe += (1.0/e[2])*e[2]*dyad
            Graw += (1.0/e[2])*dyad
        frame_defects.append(np.linalg.norm(Gframe-2*np.eye(3)))
        lam=np.trace(Graw)/3
        raw_conductance_defects.append(np.linalg.norm(Graw-lam*np.eye(3))/np.linalg.norm(Graw))
    assert max(frame_defects)<1e-12

    # Reversible stationary distribution pi_v proportional to total conductance.
    pi=C/C.sum()
    h=0.0; chi=0.0
    for e in edges:
        v,w,L=e[0],e[1],e[2]
        prob=probs[(v,w)]
        h += pi[v]*prob*(-math.log(prob))
        chi += pi[v]*prob*(-math.log(L/PARENT_DIAMETER))
    D1=h/chi
    derivative=(tau_of_q(1+1e-4,edges,probs)-tau_of_q(1-1e-4,edges,probs))/(2e-4)
    np.testing.assert_allclose(D1,derivative,rtol=2e-6,atol=2e-7)

    curv,tors=cartan_face_audit(edges)
    assert len(curv)==len(tors)==240
    assert np.min(curv)>1e-8
    assert np.min(tors)>1e-8

    print(f"phi={PHI:.15f}")
    print(f"parent_diameter={PARENT_DIAMETER:.12f}")
    print("base vectors:")
    for b,z in enumerate(p): print(f" {b:03b}: "+" ".join(f"{u:.9f}" for u in z))
    print("base lengths:",base_lengths)
    print("fibre lengths:",fibre_lengths)
    print("covariance diagonal:",np.diag(covariance))
    print("Q6: V=64 E=192 square_faces=240 graph_cycle_rank=129")
    print(f"rho(M(1,0))={rho(transfer_matrix(1,0,edges,probs)):.12f}")
    print(f"stationary_entropy_h={h:.12f}")
    print(f"scale_lyapunov_chi={chi:.12f}")
    print(f"information_dimension_D1={D1:.12f}")
    print(f"support_dimension_D0={-tau_of_q(0,edges,probs):.12f}")
    print(f"Fuller_frame_max_abs_defect={max(frame_defects):.3e}")
    print(f"raw_conductance_frame_relative_defect_max={max(raw_conductance_defects):.12f}")
    print(f"Cartan_face_curvature_norm_min_mean_max={curv.min():.12f},{curv.mean():.12f},{curv.max():.12f}")
    print(f"Cartan_face_torsion_norm_min_mean_max={tors.min():.12f},{tors.mean():.12f},{tors.max():.12f}")
    if args.spectrum:
        print("q,tau(q),alpha(q),f(alpha(q))")
        for q in (-1.0,0.0,0.5,1.0,1.5,2.0,3.0):
            tq=tau_of_q(q,edges,probs)
            eps=1e-4
            alpha=(tau_of_q(q+eps,edges,probs)-tau_of_q(q-eps,edges,probs))/(2*eps)
            f=q*alpha-tq
            print(f"{q:.1f},{tq:.12f},{alpha:.12f},{f:.12f}")


if __name__=="__main__":
    main()
