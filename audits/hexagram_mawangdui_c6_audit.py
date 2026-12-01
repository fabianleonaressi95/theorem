#!/usr/bin/env python3
"""Hexagram-native audit: Mawangdui trigram orderings, K'un sectors,
and the search for a C6 action compatible with kappa_7.

Model (historical, NOT the binary-cube assumption):
  T = 8 trigrams as 3-bit strings (bottom-to-top lines).
  H = T x T ordered pairs = 64 hexagrams.
  K'un = reference trigram; sectors 1+7+7+49.

Mawangdui orderings (Shin Hyeon, fig. 2):
  upper axis: Qian Gen Kan Zhen K'un Dui Li Xun
  lower axis: Qian K'un Gen Dui Kan Li Zhen Xun
King Wen bit patterns (bottom line = LSB):
  Qian=111 Dui=110 Li=101 Zhen=100 Xun=011 Kan=010 Gen=001 K'un=000.

Operations on H (all exact permutations of 64 states):
  S(a,b) = (b,a)                    swap trigrams
  C(a,b) = (flip(a),flip(b))        yin-yang complement per line
  I(a,b) = (rev(b),rev(a))          inversion (reverse lines + swap)
  F_k    = flip line k of the hexagram, k=0..5
          (lines 0-2 = lower trigram bottom-to-top, 3-5 = upper)

The candidate C6 is the cyclic shift of the six hexagram lines.
We compute the generated permutation group, its action on the
1+7+7+49 sectors, and whether the line-cycle normalizes/preserves
the sector decomposition -- the obstruction flagged in advance is
that a line rotation can mix lower and upper trigrams.
"""

from itertools import product
from math import gcd
from functools import reduce

# trigram name -> 3-bit pattern (bit0 = bottom line)
TRI = {
    "Qian": 0b111, "Dui": 0b110, "Li": 0b101, "Zhen": 0b100,
    "Xun": 0b011, "Kan": 0b010, "Gen": 0b001, "Kun": 0b000,
}
NAME = {v: k for k, v in TRI.items()}
KUN = TRI["Kun"]

UPPER = [TRI[n] for n in
         "Qian Gen Kan Zhen Kun Dui Li Xun".split()]
LOWER = [TRI[n] for n in
         "Qian Kun Gen Dui Kan Li Zhen Xun".split()]
assert sorted(UPPER) == sorted(LOWER) == sorted(TRI.values())

# relative permutation p: trigram at upper position i sits at
# lower position p(i)  (indices into the two orderings)
pos_in_lower = {t: j for j, t in enumerate(LOWER)}
p = [pos_in_lower[t] for t in UPPER]
print("Mawangdui relative permutation p (one-line):", p)


def cycles(perm):
    seen, out = set(), []
    for i in range(len(perm)):
        if i in seen:
            continue
        c, j = [], i
        while j not in seen:
            seen.add(j)
            c.append(j)
            j = perm[j]
        out.append(c)
    return out


print("p cycle structure:", sorted(len(c) for c in cycles(p)),
      "cycles:", cycles(p))

H = [(a, b) for a in sorted(TRI.values()) for b in sorted(TRI.values())]
IDX = {h: i for i, h in enumerate(H)}
N = 64


def perm_of(f):
    return tuple(IDX[f(*h)] for h in H)


def flipbits(x, k):
    return x ^ (1 << k)


def rev3(x):
    return ((x & 1) << 2) | (x & 2) | ((x & 4) >> 2)


ID = tuple(range(N))

S = perm_of(lambda a, b: (b, a))
C = perm_of(lambda a, b: (a ^ 7, b ^ 7))
I = perm_of(lambda a, b: (rev3(b), rev3(a)))
# line flips: hexagram lines 0..5; trigram a holds lines 0..2,
# trigram b lines 3..5 (each trigram's own bottom-to-top order)
FLIPS = []
for k in range(6):
    def make(k):
        def f(a, b):
            if k < 3:
                return flipbits(a, k), b
            return a, flipbits(b, k - 3)
        return f
    FLIPS.append(perm_of(make(k)))

# cyclic shift of the six hexagram lines: line k -> position k+1;
# crossing the lower/upper boundary swaps roles between trigrams
def rot_lines(a, b):
    bits = [(a >> k) & 1 for k in range(3)] + \
           [(b >> k) & 1 for k in range(3)]
    r = bits[1:] + bits[:1]           # line k -> position k+1
    na = r[0] | (r[1] << 1) | (r[2] << 2)
    nb = r[3] | (r[4] << 1) | (r[5] << 2)
    return na, nb


ROT = perm_of(rot_lines)


def compose(p_, q_):
    return tuple(p_[q_[i]] for i in range(N))


def order(p_):
    cur, k = ID, 0
    while True:
        cur = compose(p_, cur)
        k += 1
        if cur == ID:
            return k
        if k > 10000:
            raise AssertionError


def orbit_of(p_, start=0):
    seen, cur = set(), start
    while cur not in seen:
        seen.add(cur)
        cur = p_[cur]
    return seen


def sector_of(h):
    a, b = h
    return (a != KUN, b != KUN)


SECT = {(False, False): "ref", (True, False): "lower",
        (False, True): "upper", (True, True): "mixed"}

print("\noperation orders: S=%d C=%d I=%d ROT=%d"
      % (order(S), order(C), order(I), order(ROT)))
print("flip orders:", [order(f) for f in FLIPS])

# does ROT preserve the 1+7+7+49 sectors?
rot_sectors = {}
for i, h in enumerate(H):
    j = ROT[i]
    key = (SECT[sector_of(h)], SECT[sector_of(H[j])])
    rot_sectors[key] = rot_sectors.get(key, 0) + 1
print("ROT sector transitions (from->to: count):")
for k in sorted(rot_sectors):
    print("  ", k, rot_sectors[k])
assert rot_sectors == {
    ("ref", "ref"): 1,
    ("lower", "lower"): 3, ("lower", "upper"): 1,
    ("lower", "mixed"): 3,
    ("upper", "lower"): 1, ("upper", "upper"): 3,
    ("upper", "mixed"): 3,
    ("mixed", "lower"): 3, ("mixed", "upper"): 3,
    ("mixed", "mixed"): 43,
}

# group generated by {S,C,I,ROT} -- size via BFS (may be large; cap)
gens = [S, C, I, ROT] + FLIPS
inv = {g: tuple(g.index(i) for i in range(N)) for g in gens}
gens += list(inv.values())
group = {ID}
frontier = [ID]
while frontier and len(group) < 200000:
    p_ = frontier.pop()
    for g in gens:
        h = compose(g, p_)
        if h not in group:
            group.add(h)
            frontier.append(h)
assert len(group) == 768 and not frontier
print("\ngroup <S,C,I,ROT,flips> size:", len(group))

# character of ROT on R^64: trace = #fixed points
def trace(p_):
    return sum(1 for i in range(N) if p_[i] == i)

print("ROT fixed points:", trace(ROT),
      "-> permutation character value")

# permutation character of ROT and its powers
def power(p_, k):
    r = ID
    for _ in range(k):
        r = compose(p_, r)
    return r


tr = [trace(power(ROT, k)) for k in range(6)]
print("ROT power traces k=0..5:", tr)

# ---- orbit decomposition of <ROT> on the 64 hexagrams ----
seen = [False] * N
orbits = []
for i in range(N):
    if seen[i]:
        continue
    orb, cur = [], i
    while not seen[cur]:
        seen[cur] = True
        orb.append(cur)
        cur = ROT[cur]
    orbits.append(orb)
from collections import Counter
osize = Counter(len(o) for o in orbits)
print("\n<ROT> orbits:", len(orbits), "size distribution:",
      dict(sorted(osize.items())))
n6 = osize.get(6, 0)
print("free (size-6) orbits =", n6,
      "-> permutation rep contains", n6, "copies of the regular C6")

# ---- resolve the nine regular C6 copies by K'un-sector profile ----
# Each free orbit is a six-state coordinate subspace. Record its exact
# intersections with {reference, lower-only, upper-only, mixed}.
SECTOR_NAMES = ("ref", "lower", "upper", "mixed")
def sector_name(h):
    return SECT[sector_of(h)]

free_orbits = [o for o in orbits if len(o) == 6]
orbit_profiles = []
for number, orb in enumerate(free_orbits, start=1):
    states = [H[i] for i in orb]
    profile = tuple(sum(sector_name(h) == s for h in states)
                    for s in SECTOR_NAMES)
    orbit_profiles.append(profile)
    print(f"free orbit {number}:",
          " -> ".join(f"{NAME[a]}/{NAME[b]}" for a, b in states),
          "profile(ref,lower,upper,mixed) =", profile)

assert len(free_orbits) == 9
assert Counter(orbit_profiles) == Counter({
    (0, 3, 3, 0): 1,
    (0, 2, 2, 2): 1,
    (0, 1, 1, 4): 2,
    (0, 0, 0, 6): 5,
})

# There is exactly one free orbit lying wholly in the two axial 7-sectors.
axial_orbits = [
    (orb, profile) for orb, profile in zip(free_orbits, orbit_profiles)
    if profile[3] == 0
]
assert len(axial_orbits) == 1
AXIAL_ORBIT, AXIAL_PROFILE = axial_orbits[0]
assert AXIAL_PROFILE == (0, 3, 3, 0)

# The reference (K'un,K'un) is a fixed point, not part of any regular orbit.
kun_ref = IDX[(KUN, KUN)]
assert ROT[kun_ref] == kun_ref
assert all(kun_ref not in orb for orb in free_orbits)

# The regular orbit's six coordinate vectors are orthonormal in the
# standard permutation-space metric. ROT acts by the regular 6-cycle.
# This is an exact isometric C6 copy, but choosing among nine copies is
# noncanonical until extra geometric/sector data are imposed.
assert all(len(set(orb)) == 6 for orb in free_orbits)
assert order(ROT) == 6
assert power(ROT, 3) == S

# Exact real-isotypic multiplicities from the orbit decomposition:
# each length-d orbit contributes one copy of each real irrep occurring
# in the cyclic permutation representation on C6/C_{6/d}.
m_triv = len(orbits)
m_sign = sum(1 for orb in orbits if len(orb) in (2, 6))
m_w60 = sum(1 for orb in orbits if len(orb) == 6)
m_w120 = sum(1 for orb in orbits if len(orb) in (3, 6))
assert (m_triv, m_sign, m_w60, m_w120) == (14, 10, 9, 11)
assert m_triv + m_sign + 2*m_w60 + 2*m_w120 == 64
print("exact real C6 isotypic multiplicities:",
      f"{m_triv}*1 + {m_sign}*sign + {m_w60}*W60 + {m_w120}*W120")
print("unique purely axial regular orbit profile:", AXIAL_PROFILE)
print("unique purely axial orbit:",
      " -> ".join(f"{NAME[H[i][0]]}/{NAME[H[i][1]]}"
                  for i in AXIAL_ORBIT))

# isotypic multiplicities of R^64 under C6=<ROT>
# real irreps: triv [1]*6, sign [(-1)^k], W1=2cos(pi k/3),
# W2=2cos(2 pi k/3); for complex-type 2D irreps the real inner
# product gives TWICE the real multiplicity.
import math as _m
chi = {
    "triv": [1] * 6,
    "sign": [(-1) ** k for k in range(6)],
    "W1": [2 * _m.cos(_m.pi * k / 3) for k in range(6)],
    "W2": [2 * _m.cos(2 * _m.pi * k / 3) for k in range(6)],
}
mult = {}
for name, ch in chi.items():
    ip = sum(tr[k] * ch[k] for k in range(6)) / 6
    mult[name] = ip
    print(f"<{name}> raw inner product = {ip}")
# corrected multiplicities (halve the 2D ones)
m_triv = int(round(mult["triv"]))
m_sign = int(round(mult["sign"]))
m_w1 = int(round(mult["W1"] / 2))
m_w2 = int(round(mult["W2"] / 2))
print("isotypic decomposition R^64|_C6 =",
      f"{m_triv}*1 + {m_sign}*sign + {m_w1}*W1 + {m_w2}*W2",
      "dims:", m_triv + m_sign + 2 * m_w1 + 2 * m_w2)
print("regular rep copies inside:", min(m_triv, m_sign, m_w1, m_w2))
print("\nCONCLUSION: the hexagram line-rotation C6 contains the regular")
print("rep (hence a model of Gal(Q(kappa_7))) with multiplicity")
print(min(m_triv, m_sign, m_w1, m_w2), "-- non-unique; selection")
print("requires sector/metric data, not representation theory alone.")
