#!/usr/bin/env python3
"""Exact Gaussian-integer audit of the even Spin lift on a four-Majorana logical fibre.

The test distinguishes the odd one-Majorana Pin reflection from the even
two-Majorana Spin lift. It certifies the candidate logical Z action on the
fixed-parity four-Majorana block; it does not identify a physical Möbiuson.
"""
I = 1j
I2 = [[1+0j,0j],[0j,1+0j]]
X = [[0j,1+0j],[1+0j,0j]]
Y = [[0j,-1j],[1j,0j]]
Z = [[1+0j,0j],[0j,-1+0j]]

def mm(a,b):
    return [[sum(a[i][k]*b[k][j] for k in range(len(b)))
             for j in range(len(b[0]))] for i in range(len(a))]

def add(a,b):
    return [[a[i][j]+b[i][j] for j in range(len(a[0]))]
            for i in range(len(a))]

def sc(c,a):
    return [[c*x for x in row] for row in a]

def dag(a):
    return [[a[j][i].conjugate() for j in range(len(a))]
            for i in range(len(a[0]))]

def kron(a,b):
    return [[a[i][j]*b[k][l]
             for j in range(len(a[0])) for l in range(len(b[0]))]
            for i in range(len(a)) for k in range(len(b))]

def zero(a):
    return all(x == 0 for row in a for x in row)

def eq(a,b):
    return zero(add(a,sc(-1,b)))

def eye(n):
    return [[complex(i==j) for j in range(n)] for i in range(n)]

def check(ok, message):
    if not ok:
        raise AssertionError(message)
    print("PASS:", message)

# Four-Majorana Jordan-Wigner frame (gamma_3,...,gamma_6).
G = [
    kron(X,I2),
    kron(Y,I2),
    kron(Z,X),
    kron(Z,Y),
]
Id = eye(4)
for i in range(4):
    for j in range(4):
        target = sc(2,Id) if i == j else [[0j]*4 for _ in range(4)]
        check(eq(add(mm(G[i],G[j]),mm(G[j],G[i])),target),
              f"Clifford relation {i+3},{j+3}")

# Fixed four-Majorana parity P = -gamma_3 gamma_4 gamma_5 gamma_6.
P = sc(-1,mm(mm(mm(G[0],G[1]),G[2]),G[3]))
check(eq(mm(P,P),Id), "four-Majorana parity squares to identity")
for k,g in enumerate(G):
    check(eq(mm(P,g),sc(-1,mm(g,P))),
          f"parity anticommutes with gamma_{k+3}")

# Existing logical Pauli pair from Q6 dossier/PR #2011.
XL = sc(I,mm(G[1],G[2]))  # i gamma_4 gamma_5
ZL = sc(I,mm(G[2],G[3]))  # i gamma_5 gamma_6
check(eq(mm(XL,XL),Id) and eq(mm(ZL,ZL),Id),
      "logical Pauli operators square to identity")
check(eq(add(mm(XL,ZL),mm(ZL,XL)),[[0j]*4 for _ in range(4)]),
      "logical Pauli operators anticommute")

# Odd Pin generator: exchanges the two parity sectors.
r = G[0]
check(eq(mm(r,r),Id), "one-Majorana Pin generator squares to +I")
check(eq(mm(P,r),sc(-1,mm(r,P))),
      "one-Majorana Pin generator reverses fermion parity")

# Even Spin lift g = gamma_3 gamma_4; it preserves parity but has square -I.
g = mm(G[0],G[1])
check(eq(mm(g,g),sc(-1,Id)), "even Spin lift gamma_3 gamma_4 squares to -I")
check(eq(mm(P,g),mm(g,P)), "even Spin lift preserves fixed parity")

# Projective/quantum-gate representative h = i gamma_3 gamma_4.
h = sc(I,g)
check(eq(dag(h),h) and eq(mm(h,h),Id),
      "phase-adjusted even lift is Hermitian and squares to +I")

# The Q6 logical pair transforms as Z: X -> -X, Z -> Z.
check(eq(mm(mm(h,XL),h),sc(-1,XL)),
      "even lift conjugates logical X to -X")
check(eq(mm(mm(h,ZL),h),ZL),
      "even lift fixes logical Z")

# On the P=+1 subspace, h is exactly the existing logical Z operator.
Pi_plus_numerator = add(Id,P)
check(eq(mm(add(h,sc(-1,ZL)),Pi_plus_numerator),[[0j]*4 for _ in range(4)]),
      "phase-adjusted Spin lift equals logical Z on the even-parity fibre")

print("LIMIT: this is an exact four-Majorana representation certificate;")
print("LIMIT: identifying the Q6 defect Wilson loop with this Spin holonomy remains OPEN.")
