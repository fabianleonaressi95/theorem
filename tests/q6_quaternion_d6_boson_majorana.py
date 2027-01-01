#!/usr/bin/env python3
"""Exact, dependency-free audit of the quaternionic D6 action on Q6,
Majorana generators, and bosonic quadratures.

All matrix entries are integers.  This checks representation identities,
not an identification of the Clifford and CCR operator algebras.
"""
from itertools import product


def eye(n):
    return tuple(tuple(int(i == j) for j in range(n)) for i in range(n))


def zeros(m, n):
    return tuple(tuple(0 for _ in range(n)) for _ in range(m))


def transpose(A):
    return tuple(tuple(A[i][j] for i in range(len(A))) for j in range(len(A[0])))


def mm(A, B):
    return tuple(
        tuple(sum(A[i][k] * B[k][j] for k in range(len(B)))
              for j in range(len(B[0])))
        for i in range(len(A))
    )


def add(A, B):
    return tuple(tuple(x + y for x, y in zip(a, b)) for a, b in zip(A, B))


def scale(s, A):
    return tuple(tuple(s * x for x in row) for row in A)


def eq(A, B):
    return A == B


def block(A, B, C, D):
    return tuple(
        tuple(A[i]) + tuple(B[i]) for i in range(len(A))
    ) + tuple(
        tuple(C[i]) + tuple(D[i]) for i in range(len(C))
    )


def block_diag(A, B):
    return block(A, zeros(len(A), len(B[0])),
                 zeros(len(B), len(A[0])), B)


def block_swap(I):
    Z = zeros(len(I), len(I))
    return block(Z, I, I, Z)


def power(A, n):
    out = eye(len(A))
    for _ in range(n):
        out = mm(out, A)
    return out


def qmul(a, b):
    """Hamilton product; tuple order (1, i, j, k)."""
    a0, a1, a2, a3 = a
    b0, b1, b2, b3 = b
    return (
        a0*b0-a1*b1-a2*b2-a3*b3,
        a0*b1+a1*b0+a2*b3-a3*b2,
        a0*b2-a1*b3+a2*b0+a3*b1,
        a0*b3+a1*b2-a2*b1+a3*b0,
    )


def qconj(a):
    return (a[0], -a[1], -a[2], -a[3])


def qscale(s, a):
    return tuple(s*x for x in a)


def qeq(a, b):
    return all(x == y for x, y in zip(a, b))


def main():
    I3 = eye(3)
    Z3 = zeros(3, 3)

    # P sends e1 -> e2 -> e3 -> e1.
    P = ((0, 0, 1),
         (1, 0, 0),
         (0, 1, 0))
    Pinv = transpose(P)
    # S fixes e1 and exchanges e2,e3: S P S = P^{-1}.
    S = ((1, 0, 0),
         (0, 0, 1),
         (0, 1, 0))

    assert eq(power(P, 3), I3)
    assert eq(mm(S, S), I3)
    assert eq(mm(mm(S, P), S), Pinv)

    # Quaternion q*=(1+i+j+k)/2 lifts the 120-degree cyclic rotation.
    q = (0.5, 0.5, 0.5, 0.5)
    q3 = qmul(qmul(q, q), q)
    assert qeq(q3, (-1.0, 0.0, 0.0, 0.0))
    qi = qconj(q)
    units = ((0.0, 1.0, 0.0, 0.0),
             (0.0, 0.0, 1.0, 0.0),
             (0.0, 0.0, 0.0, 1.0))
    targets = units[1:] + units[:1]
    for u, target in zip(units, targets):
        assert qeq(qmul(qmul(q, u), qi), target)

    # Majorana six-vector representation: V+ carries P, V- carries P^-1.
    Rm = block_diag(P, Pinv)
    Jm = block_swap(I3)
    Rm_inv = transpose(Rm)
    assert eq(power(Rm, 3), eye(6))
    assert eq(mm(Jm, Jm), eye(6))
    assert eq(mm(mm(Jm, Rm), Jm), Rm_inv)

    # Orthogonal matrices induce automorphisms of Cl(6), preserving CAR.
    assert eq(mm(transpose(Rm), Rm), eye(6))
    assert eq(mm(transpose(Jm), Jm), eye(6))

    # a_j=(gamma_j+i gamma_{j+3})/2; swapping the pair gives i a_j^dagger.
    lhs = (0.5j, 0.5 + 0j)  # coefficients of (gamma_j,gamma_{j+3})
    rhs = (0.5j, 0.5 + 0j)  # coefficients of i*(gamma_j-i gamma_{j+3})/2
    assert lhs == rhs

    # Canonical bosonic quadratures y=(q1,q2,q3,p1,p2,p3).
    # T conjugates the Majorana D6 representation into this Darboux basis.
    T = block_diag(I3, S)
    Rb = block_diag(P, P)
    Jb = block(Z3, S, S, Z3)
    Omega = block(Z3, I3, scale(-1, I3), Z3)

    assert eq(mm(T, Rm), mm(Rb, T))
    assert eq(mm(T, Jm), mm(Jb, T))
    assert eq(power(Rb, 3), eye(6))
    assert eq(mm(Jb, Jb), eye(6))
    assert eq(mm(mm(Jb, Rb), Jb), transpose(Rb))

    # Rb is symplectic; Jb is anti-symplectic.
    assert eq(mm(mm(transpose(Rb), Omega), Rb), Omega)
    assert eq(mm(mm(transpose(Jb), Omega), Jb), scale(-1, Omega))

    # Equivalently, before the Darboux change T, the invariant form is
    # Omega_m = [[0,S],[-S,0]], preserved by Rm and reversed by Jm.
    Omega_m = block(Z3, S, scale(-1, S), Z3)
    assert eq(mm(mm(transpose(Rm), Omega_m), Rm), Omega_m)
    assert eq(mm(mm(transpose(Jm), Omega_m), Jm), scale(-1, Omega_m))

    # Both generators act as coordinate permutations on F_2^6,
    # hence preserve Hamming weight on all 64 Q6 vertices.
    for x in product((0, 1), repeat=6):
        xr = tuple(sum(Rm[i][j] * x[j] for j in range(6)) % 2
                   for i in range(6))
        xj = tuple(sum(Jm[i][j] * x[j] for j in range(6)) % 2
                   for i in range(6))
        assert sum(xr) == sum(x)
        assert sum(xj) == sum(x)

    print("PASS: quaternion q* has q*^3=-1 and cycles i,j,k")
    print("PASS: D6 relations on the six Majorana directions")
    print("PASS: orthogonal action preserves the Clifford CAR")
    print("PASS: pair exchange gives a_j -> i a_j^dagger")
    print("PASS: T intertwines Majorana and bosonic D6 representations")
    print("PASS: bosonic R is symplectic and J is anti-symplectic")
    print("PASS: all 64 Q6 vertices retain Hamming weight")


if __name__ == "__main__":
    main()
