#!/usr/bin/env python3
"""Induce and test the Singer action on the 9 dual face stalks through D1."""
import json
import math
import subprocess
import sys
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parent.parent
GAUGE_AUDIT = ROOT / "scripts" / "audits" / "q6_b7_c7_gauge_intertwining_audit.py"
N = 7
TOL = 2e-8
TAU = 2.0 * math.pi

def rot(a):
    c, s = math.cos(a), math.sin(a)
    return np.array([[c, -s], [s, c]], dtype=float)

def edge_data():
    out = []
    for i in range(N):
        out.append((N+i, i, f"e{i}", i))
    for i in range(N):
        out.append(((i-1)%N, i, f"a{i}", N+i))
    for i in range(N):
        out.append((N+i, N+(i-1)%N, f"b{i}", 2*N+i))
    return out

def face_cycles():
    a = [((i-1)%N, i, N+i, +1) for i in list(range(1,N))+[0]]
    b = [(N+i, N+(i-1)%N, 2*N+i, +1) for i in [0]+list(range(N-1,0,-1))]
    out = [("A", 0, a), ("B", N, b)]
    for i in range(N):
        p = (i-1)%N
        cyc = [(p,i,N+i,+1), (i,N+i,i,-1),
               (N+i,N+p,2*N+i,+1), (N+p,p,p,+1)]
        out.append((f"v{i}", p, cyc))
    return out

def build_d1(angles, edges, faces):
    D = np.zeros((18,42))
    for fid, (name, base, cyc) in enumerate(faces):
        for tail, head, eid, sign in cyc:
            start = head if sign == 1 else tail
            current = start
            angle = 0.0
            steps = 0
            while current != base:
                candidates = [x for x in cyc if x[0] == current]
                if len(candidates) != 1:
                    raise RuntimeError(f"invalid boundary path {name} at {current}")
                _t, nxt, idx, direction = candidates[0]
                angle += direction * angles[idx]
                current = nxt
                steps += 1
                if steps > len(cyc):
                    raise RuntimeError(f"boundary path did not close: {name}")
            orientation = -1 if name in ("A","B") else 1
            D[2*fid:2*fid+2,2*eid:2*eid+2] += orientation*sign*rot(angle)
    return D

def main():
    data = json.loads(subprocess.check_output([sys.executable,str(GAUGE_AUDIT)],text=True))
    alpha = np.asarray(data["bgtd_edge_angles_radians"],dtype=float)
    fit = np.asarray(data["fit_edge_angles_radians"],dtype=float)
    phi_data = data["vertex_gauge_phases_radians"]
    phi = np.asarray([phi_data[f"U{i}"] for i in range(N)] +
                     [phi_data[f"L{i}"] for i in range(N)],dtype=float)
    edges, faces = edge_data(), face_cycles()
    assert len(edges)==21 and len(faces)==9
    Dfit = build_d1(fit,edges,faces)
    Dbgtd = build_d1(alpha,edges,faces)

    # C1 cyclic permutation: e_i,a_i,b_i -> e_(i+1),a_(i+1),b_(i+1).
    P1 = np.zeros((42,42))
    for eid, (_t,_h,name,idx) in enumerate(edges):
        if name[0]=="e": target=(idx+1)%N
        elif name[0]=="a": target=N+((idx-N+1)%N)
        else: target=2*N+((idx-2*N+1)%N)
        P1[2*target:2*target+2,2*eid:2*eid+2] = np.eye(2)

    # The induced C2 action exists precisely if P1 preserves ker(D1).
    # For full row rank D1, its unique candidate is D1 P1 D1^+.
    rank = int(np.linalg.matrix_rank(Dfit,tol=1e-9))
    pinv = np.linalg.pinv(Dfit,rcond=1e-11)
    P2 = Dfit @ P1 @ pinv
    intertwining_fit = float(np.linalg.norm(Dfit@P1-P2@Dfit))
    p2_order7 = float(np.linalg.norm(np.linalg.matrix_power(P2,7)-np.eye(18)))
    p2_orth = float(np.linalg.norm(P2.T@P2-np.eye(18)))

    # Locality expected from the cell action: A,B fixed and v_i -> v_(i+1).
    P2_local = np.zeros((18,18))
    face_target = [0,1]+[2+((i+1)%N) for i in range(N)]
    for f,t in enumerate(face_target):
        P2_local[2*t:2*t+2,2*f:2*f+2] = np.eye(2)
    locality_res = float(np.linalg.norm(P2-P2_local))
    block_norms = np.zeros((9,9))
    for i in range(9):
        for j in range(9):
            block_norms[i,j] = np.linalg.norm(P2[2*i:2*i+2,2*j:2*j+2])
    nonzero_blocks = int(np.sum(block_norms>1e-8))

    # Transport the induced action into BGTD frames using the already
    # audited vertex/edge/face gauge conventions.
    G1 = np.zeros((42,42))
    for eid,(_t,head,_name,_idx) in enumerate(edges):
        G1[2*eid:2*eid+2,2*eid:2*eid+2] = rot(phi[head])
    G2 = np.zeros((18,18))
    for fid,(_name,base,_cyc) in enumerate(faces):
        G2[2*fid:2*fid+2,2*fid:2*fid+2] = rot(phi[base])
    rho1 = G1@P1@G1.T
    rho2 = G2@P2@G2.T
    Dbgtd_from_gauge = G2@Dfit@G1.T
    gauge_d1_res = float(np.linalg.norm(Dbgtd-Dbgtd_from_gauge))
    intertwining_bgtd = float(np.linalg.norm(Dbgtd@rho1-rho2@Dbgtd))
    rho1_order = float(np.linalg.norm(np.linalg.matrix_power(rho1,7)-np.eye(42)))
    rho2_order = float(np.linalg.norm(np.linalg.matrix_power(rho2,7)-np.eye(18)))

    twist_rows=[]
    for m in range(7):
        R=rot(TAU*m/7)
        T1=np.kron(np.eye(21),R)
        T2=np.kron(np.eye(9),R)
        r1=T1@rho1
        r2=T2@rho2
        twist_rows.append({
            "m":m,
            "order7_edge_residual":float(np.linalg.norm(np.linalg.matrix_power(r1,7)-np.eye(42))),
            "order7_face_residual":float(np.linalg.norm(np.linalg.matrix_power(r2,7)-np.eye(18))),
            "D1_equivariance_residual":float(np.linalg.norm(Dbgtd@r1-r2@Dbgtd))
        })

    action_ok = max(intertwining_fit,p2_order7,intertwining_bgtd,rho1_order,rho2_order)<TOL
    output={
        "audit":"GEOM_NARESSI_08_BGTD_SINGER_DUAL_D1",
        "status":("NUMERIC_D1_EQUIVARIANCE_VERIFIED" if action_ok else ("NUMERIC_OBSTRUCTION_NO_FACE_MAP" if rank==18 and intertwining_fit>=TOL else "OPEN_D1_EQUIVARIANCE_DIAGNOSTIC")),
        "dimensions":{"D1_dual":[18,42],"dual_edges":21,"dual_faces":9},
        "rank_D1_fit":rank,
        "fit_D1_preserves_cyclic_kernel_residual":intertwining_fit,
        "linear_face_intertwiner_exists_for_fixed_edge_action":intertwining_fit<TOL,
        "least_squares_minimum_intertwining_residual":intertwining_fit,
        "induced_face_action_order7_residual":p2_order7,
        "induced_face_action_orthogonality_residual":p2_orth,
        "induced_face_action_vs_geometric_local_permutation_residual":locality_res,
        "nonzero_2x2_face_blocks":nonzero_blocks,
        "face_block_norm_matrix":block_norms.tolist(),
        "BGTD_D1_gauge_reconstruction_residual":gauge_d1_res,
        "BGTD_D1_equivariance_residual":intertwining_bgtd,
        "BGTD_action_order7_residuals":{"edges":rho1_order,"faces":rho2_order},
        "seven_character_twists":twist_rows,
        "interpretation":"The induced face operator is computed from D1_fit P1 D1_fit^+. Its order, orthogonality and locality are reported separately; an algebraic induced map is not automatically a local geometric action on face stalks."
    }
    print(json.dumps(output,indent=2,sort_keys=True))

if __name__=="__main__":
    main()
