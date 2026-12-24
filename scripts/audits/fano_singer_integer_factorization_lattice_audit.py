#!/usr/bin/env python3
"""Standard-library audit for the integer parametrization of C7 intertwiners.

The proof of completeness is algebraic and is recorded in the accompanying
Markdown note. This executable checks the three cyclic difference vectors,
the parametrized equations on a finite exhaustive box, and the support of
the previously displayed b=0 solution.
"""
from itertools import product

N = 7
SHIFTS = (0, 1, 3)
EXPECTED_X = (
    (0, 0, 0, 0, 0, 0, 0),
    (-1, 0, 1, -1, 1, -1, 1),
    (-1, 0, 0, 0, 1, -1, 1),
)

def delta(d, target):
    return int(d == target)

def check_x(s, x):
    return all(x[d] + x[(d + 1) % N] == delta(d, s) - delta(d, 0)
               for d in range(N))

for s, x in zip(SHIFTS, EXPECTED_X):
    assert check_x(s, x)

# Exhaustively check the parametrization on all b in {-1,0,1}^7.
tested = 0
for s, x in zip(SHIFTS, EXPECTED_X):
    for b in product((-1, 0, 1), repeat=N):
        t = tuple(b[d] + x[d] for d in range(N))
        e = tuple(delta(d, 0) - b[d] - b[(d + 1) % N]
                  for d in range(N))
        for d in range(N):
            assert e[d] + t[d] + t[(d + 1) % N] == delta(d, s)
            assert e[d] + b[d] + b[(d + 1) % N] == delta(d, 0)
        tested += 1

# b=0 is the displayed solution; count nonzero cyclic coefficients.
support = 0
for x in EXPECTED_X:
    b = (0,) * N
    t = x
    e = tuple(delta(d, 0) for d in range(N))
    support += sum(v != 0 for v in e)
    support += sum(v != 0 for v in t)
    support += sum(v != 0 for v in b)

assert support == 13
assert 7 * support == 91
print("PASS: integer C7 factorization parametrization")
print("checked 3 * 3^7 =", tested, "finite parameter choices")
print("b=0 solution: 13 nonzero cyclic coefficients; 91 matrix entries")
print("minimum support remains OPEN")
