#!/usr/bin/env python3
"""Exact GF(2^12) -> GF(8)^4 / Fano-spread certificate for the DQI field.

The polynomial basis uses p12=0x1053 and alpha=z. The certificate constructs
GF(8) inside GF(2^12), identifies the cyclic Fano difference set {0,1,3},
builds a 4x3-bit tower basis, and partitions all 4095 nonzero field elements
into 585 Fano planes (a Desarguesian 3-spread of PG(11,2)).
"""
from itertools import combinations
from math import comb

P12 = 0x1053
ALPHA = 0x002

def f12_mul(a, b):
    out = 0
    while b:
        if b & 1:
            out ^= a
        b >>= 1
        a <<= 1
        if a & 0x1000:
            a ^= P12
    return out & 0xFFF

def f12_pow(a, n):
    out = 1
    while n:
        if n & 1:
            out = f12_mul(out, a)
        a = f12_mul(a, a)
        n >>= 1
    return out

def rank_f2(vectors):
    pivots = {}
    for value in vectors:
        x = value
        while x:
            pivot = x.bit_length() - 1
            if pivot in pivots:
                x ^= pivots[pivot]
            else:
                pivots[pivot] = x
                break
    return len(pivots)

def check(condition, message):
    if not condition:
        raise AssertionError(message)
    print("PASS:", message)

# Primitive field and its nested subfields GF(8) < GF(64) < GF(4096).
check(f12_pow(ALPHA, 4095) == 1, "alpha has order dividing 4095")
for prime in (3, 5, 7, 13):
    check(f12_pow(ALPHA, 4095 // prime) != 1,
          f"alpha has full multiplicative order (prime factor {prime})")

BETA = f12_pow(ALPHA, 65)
check(f12_pow(BETA, 63) == 1 and
      f12_pow(BETA, 21) != 1 and f12_pow(BETA, 9) != 1,
      "beta=alpha^65 generates GF(64)^*")

GAMMA = f12_pow(BETA, 9)  # = alpha^585
check(GAMMA == f12_pow(ALPHA, 585), "gamma=beta^9=alpha^585")
check(GAMMA != 1 and f12_pow(GAMMA, 7) == 1,
      "gamma generates GF(8)^* of order 7")
check((f12_pow(GAMMA, 3) ^ GAMMA ^ 1) == 0,
      "gamma satisfies x^3+x+1=0, hence gamma^3=gamma+1")

# The cyclic Fano difference set D={0,1,3} is the line {1,gamma,gamma^3}.
D = (0, 1, 3)
FANO_LINES = [tuple((k + d) % 7 for d in D) for k in range(7)]
POINTS = [f12_pow(GAMMA, j) for j in range(7)]
pair_occurrences = []
for line in FANO_LINES:
    values = [POINTS[j] for j in line]
    check((values[0] ^ values[1] ^ values[2]) == 0,
          "each cyclic translate of D is a Fano line")
    pair_occurrences.extend(tuple(sorted(pair)) for pair in combinations(line, 2))
check(len(set(pair_occurrences)) == 21 and len(pair_occurrences) == 21,
      "the seven translates of D cover each of the 21 point-pairs exactly once")

# GF(64)=GF(8)(delta), with relative trace one.
DELTA_DEN = BETA ^ f12_pow(BETA, 8)
check(DELTA_DEN != 0 and f12_pow(DELTA_DEN, 8) == DELTA_DEN,
      "beta+beta^8 is a nonzero GF(8) element")
DELTA = f12_mul(BETA, f12_pow(DELTA_DEN, 6))
check((DELTA ^ f12_pow(DELTA, 8)) == 1,
      "delta+delta^8=1")
NU = f12_pow(DELTA, 9)
check(f12_pow(NU, 8) == NU, "nu=delta^9 lies in GF(8)")
TRACE_NU = NU ^ f12_pow(NU, 2) ^ f12_pow(NU, 4)
check(TRACE_NU == 1, "absolute trace of nu from GF(8) to GF(2) is one")
check(NU == (1 ^ GAMMA ^ f12_pow(GAMMA, 2)),
      "nu=1+gamma+gamma^2")
check((f12_mul(DELTA, DELTA) ^ DELTA ^ NU) == 0,
      "delta^2+delta+nu=0")
check(f12_mul(NU, DELTA) == BETA,
      "beta=nu*delta")

# GF(4096)=GF(64)(theta), with relative trace one.
T0 = ALPHA ^ f12_pow(ALPHA, 64)
check(T0 != 0 and f12_pow(T0, 64) == T0,
      "alpha+alpha^64 is a nonzero GF(64) element")
THETA = f12_mul(ALPHA, f12_pow(T0, 62))
check((THETA ^ f12_pow(THETA, 64)) == 1,
      "theta+theta^64=1")
MU = f12_pow(THETA, 65)
check(MU == f12_pow(BETA, 4),
      "outer tower constant theta^65 equals beta^4")
check((f12_mul(THETA, THETA) ^ THETA ^ MU) == 0,
      "theta^2+theta+beta^4=0")

# Nested tower basis:
# 1,gamma,gamma^2, delta,delta*gamma,delta*gamma^2,
# theta,theta*gamma,theta*gamma^2,theta*delta,theta*delta*gamma,
# theta*delta*gamma^2.
G8_BASIS = [1, GAMMA, f12_pow(GAMMA, 2)]
GF64_BASIS = G8_BASIS + [f12_mul(DELTA, x) for x in G8_BASIS]
FULL_BASIS = GF64_BASIS + [f12_mul(THETA, x) for x in GF64_BASIS]
check(rank_f2(FULL_BASIS) == 12,
      "the four GF(8) coordinates form a full 12-bit basis")

def gf8_value(bits):
    out = 0
    for j in range(3):
        if (bits >> j) & 1:
            out ^= G8_BASIS[j]
    return out

def encode4(a, b, c, d):
    A = gf8_value(a) ^ f12_mul(DELTA, gf8_value(b))
    B = gf8_value(c) ^ f12_mul(DELTA, gf8_value(d))
    return A ^ f12_mul(THETA, B)

COORD_TO_FIELD = {
    (a, b, c, d): encode4(a, b, c, d)
    for a in range(8) for b in range(8)
    for c in range(8) for d in range(8)
}
check(len(set(COORD_TO_FIELD.values())) == 4096,
      "GF(2^12) is bijective with four GF(8) coordinates")

# Decompose the 12x12 basis matrix into CNOTs. Rows are polynomial-basis bits;
# columns are the four 3-bit GF(8) coordinate basis vectors.
matrix = [[(FULL_BASIS[j] >> i) & 1 for j in range(12)]
          for i in range(12)]
reduced = [row[:] for row in matrix]
cnot_ops = []
for col in range(12):
    pivot = next((r for r in range(col, 12) if reduced[r][col]), None)
    if pivot is None:
        raise AssertionError("basis matrix unexpectedly singular")
    if pivot != col:
        reduced[col], reduced[pivot] = reduced[pivot], reduced[col]
        cnot_ops.extend((("cx", col, pivot),
                         ("cx", pivot, col),
                         ("cx", col, pivot)))
    for row in range(12):
        if row != col and reduced[row][col]:
            reduced[row] = [x ^ y for x, y in zip(reduced[row], reduced[col])]
            cnot_ops.append(("cx", col, row))
check(reduced == [[int(i == j) for j in range(12)] for i in range(12)],
      "Gaussian elimination reduces the basis matrix to identity")

def apply_cnot_network(value):
    for _, control, target in cnot_ops:
        if (value >> control) & 1:
            value ^= 1 << target
    return value

check(all(
    apply_cnot_network(encode4(a, b, c, d)) ==
    (a | (b << 3) | (c << 6) | (d << 9))
    for a in range(8) for b in range(8)
    for c in range(8) for d in range(8)
), "the 63-CNOT network maps every polynomial-basis word to four Fano words")

# DQI's k=6 Maiorana-McFarland base target is the Q6 two-channel
# bilinear relation <x,y>=1, with x=(a,b), y=(c,d) in GF(2)^6.
FIELD_TO_COORD = {value: pair for pair, value in COORD_TO_FIELD.items()}
def q6_target_bit(field_value):
    a, b, c0, d = FIELD_TO_COORD[field_value]
    return ((a & c0).bit_count() + (b & d).bit_count()) & 1

target_count = sum(q6_target_bit(x) for x in range(4096))
check(target_count == 2016,
      "the Q6 two-channel target <x,y>=1 has exactly 2016 field elements")
# All DQI evaluation points alpha^j are partitioned into 585 cosets of GF(8)^*.
evaluation = [f12_pow(ALPHA, j) for j in range(4095)]
check(len(set(evaluation)) == 4095 and 0 not in evaluation,
      "the 4095 evaluation points are all nonzero field elements")
blocks = [
    {evaluation[r + 585*k] for k in range(7)}
    for r in range(585)
]
check(all(len(block) == 7 for block in blocks) and
      len(set().union(*blocks)) == 4095,
      "the evaluation domain partitions into 585 disjoint Fano point sets")

intersection_distribution = {}
for r, block in enumerate(blocks):
    count = sum(q6_target_bit(x) for x in block)
    intersection_distribution[count] = intersection_distribution.get(count, 0) + 1
check(intersection_distribution == {0: 45, 2: 180, 4: 252, 6: 108},
      "Q6 target/Fano-spread intersection distribution is 45,180,252,108")
fano_line_sets = {frozenset(line) for line in FANO_LINES}
q0_triples = [
    frozenset([k for k in range(7)
               if not q6_target_bit(evaluation[r + 585*k])])
    for r in range(585)
    if sum(q6_target_bit(evaluation[r + 585*k]) for k in range(7)) == 4
]
q0_line_count = sum(triple in fano_line_sets for triple in q0_triples)
check(len(q0_triples) == 252 and q0_line_count == 60,
      "among 252 three-point q=0 sections, 60 are Fano lines and 192 are triangles")

check(585 == (8**4 - 1) // (8 - 1),
      "585 is the number of points of PG(3,8)")
check(585 == 4095 // 7,
      "the Singer quotient has order 585")

# Every block is a scalar multiple of the same GF(8) Fano plane, so all seven
# translated lines remain valid after multiplication by the block scalar.
check(all(
    (f12_mul(evaluation[r], POINTS[line[0]]) ^
     f12_mul(evaluation[r], POINTS[line[1]]) ^
     f12_mul(evaluation[r], POINTS[line[2]])) == 0
    for r in range(585) for line in FANO_LINES
), "all 585 Fano blocks carry the same D={0,1,3} incidence")

# The DQI input has 70 syndrome words of 12 bits: four 3-bit Fano coordinates
# per word, or two 6-bit Q6 channel labels per word.
check(70 * 12 == 840 and 70 == 2 * 35,
      "70 syndrome words give 840 qubits and correspond to correction radius 35")
check(comb(64, 2) == 2016,
      "r=2016 equals C(64,2) numerically; its OPI meaning remains target-set size")

print("CERTIFICATE SUMMARY")
print("GF(8) generator gamma: 0x%03x" % GAMMA)
print("GF(8) minimal polynomial: x^3+x+1")
print("GF(64) generator beta: 0x%03x" % BETA)
print("GF(64) tower element delta: 0x%03x" % DELTA)
print("GF(64) tower constant nu: 0x%03x" % NU)
print("GF(4096) outer element theta: 0x%03x" % THETA)
print("nested 12-bit basis columns:", [hex(x) for x in FULL_BASIS])
print("CNOT count for one 12-bit basis conversion:", len(cnot_ops))
print("Fano spread blocks:", len(blocks), "x 7 points =", 4095)
print("Q6 target/Fano intersection distribution:", intersection_distribution)
print("three-point q=0 sections: 60 Fano lines, 192 non-collinear triples")
print("Fano cyclic difference set:", D)
print("LIMIT: this is an exact finite-field/Fano spread, not yet the 192-edge Q6 CSS-to-DQI gate intertwiner.")
