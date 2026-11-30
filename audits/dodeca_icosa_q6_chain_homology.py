from __future__ import annotations

from dataclasses import dataclass
import numpy as np
from scipy import sparse


@dataclass
class ChainHomologyAuditResult:
    betti_h3: tuple[int, int, int]
    betti_q6: tuple[int, int, int]
    err_d1d2_h3: float
    err_d1d2_q6: float
    err_order3_h3: float
    err_order3_q6: float
    err_boundary_comm_h3: float
    err_boundary_comm_q6: float
    c3_inv_dims_h3: tuple[int, int, int]
    c3_inv_dims_q6: tuple[int, int, int]
    ker2_q6_c3_inv_dim: int
    err_chain_d1: float
    err_chain_d2: float
    err_equiv_c3: float
    deg_h0: float
    norm_h2_min_norm: float
    norm_h2_cycle_lifted: float
    err_cycle_closure: float
    err_c3_on_h2_cycle: float
    numerical_rank_tol: float
    numerical_intertwiner_null_dim: int
    common_eigenvalues_by_deg: dict[int, list[float]]
    rel_intertwine_l0: float
    rel_intertwine_l1: float
    rel_intertwine_l2: float
    rank_d3_q6: int
    c3_inv_image_d3_dim: int
    err_d2d3_q6: float
    err_order3_q6_3: float
    err_boundary_comm_q6_3: float
    modular_prime: int
    modular_rank_d1_q6: int
    modular_rank_d2_q6: int
    modular_rank_d3_q6: int
    modular_rank_d1_q6_c3_inv: int
    modular_rank_d2_q6_c3_inv: int
    modular_rank_d3_q6_c3_inv_image: int
    c3_orbit_basis_dims_q6: tuple[int, int, int, int]


def _rotation120(v):
    u = v / np.linalg.norm(v)
    K = np.array([[0., -u[2], u[1]], [u[2], 0., -u[0]], [-u[1], u[0], 0.]])
    t = 2 * np.pi / 3
    return np.eye(3) + np.sin(t) * K + (1 - np.cos(t)) * (K @ K)


def build_h3_complex_and_c3():
    p = (1 + np.sqrt(5.)) / 2
    V = np.array([
        [-1,-1,-1],[-1,-1,1],[-1,1,-1],[-1,1,1],
        [1,-1,-1],[1,-1,1],[1,1,-1],[1,1,1],
        [0,-1/p,-p],[0,-1/p,p],[0,1/p,-p],[0,1/p,p],
        [-1/p,-p,0],[-1/p,p,0],[1/p,-p,0],[1/p,p,0],
        [-p,0,-1/p],[-p,0,1/p],[p,0,-1/p],[p,0,1/p],
    ], dtype=float)
    D = np.linalg.norm(V[:,None,:] - V[None,:,:], axis=2)
    ell = np.min(D[D > 1e-9])
    E, adj = [], {i: [] for i in range(20)}
    for i in range(20):
        for j in range(i+1,20):
            if abs(D[i,j]-ell) < 1e-6:
                E.append((i,j)); adj[i].append(j); adj[j].append(i)
    faces, seen = [], set()
    for start in range(20):
        for nxt in adj[start]:
            def walk(path):
                x = path[-1]
                if len(path) == 5:
                    if start in adj[x]:
                        key = tuple(sorted(path))
                        if key not in seen:
                            seen.add(key); faces.append(path[:])
                    return
                for y in adj[x]:
                    if y not in path:
                        walk(path+[y])
            walk([start, nxt])
    F = []
    for face in faces:
        pts = V[face]
        if np.dot(np.cross(pts[1]-pts[0], pts[2]-pts[0]), pts.mean(axis=0)) < 0:
            face = list(reversed(face))
        F.append(face)
    if (len(E),len(F)) != (30,12):
        raise AssertionError(f"expected dodecahedron (30,12), got ({len(E)},{len(F)})")
    eid = {edge:i for i,(u,v) in enumerate(E) for edge in ((u,v),(v,u))}
    d1 = np.zeros((20,30)); d2 = np.zeros((30,12))
    for k,(u,v) in enumerate(E):
        d1[v,k] = 1; d1[u,k] = -1
    for j,face in enumerate(F):
        for k in range(5):
            u,v = face[k],face[(k+1)%5]
            q = eid[(u,v)]
            d2[q,j] += 1 if E[q] == (u,v) else -1
    R = _rotation120(V[0])
    lookup = {tuple(np.round(V[i],6)):i for i in range(20)}
    pv = [lookup[tuple(np.round((R@V.T)[:,i],6))] for i in range(20)]
    P0 = np.zeros((20,20))
    for i in range(20): P0[pv[i],i] = 1
    P1 = np.zeros((30,30))
    for k,(u,v) in enumerate(E):
        a,b = pv[u],pv[v]; q=eid[(a,b)]
        P1[q,k] = 1 if E[q] == (a,b) else -1
    fidx = {frozenset(f):i for i,f in enumerate(F)}
    P2 = np.zeros((12,12))
    for j,f in enumerate(F):
        mf=[pv[x] for x in f]; q=fidx[frozenset(mf)]
        same=any(mf == F[q][k:]+F[q][:k] for k in range(5))
        P2[q,j] = 1 if same else -1
    return d1,d2,P0,P1,P2,R


def build_q6_complex_and_c3(R):
    """Coordinate-axis C3 action; not an identification with icosahedral axes."""
    E=[]; eid={}
    for u in range(64):
        for b in range(6):
            v=u^(1<<b)
            if u<v:
                eid[(u,v)]=len(E); eid[(v,u)]=len(E); E.append((u,v))
    Q=[]
    for i in range(6):
        for j in range(i+1,6):
            fixed=[b for b in range(6) if b not in (i,j)]
            for mask in range(16):
                base=sum(((mask>>k)&1)<<b for k,b in enumerate(fixed))
                Q.append((base,base|(1<<i),base|(1<<i)|(1<<j),base|(1<<j)))
    d1=np.zeros((64,192)); d2=np.zeros((192,240))
    for k,(u,v) in enumerate(E): d1[v,k]=1; d1[u,k]=-1
    for j,(a,b,c,d) in enumerate(Q):
        for u,v in ((a,b),(b,c),(c,d),(d,a)):
            q=eid[(u,v)]; d2[q,j] += 1 if E[q] == (u,v) else -1
    axes=np.array([[1.,0,0],[-1.,0,0],[0,1.,0],[0,-1.,0],[0,0,1.],[0,0,-1.]])
    perm=[int(np.argmax(axes@(R@axes[k]))) for k in range(6)]
    def mv(x):
        y=0
        for b in range(6):
            if (x>>b)&1: y |= 1<<perm[b]
        return y
    P0=np.zeros((64,64))
    for x in range(64): P0[mv(x),x]=1
    P1=np.zeros((192,192))
    for k,(u,v) in enumerate(E):
        a,b=mv(u),mv(v); q=eid[(a,b)]
        P1[q,k]=1 if E[q] == (a,b) else -1
    qidx={frozenset(q):i for i,q in enumerate(Q)}
    P2=np.zeros((240,240))
    for j,face in enumerate(Q):
        mf=tuple(mv(x) for x in face); q=qidx[frozenset(mf)]
        same=any(mf == tuple(Q[q][k:]+Q[q][:k]) for k in range(4))
        P2[q,j]=1 if same else -1
    return d1,d2,P0,P1,P2



def build_q6_3_boundary_and_c3(Q2, Q0):
    """Build the cubical boundary C3(Q6)->C2(Q6) and its coordinate C3 action."""
    face_index = {frozenset(face): i for i, face in enumerate(Q2)}
    cells = []
    for axes in __import__("itertools").combinations(range(6), 3):
        fixed = [b for b in range(6) if b not in axes]
        for mask in range(8):
            base = sum(((mask >> k) & 1) << b for k, b in enumerate(fixed))
            cells.append((axes, base))
    cell_index = {cell: i for i, cell in enumerate(cells)}
    d3 = np.zeros((len(Q2), len(cells)), dtype=float)

    def square_id(i, j, base):
        verts = (base, base | (1 << i), base | (1 << i) | (1 << j), base | (1 << j))
        return face_index[frozenset(verts)]

    for col, (axes, base) in enumerate(cells):
        for r, axis in enumerate(axes):
            rem = tuple(a for a in axes if a != axis)
            sign = (-1) ** r
            lo = square_id(rem[0], rem[1], base)
            hi = square_id(rem[0], rem[1], base | (1 << axis))
            d3[hi, col] += sign
            d3[lo, col] -= sign

    # Recover the bit-coordinate permutation from the already-built C3 action on vertices.
    perm = []
    for b in range(6):
        target = int(np.argmax(Q0[:, 1 << b]))
        perm.append(next(k for k in range(6) if (target >> k) & 1))

    P3 = sparse.lil_matrix((len(cells), len(cells)), dtype=float)
    for col, (axes, base) in enumerate(cells):
        mapped_axes = tuple(perm[a] for a in axes)
        sorted_axes = tuple(sorted(mapped_axes))
        inversions = sum(mapped_axes[i] > mapped_axes[j]
                         for i in range(3) for j in range(i + 1, 3))
        mapped_base = 0
        for b in range(6):
            if (base >> b) & 1:
                mapped_base |= 1 << perm[b]
        target = cell_index[(sorted_axes, mapped_base)]
        P3[target, col] = -1.0 if inversions % 2 else 1.0
    return d3, P3.tocsr()


def _signed_permutation_orbit_basis(P):
    """Integer basis of invariant vectors: one signed orbit sum per C3 orbit."""
    if sparse.issparse(P):
        coo = P.tocoo()
        target = np.empty(P.shape[1], dtype=int)
        sign = np.empty(P.shape[1], dtype=np.int64)
        for r, c, v in zip(coo.row, coo.col, coo.data):
            target[c] = r
            sign[c] = int(round(v))
    else:
        target = np.argmax(np.abs(P), axis=0)
        sign = P[target, np.arange(P.shape[1])].astype(np.int64)
    n = P.shape[0]
    seen = np.zeros(n, dtype=bool)
    cols = []
    for seed in range(n):
        if seen[seed]:
            continue
        v = np.zeros(n, dtype=np.int64)
        cur, coeff = seed, 1
        for _ in range(3):
            if seen[cur] and cur != seed:
                break
            v[cur] += coeff
            seen[cur] = True
            coeff *= int(sign[cur])
            cur = int(target[cur])
            if cur == seed:
                break
        if np.any(v):
            cols.append(v)
    return np.column_stack(cols)


def _modular_rank(A, prime=1000003):
    """Exact rank over F_prime for an integer matrix, using sparse row elimination."""
    rows = []
    A = np.asarray(A, dtype=np.int64)
    for row in A:
        d = {int(j): int(x % prime) for j, x in enumerate(row) if int(x % prime)}
        rows.append(d)
    pivots = {}
    for row in rows:
        while row:
            col = min(row)
            value = row[col] % prime
            if col not in pivots:
                inv = pow(value, prime - 2, prime)
                pivots[col] = {j: (x * inv) % prime for j, x in row.items()
                               if (x * inv) % prime}
                break
            pivot = pivots[col]
            for j, x in pivot.items():
                y = (row.get(j, 0) - value * x) % prime
                if y:
                    row[j] = y
                elif j in row:
                    del row[j]
    return len(pivots)


def _betti(d1,d2):
    r1=np.linalg.matrix_rank(d1,tol=1e-10)
    r2=np.linalg.matrix_rank(d2,tol=1e-10)
    n0,n1=d1.shape; n2=d2.shape[1]
    return int(n0-r1),int(n1-r1-r2),int(n2-r2)


def _inv_basis(P,tol=1e-8):
    n=P.shape[0]; Pi=(np.eye(n)+P+P@P)/3
    U,s,_=np.linalg.svd(Pi,full_matrices=True)
    d=int(np.sum(s>tol))
    return U[:,:d],d


def _avg(M,A,B):
    return (M+A@M@B.T+(A@A)@M@(B@B).T)/3


def _intertwiner_dim(Lq,Lh,Pq,Ph,tol):
    eh,Vh=np.linalg.eigh(Lh); eq,Vq=np.linalg.eigh(Lq)
    def groups(e,V):
        used=np.zeros(len(e),bool); out=[]
        for i in range(len(e)):
            if used[i]: continue
            mask=np.abs(e-e[i])<=tol; used |= mask
            out.append((float(np.mean(e[mask])),V[:,mask]))
        return out
    total=0; common=[]
    for lh,X in groups(eh,Vh):
        for lq,Y in groups(eq,Vq):
            if abs(lh-lq)>tol: continue
            common.append(round((lh+lq)/2,8))
            A=Y.T@Pq@Y; B=X.T@Ph@X
            a,b=Y.shape[1],X.shape[1]
            op=sparse.kron(sparse.csr_matrix(A),sparse.eye(b))-sparse.kron(
                sparse.eye(a),sparse.csr_matrix(B.T))
            if op.shape[0]>2500:
                raise RuntimeError(f"reduced intertwiner block too large: {op.shape}")
            sv=np.linalg.svd(op.toarray(),compute_uv=False)
            total += int(np.sum(sv<=tol))
    return total,sorted(set(common))


def run_audit(numerical_rank_tol=1e-8):
    h1,h2,H0,H1,H2,R=build_h3_complex_and_c3()
    q1,q2,Q0,Q1,Q2=build_q6_complex_and_c3(R)
    q3,P3=build_q6_3_boundary_and_c3(
        [tuple((base, base | (1 << i), base | (1 << i) | (1 << j), base | (1 << j)))
         for i in range(6) for j in range(i+1,6)
         for mask in range(16)
         for base in [sum(((mask>>k)&1)<<b for k,b in enumerate([x for x in range(6) if x not in (i,j)]))]], Q0)
    err_bh=np.max(np.abs(h1@h2)); err_bq=np.max(np.abs(q1@q2))
    err_d2d3=float(np.max(np.abs(q2@q3)))
    err_o3_3=float(np.max(np.abs((P3@P3@P3).toarray()-np.eye(P3.shape[0]))))
    err_comm_3=float(np.max(np.abs(Q2@q3-q3@P3)))
    rank_d3=int(np.linalg.matrix_rank(q3, tol=numerical_rank_tol))
    Pi3=sparse.eye(P3.shape[0], format='csr') + P3 + P3@P3
    inv_d3_dim=int(np.linalg.matrix_rank(q3@Pi3.toarray()/3.0, tol=numerical_rank_tol))
    err_o_h=max(np.max(np.abs(P@P@P-np.eye(P.shape[0]))) for P in (H0,H1,H2))
    err_o_q=max(np.max(np.abs(P@P@P-np.eye(P.shape[0]))) for P in (Q0,Q1,Q2))
    err_c_h=max(np.max(np.abs(H0@h1-h1@H1)),np.max(np.abs(H1@h2-h2@H2)))
    err_c_q=max(np.max(np.abs(Q0@q1-q1@Q1)),np.max(np.abs(Q1@q2-q2@Q2)))
    _,a0=_inv_basis(H0); _,a1=_inv_basis(H1); _,a2=_inv_basis(H2)
    _,b0=_inv_basis(Q0); _,b1=_inv_basis(Q1); qb2,b2=_inv_basis(Q2)
    # Degree-zero augmentation-one map, averaged to be C3-equivariant.
    seed=np.zeros((64,20))
    for i in range(20): seed[i,i]=1
    Phi0=_avg(seed,Q0,H0)
    Phi1=_avg(np.linalg.lstsq(q1,Phi0@h1,rcond=None)[0],Q1,H1)
    Phi2min=_avg(np.linalg.lstsq(q2,Phi1@h2,rcond=None)[0],Q2,H2)
    # ker(d2_Q6) intersected with the invariant sector. The two projectors
    # commute because the C3 action is a chain automorphism.
    _,s,Vt=np.linalg.svd(q2,full_matrices=True)
    rank=int(np.sum(s>numerical_rank_tol)); ker=Vt[rank:].T
    Uc,sc,_=np.linalg.svd(qb2.T@ker,full_matrices=False)
    kdim=int(np.sum(sc>numerical_rank_tol))
    K=qb2@Uc[:,:kdim]
    delta=_avg(K[:,:1]@np.ones((1,12)),Q2,H2) if kdim else np.zeros((240,12))
    Phi2=Phi2min+delta
    err1=np.max(np.abs(q1@Phi1-Phi0@h1))
    err2=np.max(np.abs(q2@Phi2-Phi1@h2))
    erre=max(np.max(np.abs(A@X-X@B)) for A,X,B in (
        (Q0,Phi0,H0),(Q1,Phi1,H1),(Q2,Phi2,H2)))
    z0=np.ones(20); z2=np.ones(12)
    degree=float(np.ones(64)@(Phi0@z0)/z0.sum())
    vmin=Phi2min@z2; vlift=Phi2@z2
    L0h=h1@h1.T; L0q=q1@q1.T
    L1h=h1.T@h1+h2@h2.T; L1q=q1.T@q1+q2@q2.T
    L2h=h2.T@h2; L2q=q2.T@q2
    def rel(A,X,B):
        return float(np.linalg.norm(A@X-X@B,'fro')/max(np.linalg.norm(X,'fro'),1e-15))
    i0=_intertwiner_dim(L0q,L0h,Q0,H0,numerical_rank_tol)
    i1=_intertwiner_dim(L1q,L1h,Q1,H1,numerical_rank_tol)
    i2=_intertwiner_dim(L2q,L2h,Q2,H2,numerical_rank_tol)
    # Exact finite-field certificates for the relevant integer boundary ranks.
    prime=1000003
    B0=_signed_permutation_orbit_basis(Q0)
    B1=_signed_permutation_orbit_basis(Q1)
    B2=_signed_permutation_orbit_basis(Q2)
    B3=_signed_permutation_orbit_basis(P3)
    mod_r1=_modular_rank(q1,prime)
    mod_r2=_modular_rank(q2,prime)
    mod_r3=_modular_rank(q3,prime)
    mod_r1_inv=_modular_rank(q1@B1,prime)
    mod_r2_inv=_modular_rank(q2@B2,prime)
    mod_r3_inv=_modular_rank(q3@B3,prime)
    return ChainHomologyAuditResult(
        _betti(h1,h2),_betti(q1,q2),float(err_bh),float(err_bq),
        float(err_o_h),float(err_o_q),float(err_c_h),float(err_c_q),
        (a0,a1,a2),(b0,b1,b2),kdim,float(err1),float(err2),float(erre),
        degree,float(np.linalg.norm(vmin)),float(np.linalg.norm(vlift)),
        float(np.max(np.abs(q2@vlift))),
        float(np.max(np.abs(Q2@vlift-vlift))),numerical_rank_tol,
        i0[0]+i1[0]+i2[0],{0:i0[1],1:i1[1],2:i2[1]},
        rel(L0q,Phi0,L0h),rel(L1q,Phi1,L1h),rel(L2q,Phi2,L2h),
        rank_d3,inv_d3_dim,err_d2d3,err_o3_3,err_comm_3,
        prime,mod_r1,mod_r2,mod_r3,mod_r1_inv,mod_r2_inv,mod_r3_inv,\n        (B0.shape[1],B1.shape[1],B2.shape[1],B3.shape[1]))


if __name__ == "__main__":
    result=run_audit()
    for key,value in result.__dict__.items():
        print(f"{key}: {value}")
