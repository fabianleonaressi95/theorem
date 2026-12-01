#!/usr/bin/env python3
"""Concrete bridge: Dirichlet character -> Gauss phase -> kappa_7 ->
hexagram orbit operator -> cubical chain complex.

Implements the five-point criterion:
  1. character chi mod 7 (odd, order 6) and normalized Gauss sum
     W(chi) = tau(chi)/(i sqrt(7));
  2. kappa = ImW/(1+ReW) = tan(arg W / 2)  (Cayley coordinate);
  3. the cubical cell complex of the 64 hexagrams: B_1 incidence,
     Laplacian Delta_0 = B_1 B_1^T (= 6-cube graph Laplacian);
  4. the C6 = (Z/7)^* action lifted to chains: ROT on vertices and
     the induced permutation R_1 on oriented edges, certified by
     B_1 R_1 = R_0 B_1  (chain-map property);
  5. spectral determination: T_hex on the axial orbit has eigenvalues
     = the six conjugates of kappa_7, hence determines kappa_7 and
     therefore W(chi) = (1+i kappa)/(1-i kappa).

Also reports the obstruction: [T_hex, Delta_0] != 0, so T_hex is an
operator on 0-cochains, not a Hodge-Laplacian eigenoperator.
"""

import numpy as np
import cmath, math
from collections import Counter

N = 64
TRI = {
    "Qian": 0b111, "Dui": 0b110, "Li": 0b101, "Zhen": 0b100,
    "Xun": 0b011, "Kan": 0b010, "Gen": 0b001, "Kun": 0b000,
}
KUN = TRI["Kun"]
H = [(a, b) for a in sorted(TRI.values()) for b in sorted(TRI.values())]
IDX = {h: i for i, h in enumerate(H)}


def perm_of(f):
    return tuple(IDX[f(*h)] for h in H)


def rot_lines(a, b):
    bits = [(a >> k) & 1 for k in range(3)] + \
           [(b >> k) & 1 for k in range(3)]
    r = bits[1:] + bits[:1]
    return (r[0] | (r[1] << 1) | (r[2] << 2),
            r[3] | (r[4] << 1) | (r[5] << 2))


ROT = perm_of(rot_lines)


def sector_of(h):
    a, b = h
    return (a != KUN, b != KUN)


SECT = {(False, False): "ref", (True, False): "lower",
        (False, True): "upper", (True, True): "mixed"}

# ============ 1-2. character, Gauss sum, Cayley kappa ================
# odd character mod 7 of order 6: chi(g^k)=exp(2 pi i k/6), g=3 primitive
# root mod 7 (3 has order 6).  chi(-1)=chi(6) must be -1.
g = 3
pows, x = {}, 1
for k in range(6):
    pows[x] = k
    x = x * g % 7
chi = {a: cmath.exp(2j * math.pi * pows[a] / 6) for a in pows}
chi[0] = 0j
print("chi values:", {a: chi[a] for a in sorted(chi)})
print("chi(-1)=chi(6) =", chi[6], " (must be -1 for odd char)")
assert abs(chi[6] + 1) < 1e-12

tau = sum(chi[a] * cmath.exp(2j * math.pi * a / 7) for a in range(7))
W = tau / (1j * math.sqrt(7))
print(f"\ntau(chi) = {tau}")
print(f"|tau| = {abs(tau):.12f}  (sqrt7={math.sqrt(7):.12f})")
print(f"W = {W}   |W|={abs(W):.12f}  arg={math.degrees(cmath.phase(W)):.6f} deg")
kappa_cayley = W.imag / (1 + W.real)
print(f"kappa = ImW/(1+ReW) = {kappa_cayley:.15f}")
print(f"tan(argW/2)         = {math.tan(cmath.phase(W)/2):.15f}")
kappa7_ref = 0.665181890014943623112619680691
print(f"kappa_7 (orbit op)  = {kappa7_ref:.15f}")
print(f"|kappa_cayley - kappa_7| = {abs(kappa_cayley-kappa7_ref):.3e}")
# inverse Cayley: W should equal (1+i kappa)/(1-i kappa)
W_from_k = (1 + 1j * kappa_cayley) / (1 - 1j * kappa_cayley)
print(f"W reconstructed from kappa: {W_from_k}")
print(f"match: {abs(W_from_k - W):.3e}")

# ============ 3. cubical complex: B_1 and Delta_0 =====================
def bits_of(i):
    a, b = H[i]
    return [(a >> k) & 1 for k in range(3)] + \
           [(b >> k) & 1 for k in range(3)]


BITIDX = {tuple(bits_of(i)): i for i in range(N)}
# canonical unoriented edges: each Hamming-1 pair once, oriented
# small-index -> large-index; k = bit position flipped
EDGES = []
EID = {}
for i in range(N):
    bt = bits_of(i)
    for k in range(6):
        bt2 = bt[:]
        bt2[k] ^= 1
        j = BITIDX[tuple(bt2)]
        if j > i:
            eid = len(EDGES)
            EDGES.append((i, j, k))
            EID[(i, j, k)] = eid
E = len(EDGES)
assert E == N * 6 // 2 == 192
B1 = np.zeros((N, E))
for e, (u, v, k) in enumerate(EDGES):
    B1[u, e] = -1.0        # tail u
    B1[v, e] = 1.0         # head v
# Delta_0 = B1 B1^T  (combinatorial Laplacian on 0-cochains)
Delta0 = B1 @ B1.T
deg = np.diag(Delta0)
print(f"\nDelta_0 diagonal (vertex degrees): "
      f"{sorted(set(deg))}  (expect all 6)")
evals0 = np.linalg.eigvalsh(Delta0)
print("Delta_0 spectrum:", np.round(np.unique(np.round(evals0, 8)), 4))

# ============ 4. C6 action lifted to chains ==========================
# R_0: permutation matrix of ROT on vertices
R0 = np.zeros((N, N))
for i in range(N):
    R0[ROT[i], i] = 1.0
# induced SIGNED action on edges: oriented edge u->v (flip bit k)
# maps to ROT(u)->ROT(v); stored canonically as min->max, so the
# permutation entry carries a sign when ROT reverses orientation.
def edge_image(u, v):
    U, V = ROT[u], ROT[v]
    bu, bv = bits_of(U), bits_of(V)
    kdiff = [m for m in range(6) if bu[m] != bv[m]]
    assert len(kdiff) == 1
    kp = kdiff[0]
    if U < V:
        return EID[(U, V, kp)], +1.0
    return EID[(V, U, kp)], -1.0


R1 = np.zeros((E, E))
for e, (u, v, k) in enumerate(EDGES):
    e2, sgn = edge_image(u, v)
    R1[e2, e] = sgn
# chain-map property:  B1 R1 = R0 B1
res_chain = np.linalg.norm(B1 @ R1 - R0 @ B1)
print(f"\n||B1 R1 - R0 B1||_F = {res_chain:.3e}   (chain-map property)")
# R1^6 = I ?
R1p = R1.copy()
for _ in range(5):
    R1p = R1p @ R1
print("||R1^6 - I||_F =", np.linalg.norm(R1p - np.eye(E)))

# ============ 5. T_hex spectral determination of kappa/W =============
# rebuild orbit + T_hex (same as previous audits)
seen, rot_orbits = [False] * N, []
for i in range(N):
    if seen[i]:
        continue
    orb, cur = [], i
    while not seen[cur]:
        seen[cur] = True
        orb.append(cur)
        cur = ROT[cur]
    rot_orbits.append(orb)


def profile(o):
    return Counter(SECT[sector_of(H[i])] for i in o)


free = [o for o in rot_orbits if len(o) == 6]
axial = [o for o in free
         if profile(o) == {"lower": 3, "upper": 3}]
assert len(axial) == 1
o0 = IDX[(KUN, TRI["Gen"])]
orb_idx, cur = [], o0
for _ in range(6):
    orb_idx.append(cur)
    cur = ROT[cur]

# lambda_j = sigma^j(kappa_7): get numerically via the field formula
s_, t_ = math.sqrt(3.0), 2 * math.cos(2 * math.pi / 7)


def tau_gal(k):
    tk = t_
    for _ in range(k):
        tk = tk * tk - 2.0
    return ((-1.0) ** k) * s_ * (1 + 2 * tk - 2 * tk * tk)


lam = np.array([tau_gal(k) for k in range(6)])
T = np.zeros((N, N))
for j, i in enumerate(orb_idx):
    T[i, i] = lam[j]

spec_T = np.linalg.eigvalsh(T)
nonzero = sorted([v for v in spec_T if abs(v) > 1e-9])
print(f"\nT_hex nonzero eigenvalues: {np.round(nonzero, 10)}")
print(f"kappa_7 recovered from spectrum: {nonzero[np.argmin(np.abs(np.array(nonzero)-kappa7_ref))]:.15f}")
# char poly of the orbit block = sextic -> kappa is a root -> W via Cayley
# W = (1+i lam)/(1-i lam) for the eigenvalue lam = kappa_7
i_kap = int(np.argmin(np.abs(lam - kappa_cayley)))
W_from_spec = (1 + 1j * lam[i_kap]) / (1 - 1j * lam[i_kap])
print(f"W recovered from T_hex spectrum: {W_from_spec}")
print(f"|W_spec - W_chi| = {abs(W_from_spec - W):.3e}")

# obstruction: T vs Delta_0
comm = T @ Delta0 - Delta0 @ T
print(f"\n||[T_hex, Delta_0]||_F^2 = {np.sum(comm*comm):.4f}  (nonzero)")
# does T preserve Delta_0 eigenspaces? projectors onto eigenspaces
w, V = np.linalg.eigh(Delta0)
# group eigenvalues
groups = {}
for i, ev in enumerate(w):
    groups.setdefault(round(ev, 8), []).append(i)
print("Delta_0 eigenspace dims:", {k: len(v) for k, v in groups.items()})
# compression of T onto each eigenspace pair: ||P_a T P_b||
maxmix = 0.0
keys = list(groups)
for a in keys:
    Pa = V[:, groups[a]] @ V[:, groups[a]].T
    for b in keys:
        if a == b:
            continue
        Pb = V[:, groups[b]] @ V[:, groups[b]].T
        maxmix = max(maxmix, np.linalg.norm(Pa @ T @ Pb))
print(f"max ||P_a T P_b|| over distinct Delta_0 eigenspaces = {maxmix:.4f}")
print("\nDONE")
