#!/usr/bin/env python3
"""Transport m_kappa7 onto the privileged K'un-axial C6 orbit of the
64 hexagrams and run the four decisive checks.

Model:
  H = T x T (ordered trigram pairs), ROT = cyclic shift of the six
  hexagram lines.  Among the 9 free ROT-orbits exactly one lives
  entirely inside the two K'un 7-sectors (3 lower + 3 upper, 0 mixed,
  0 ref); call its states o_0..o_5 in ROT order.

  The orbit permutation rep is the regular rep of C6, so it carries
  a model of Gal(Q(kappa7)).  Aligning o_j with sigma^j(kappa7)
  defines U(e_j) = delta_{o_j}; the transported operator is

      T_hex = sum_j lambda_j |o_j><o_j|   (+ 0 on the other 58 states)

  where lambda_j = sigma^j(kappa7) written as the corresponding root
  of S(x) = x^6 - 249x^4 + 171x^2 - 27.

Checks:
  1. spectrum: the six nonzero eigenvalues are exactly the six roots.
  2. Galois covariance: ROT^T T ROT = T^{(sigma)} (eigenvalues shift
     by one along the cycle).
  3. trace-form/sector signature: S T S = -T on the orbit, because
     ROT^3 = S and sigma^3(kappa) = -kappa forces lambda_{j+3}=-lambda_j.
     Consequently the K'un-axis compression is sector-odd:
     <u_L|T|u_L> = -<u_U|T|u_U>.
  4. extension: T vanishes on the other 58 states; char poly on
     R^64 is S(x) * x^58.  A variant putting the same eigenvalue
     pattern on all 9 free orbits gives S(x)^9 * x^10.
"""

import mpmath as mp

mp.mp.dps = 80

# ---------------- hexagram side (same conventions as the C6 audit) --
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


def sector_of(h):
    a, b = h
    return (a != KUN, b != KUN)


SECT = {(False, False): "ref", (True, False): "lower",
        (False, True): "upper", (True, True): "mixed"}


def hname(h):
    return f"{NAME[h[0]]}/{NAME[h[1]]}"


# orbits of ROT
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

free = [o for o in rot_orbits if len(o) == 6]
assert len(free) == 9


def profile(o):
    from collections import Counter
    return Counter(SECT[sector_of(H[i])] for i in o)


axial = [o for o in free
         if profile(o) == {"lower": 3, "upper": 3}]
assert len(axial) == 1
orb = axial[0]
# put the orbit in ROT-cycle order starting at Kun/Gen
o0 = IDX[(KUN, TRI["Gen"])]
assert o0 in orb
order_states = []
cur = o0
for _ in range(6):
    order_states.append(cur)
    cur = ROT[cur]
assert cur == o0 and sorted(order_states) == sorted(orb)
orb_idx = order_states           # state indices o_0..o_5
print("privileged axial orbit (ROT order):")
for j, i in enumerate(orb_idx):
    print(f"  o_{j} = {hname(H[i]):>10}   sector={SECT[sector_of(H[i])]}")
print("sectors by position:",
      [SECT[sector_of(H[i])] for i in orb_idx])

# ---------------- field side: roots and Galois action -----------------
# S(x) = x^6 - 249 x^4 + 171 x^2 - 27
coeffs = [1, 0, -249, 0, 171, 0, -27]
roots = mp.polyroots(coeffs, maxsteps=200, error=False)
roots = sorted([mp.re(r) for r in roots], key=lambda r: r)
assert all(abs(mp.im(r)) < mp.mpf("1e-70") for r in
           mp.polyroots(coeffs, maxsteps=200))
S_coeffs_check = mp.polyval if False else None
# verify each root satisfies S
for r in roots:
    assert abs(r**6 - 249 * r**4 + 171 * r**2 - 27) < mp.mpf("1e-60")

# kappa = sqrt(3) * (1 + 2t - 2t^2),  t = 2 cos(2 pi / 7)
s0 = mp.sqrt(3)
t0 = 2 * mp.cos(2 * mp.pi / 7)
kappa = s0 * (1 + 2 * t0 - 2 * t0**2)
i_kap = min(range(6), key=lambda i: abs(roots[i] - kappa))
assert abs(roots[i_kap] - kappa) < mp.mpf("1e-40")
print("\nkappa root index:", i_kap, "value:", mp.nstr(roots[i_kap], 20))

# generator tau: s -> -s, t -> t^2 - 2  on K = Q(s,t), s^2=3,
# t^3+t^2-2t-1=0, kappa = s(1+2t-2t^2)
s = mp.sqrt(3)
t = 2 * mp.cos(2 * mp.pi / 7)
assert abs(t**3 + t**2 - 2 * t - 1) < mp.mpf("1e-70")


def tau_kappa(k):
    """tau^k(kappa) numerically.  tau(s)=(-1)*s on odd powers;
    t evolves by t -> t^2-2."""
    tk = t
    for _ in range(k):
        tk = tk**2 - 2
    sk = (-1) ** k * s
    return sk * (1 + 2 * tk - 2 * tk**2)


def root_index(val):
    return min(range(6), key=lambda i: abs(roots[i] - val))


pi = []
for k in range(6):
    v = tau_kappa(k)
    idx = root_index(v)
    pi.append(idx)
    print(f"tau^{k}(kappa) = {mp.nstr(v, 15)} -> root {idx}")
assert len(set(pi)) == 6, "Galois orbit must visit all 6 roots"
assert pi[0] == i_kap
# pi[k] = index of sigma^k(kappa); check sigma^3(kappa) = -kappa
neg_idx = root_index(-kappa)
assert pi[3] == neg_idx, "tau^3(kappa) should be -kappa"
print("sigma^3(kappa) = -kappa confirmed: root", neg_idx,
      "= -root", i_kap)

# eigenvalue assigned to o_j is sigma^j(kappa): lambda_j = roots[pi[j]]
lam = [roots[pi[j]] for j in range(6)]
print("\neigenvalue assignment along orbit:")
for j in range(6):
    print(f"  o_{j} ({hname(H[orb_idx[j]]):>10}) <- lambda_{j} = "
          f"{mp.nstr(lam[j], 18)}")
# antipodal pairing lambda_{j+3} = -lambda_j
for j in range(3):
    assert abs(lam[j + 3] + lam[j]) < mp.mpf("1e-60")
print("lambda_(j+3) = -lambda_j verified for j=0,1,2")

# ---------------- build T_hex (64x64, mpmath) -----------------------
T = mp.zeros(N, N)
for j, i in enumerate(orb_idx):
    T[i, i] = lam[j]
# T^{(sigma)}: eigenvalues shifted by one
Tsig = mp.zeros(N, N)
for j, i in enumerate(orb_idx):
    Tsig[i, i] = lam[(j + 1) % 6]
# ROT as matrix
R = mp.zeros(N, N)
for i in range(N):
    R[ROT[i], i] = 1          # column i -> row ROT[i]
Rsq = R.T  # ROT inverse = ROT^5 since order 6? verify below
# ROT has order 6 so R^{-1}=R^5; compute directly
Rinv = mp.zeros(N, N)
for i in range(N):
    # find k with ROT^k(i)=i inverse: use permutation inverse
    pass
# permutation inverse of ROT
ROTinv = [0] * N
for i in range(N):
    ROTinv[ROT[i]] = i
Rinv = mp.zeros(N, N)
for i in range(N):
    Rinv[ROTinv[i], i] = 1

# check 1: spectrum -- nonzero eigenvalues are the six roots
# T is diagonal: eigenvalues are its diagonal entries.
diagvals = sorted([T[i, i] for i in range(N) if T[i, i] != 0])
assert len(diagvals) == 6
for a, b in zip(diagvals, roots):
    assert abs(a - b) < mp.mpf("1e-60")
print("\n[1] spectrum: 6 nonzero eigenvalues = sextic roots; "
      "char poly on R^64 = S(x)*x^58")

# check 2: Galois covariance  R^T T R = T^{(sigma)}?
lhs = R.T * T * R
res2 = mp.norm(lhs - Tsig)
print(f"[2] ||ROT^T T ROT - T^(sigma)|| = {mp.nstr(res2, 3)}")
assert res2 < mp.mpf("1e-55")

# check 3: antipodal swap S T S = -T ?
Sm = mp.zeros(N, N)
for i in range(N):
    Sm[S[i], i] = 1
lhs3 = Sm * T * Sm
res3 = mp.norm(lhs3 + T)
print(f"[3] ||S T S + T|| = {mp.nstr(res3, 3)}   (S=ROT^3 on orbit)")
assert res3 < mp.mpf("1e-55")

# sector compression on the orbit: u_U, u_L normalized sums
sec = [SECT[sector_of(H[i])] for i in orb_idx]
up = [j for j in range(6) if sec[j] == "upper"]
lo = [j for j in range(6) if sec[j] == "lower"]
print("upper positions:", up, " lower positions:", lo)
uU = mp.zeros(N, 1)
uL = mp.zeros(N, 1)
for j in up:
    uU[orb_idx[j]] = 1 / mp.sqrt(3)
for j in lo:
    uL[orb_idx[j]] = 1 / mp.sqrt(3)
dU = (uU.T * T * uU)[0]
dL = (uL.T * T * uL)[0]
cross = (uU.T * T * uL)[0]
print(f"    <u_U|T|u_U> = {mp.nstr(dU, 18)}")
print(f"    <u_L|T|u_L> = {mp.nstr(dL, 18)}")
print(f"    <u_U|T|u_L> = {mp.nstr(cross, 3)}")
print(f"    sum upper eigenvalues = {mp.nstr(sum(lam[j] for j in up), 15)}")
print(f"    sum lower eigenvalues = {mp.nstr(sum(lam[j] for j in lo), 15)}")
assert abs(dU + dL) < mp.mpf("1e-55")
assert abs(cross) < mp.mpf("1e-55")
print("    sector-odd compression confirmed: d_L = -d_U, cross = 0")

# check 4: complement C moves the privileged orbit elsewhere
Cperm = perm_of(lambda a, b: (a ^ 7, b ^ 7))
img = sorted(Cperm[i] for i in orb_idx)
img_orb = next(o for o in rot_orbits if sorted(o) == img)
prof = profile(img_orb)
print(f"\n[4] C(orbital orbit) lands on orbit of size {len(img_orb)}"
      f" profile={dict(prof)}")
print("    states:", [hname(H[i]) for i in img_orb])

# extension variant: same lambda pattern on all 9 free orbits
evals = []
for o in free:
    # cycle order from o[0]
    cur, cyc = o[0], []
    for _ in range(6):
        cyc.append(cur)
        cur = ROT[cur]
    evals += [lam[j] for j in range(6)]
rest = N - 54
print(f"    variant T_full: eigenvalues = 9 x sextic + {rest} zeros"
      f" -> char poly S(x)^9 x^{rest}")

print("\nALL CHECKS PASSED")
