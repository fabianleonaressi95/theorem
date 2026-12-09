#!/usr/bin/env python3
"""Exact rational audit of f(L_red) and the canonical three-phase C3 Laplacian."""
from fractions import Fraction as Q

def matmul(A, B):
    return [[sum(A[i][k] * B[k][j] for k in range(len(B)))
             for j in range(len(B[0]))] for i in range(len(A))]

def madd(A, B):
    return [[A[i][j] + B[i][j] for j in range(len(A[0]))]
            for i in range(len(A))]

def mscale(c, A):
    return [[c * x for x in row] for row in A]

def eye(n):
    return [[Q(int(i == j)) for j in range(n)] for i in range(n)]

def zeros(n, m):
    return [[Q(0) for _ in range(m)] for _ in range(n)]

def f(x):
    return Q(1, 2) + Q(x, 120) + Q(x*x, 240)

# Reduced operator and interpolation values.
Lred = [[Q(0), Q(0), Q(0)],
        [Q(0), Q(4), Q(0)],
        [Q(0), Q(0), Q(6)]]
assert [f(x) for x in (0, 4, 6)] == [Q(1,2), Q(3,5), Q(7,10)]

I = eye(3)
L2 = matmul(Lred, Lred)
P0 = madd(madd(I, mscale(Q(-5,12), Lred)), mscale(Q(1,24), L2))
P4 = madd(mscale(Q(3,4), Lred), mscale(Q(-1,8), L2))
P6 = madd(mscale(Q(-1,3), Lred), mscale(Q(1,12), L2))
Ps = [P0, P4, P6]
for i, P in enumerate(Ps):
    assert matmul(P, P) == P
    for j, Qp in enumerate(Ps):
        if i != j:
            assert matmul(P, Qp) == zeros(3,3)
assert madd(madd(P0, P4), P6) == I

# C3 cyclic edge incidence: B^T B = 3I - J.
B = [[Q(1), Q(-1), Q(0)],
     [Q(0), Q(1), Q(-1)],
     [Q(-1), Q(0), Q(1)]]
L3 = matmul([[B[j][i] for j in range(3)] for i in range(3)], B)
J = [[Q(1) for _ in range(3)] for _ in range(3)]
assert L3 == [[Q(3)*Q(int(i == j))-Q(1) for j in range(3)] for i in range(3)]

Pcm = mscale(Q(1,3), J)
Pbal = madd(I, mscale(Q(-1,3), J))
assert matmul(Pcm, Pcm) == Pcm
assert matmul(Pbal, Pbal) == Pbal
assert matmul(Pcm, Pbal) == zeros(3,3)
assert madd(Pcm, Pbal) == I
assert matmul(L3, Pcm) == zeros(3,3)
assert matmul(L3, Pbal) == mscale(Q(3), Pbal)

# Functional calculus: f(0)=1/2, f(3)=9/16.
fL3 = madd(mscale(Q(1,2), Pcm), mscale(f(3), Pbal))
assert f(3) == Q(9,16)

# Soccer-ball angle-defect and count identities.
V, E, Faces = 60, 90, 32
defect = 360 - (108 + 2*120)
assert defect == 12
assert V*defect == 720
assert V-E+Faces == 2
assert 2*V == 120 and 4*V == 240

print("PASS: exact reduced-spectrum interpolation and projectors")
print("PASS: C3 phase Laplacian spectrum {0,3,3}; balanced eigenvalue 3")
print("PASS: f(L_C3) has common-mode 1/2 and balanced-mode 9/16")
print("PASS: soccer-ball 12-degree defects sum to 720 degrees = 4*pi")
print("NOTE: C3 spectrum {0,3,3} is not {0,4,6}; no Maxwell identification is assumed.")
