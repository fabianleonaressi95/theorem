#!/usr/bin/env python3
"""Extension test: T_hex on the privileged axial orbit vs the canonical
cubical Laplacian and the K'un sector decomposition of all 64 hexagrams.

A hexagram is a 6-bit string (3 lower-trigram lines + 3 upper), so the
64 states carry a canonical 6-cube structure: adjacency = Hamming
distance 1, graph Laplacian L = 6I - A.  This is basis-free geometry,
independent of the Mawangdui orderings.

T_hex = sum_j lambda_j |o_j><o_j| on the axial orbit, 0 elsewhere.

Questions answered:
  A. How does [T_hex, L] look?  Frobenius norm, and which sectors the
     cube-edges crossing the support of T connect.
  B. Does L respect the 1+7+7+49 sector decomposition?  Block norms
     ||P_s L P_t|| for the four K'un sectors.
  C. Algebraic (anti)commutation with the natural hexagram operations:
     S (swap) should ANTICOMMUTE ({S,T}=0) since S T S = -T;
     ROT gives ||[ROT,T]||^2 = 984; check C, I, line flips.
  D. Full extension: same eigenvalue pattern on all 9 free ROT-orbits
     gives chi = S(x)^9 x^10 -- commutator with L and sector traces.

Float64 is sufficient: permutation matrices are exact and only norms
are computed (exact identities were certified separately in
audits/hexagram_kappa7_orbit_operator.py at 80 digits).
"""

import numpy as np
from collections import Counter

TRI = {
    "Qian": 0b111, "Dui": 0b110, "Li": 0b101, "Zhen": 0b100,
    "Xun": 0b011, "Kan": 0b010, "Gen": 0b001, "Kun": 0b000,
}
NAME = {v: k for k, v in TRI.items()}
KUN = TRI["Kun"]
H = [(a, b) for a in sorted(TRI.values()) for b in sorted(TRI.values())]
IDX = {h: i for i, h in enumerate(H)}
N = 64


def perm_of(f):
    return tuple(IDX[f(*h)] for h in H)


def rot_lines(a, b):
    bits = [(a >> k) & 1 for k in range(3)] + \
           [(b >> k) & 1 for k in range(3)]
    r = bits[1:] + bits[:1]
    return (r[0] | (r[1] << 1) | (r[2] << 2),
            r[3] | (r[4] << 1) | (r[5] << 2))


ROT = perm_of(rot_lines)
S = perm_of(lambda a, b: (b, a))
C = perm_of(lambda a, b: (a ^ 7, b ^ 7))


def rev3(x):
    return ((x & 1) << 2) | (x & 2) | ((x & 4) >> 2)


I = perm_of(lambda a, b: (rev3(b), rev3(a)))


def sector_of(h):
    a, b = h
    return (a != KUN, b != KUN)


SECT = {(False, False): "ref", (True, False): "lower",
        (False, True): "upper", (True, True): "mixed"}


def hname(h):
    return f"{NAME[h[0]]}/{NAME[h[1]]}"


# ---------------- field side: lambda_j in ROT/Galois order ------------
# kappa = sqrt(3)(1+2t-2t^2), t = 2cos(2pi/7); tau: s->-s, t->t^2-2
s = np.sqrt(3.0)
t = 2.0 * np.cos(2.0 * np.pi / 7.0)


def tau(k):
    tk = t
    for _ in range(k):
        tk = tk * tk - 2.0
    return ((-1.0) ** k) * s * (1 + 2 * tk - 2 * tk * tk)


lam = np.array([tau(k) for k in range(6)])

# privileged axial orbit in ROT order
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
assert cur == o0

# ---------------- matrices -------------------------------------------
def perm_mat(p):
    M = np.zeros((N, N))
    for i in range(N):
        M[p[i], i] = 1.0
    return M


T = np.zeros((N, N))
for j, i in enumerate(orb_idx):
    T[i, i] = lam[j]

R, Sm, Cm, Im = (perm_mat(p) for p in (ROT, S, C, I))


def bits_of(i):
    a, b = H[i]
    return [(a >> k) & 1 for k in range(3)] + \
           [(b >> k) & 1 for k in range(3)]


BITIDX = {tuple(bits_of(i)): i for i in range(N)}
A = np.zeros((N, N))
for i in range(N):
    bt = bits_of(i)
    for k in range(6):
        bt2 = bt[:]
        bt2[k] ^= 1
        A[BITIDX[tuple(bt2)], i] = 1.0
L = 6.0 * np.eye(N) - A

SECT_OF = [SECT[sector_of(h)] for h in H]
proj = {name: np.diag([1.0 if s == name else 0.0 for s in SECT_OF])
        for name in SECT.values()}

# ---------------- A. commutator with L -------------------------------
comm = T @ L - L @ T
fnorm2 = float(np.sum(comm * comm))
print(f"A. ||[T,L]||_F^2 = {fnorm2:.6f}")

tvals = np.array([T[i, i] for i in range(N)])
edge_sectors = Counter()
for i in range(N):
    bt = bits_of(i)
    for k in range(6):
        bt2 = bt[:]
        bt2[k] ^= 1
        j = BITIDX[tuple(bt2)]
        if j > i and tvals[i] != tvals[j]:
            edge_sectors[tuple(sorted((SECT_OF[i], SECT_OF[j])))] += 1
print("   commutator-supported cube edges by sector pair:")
for k in sorted(edge_sectors):
    print("    ", k, edge_sectors[k])

orbset = set(orb_idx)
nb_sectors = Counter()
for i in orb_idx:
    bt = bits_of(i)
    for k in range(6):
        bt2 = bt[:]
        bt2[k] ^= 1
        j = BITIDX[tuple(bt2)]
        if j not in orbset:
            nb_sectors[SECT_OF[j]] += 1
print("   cube-neighbors of orbit states outside orbit, by sector:",
      dict(nb_sectors))

# ---------------- B. does L respect 1+7+7+49? ------------------------
print("\nB. ||P_s L P_t||_F block norms (rows=from, cols=to):")
names = ["ref", "lower", "upper", "mixed"]
print("        " + " ".join(f"{n:>7}" for n in names))
for sn in names:
    row = []
    for tn in names:
        blk = proj[sn] @ L @ proj[tn]
        row.append(np.linalg.norm(blk))
    print(f"  {sn:>5} " + " ".join(f"{v:7.3f}" for v in row))

# ---------------- C. (anti)commutation with hexagram ops -------------
def comm_norm(X, Y):
    C_ = X @ Y - Y @ X
    return float(np.linalg.norm(C_))


def ac_norm(X, Y):
    C_ = X @ Y + Y @ X
    return float(np.linalg.norm(C_))


print("\nC. commutation/anticommutation with hexagram operations:")
print(f"   ||{{S,T}}||_F  = {ac_norm(Sm, T):.6f}   (expect 0)")
print(f"   ||[ROT,T]||_F = {comm_norm(R, T):.6f}"
      f"   (expect sqrt(984)={np.sqrt(984):.8f})")
print(f"   ||[C,T]||_F   = {comm_norm(Cm, T):.6f}")
print(f"   ||[I,T]||_F   = {comm_norm(Im, T):.6f}")
for k in range(6):
    F = perm_of(lambda a, b, k=k: (
        (a ^ (1 << k), b) if k < 3 else (a, b ^ (1 << (k - 3)))))
    print(f"   ||[F_{k},T]||_F = {comm_norm(perm_mat(F), T):.6f}")

Cimg = sorted(C[i] for i in orb_idx)
print("   C(orbit) states:", [hname(H[i]) for i in Cimg])
Iimg = sorted(I[i] for i in orb_idx)
print("   I(orbit) states:", [hname(H[i]) for i in Iimg])

# ---------------- D. full 9-orbit extension --------------------------
Tfull = np.zeros((N, N))
for o in free:
    cur, cyc = o[0], []
    for _ in range(6):
        cyc.append(cur)
        cur = ROT[cur]
    for j, i in enumerate(cyc):
        Tfull[i, i] = lam[j]
print("\nD. full extension chi = S(x)^9 x^10:")
print(f"   ||[T_full,L]||_F^2 = {float(np.sum((Tfull@L-L@Tfull)**2)):.6f}")
print(f"   ||{{S,T_full}}||_F   = {ac_norm(Sm, Tfull):.6f}")
print(f"   ||[ROT,T_full]||_F  = {comm_norm(R, Tfull):.6f}")
for nm, TT in (("T_hex", T), ("T_full", Tfull)):
    tr = {sn: float(sum(TT[i, i] for i in range(N)
                        if SECT_OF[i] == sn)) for sn in names}
    print(f"   Tr({nm}|sector) = " +
          " ".join(f"{sn}={tr[sn]:.6f}" for sn in names))

print("\nDONE")
