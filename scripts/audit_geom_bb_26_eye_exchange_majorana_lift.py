#!/usr/bin/env python3
"""Exact audit: binocular C2, channel swap, relative complex structure."""
from itertools import product


def eye(n):
    return tuple(tuple(int(i == j) for j in range(n)) for i in range(n))


def zeros(n):
    return tuple(tuple(0 for _ in range(n)) for _ in range(n))


def block(a, b, c, d):
    n=len(a)
    return tuple(tuple((a if i<n and j<n else b if i<n else c if j<n else d)[i if i<n else i-n][j if j<n else j-n]
                       for j in range(2*n)) for i in range(2*n))


def matmul(a,b):
    return tuple(tuple(sum(a[i][k]*b[k][j] for k in range(len(b)))
                       for j in range(len(b[0]))) for i in range(len(a)))


def transpose(a):
    return tuple(tuple(a[j][i] for j in range(len(a))) for i in range(len(a[0])))


def scale(a,k):
    return tuple(tuple(k*x for x in row) for row in a)


def det3(a):
    return (a[0][0]*(a[1][1]*a[2][2]-a[1][2]*a[2][1])
            -a[0][1]*(a[1][0]*a[2][2]-a[1][2]*a[2][0])
            +a[0][2]*(a[1][0]*a[2][1]-a[1][1]*a[2][0]))


def det_sign_perm(a):
    # Exact determinant sign for an orthogonal signed-permutation matrix.
    n=len(a)
    p=[]
    signs=[]
    for j in range(n):
        rows=[i for i in range(n) if a[i][j]]
        assert len(rows)==1 and abs(a[rows[0]][j])==1
        p.append(rows[0]); signs.append(a[rows[0]][j])
    inv=sum(p[i]>p[j] for i in range(n) for j in range(i+1,n))
    return (-1 if inv%2 else 1)*__import__("functools").reduce(lambda x,y:x*y,signs,1)


def mat6_blocks(a,b,c,d):
    n=3
    return tuple(
        tuple((a[i][j] if i<n and j<n else b[i][j-n] if i<n else c[i-n][j] if j<n else d[i-n][j-n])
              for j in range(2*n))
        for i in range(2*n)
    )


def j_matrix(q):
    return mat6_blocks(zeros(3), scale(transpose(q),-1), q, zeros(3))


def signed_permutation_matrices():
    out=[]
    for p in __import__("itertools").permutations(range(3)):
        for signs in product((-1,1), repeat=3):
            rows=[[0]*3 for _ in range(3)]
            for j,i in enumerate(p):
                rows[i][j]=signs[j]
            out.append(tuple(tuple(r) for r in rows))
    return tuple(out)


def audit():
    I=eye(3)
    Z=zeros(3)
    M9=((-1,-4,8),(-4,-7,-4),(8,-4,-1))
    # M=M9/9; all identities are checked after clearing denominators.
    assert matmul(transpose(M9),M9)==scale(I,81)
    assert det3(M9)==729
    assert matmul(M9,M9)==scale(I,81)
    assert sum(M9[i][i] for i in range(3))==-9

    Qb=((-1,0,0),(0,1,0),(0,0,-1))
    assert matmul(Qb,Qb)==I and det3(Qb)==1
    assert det3(M9)==729

    S0=mat6_blocks(Z,I,I,Z)
    S=mat6_blocks(Z,I,scale(I,-1),Z)
    I6=eye(6)
    minusI6=scale(I6,-1)
    assert matmul(S0,S0)==I6
    assert matmul(S,S)==minusI6
    assert det_sign_perm(S0)==-1
    assert det_sign_perm(S)==1

    # Diagonal geometric action in both Majorana channels.
    D=mat6_blocks(M9,Z,Z,M9)  # scaled by 9
    assert matmul(D,D)==scale(I6,81)
    JI=j_matrix(I)
    assert matmul(D,JI)==matmul(JI,D)

    # Compose the geometric pi-rotation in both channels with channel exchange.
    E0_9=matmul(D,S0)  # 9 * (D_M S0)
    E9=matmul(D,S)     # 9 * (D_M S)
    assert matmul(E0_9,E0_9)==scale(I6,81)
    assert matmul(E9,E9)==scale(minusI6,81)
    # Both conjugations at Q=I are checked after clearing denominators:
    # E0 J_I E0^{-1}=-J_I and E J_I E^{-1}=J_I.
    assert matmul(matmul(E0_9,JI),E0_9)==scale(JI,-81)
    assert matmul(matmul(E9,JI),E9)==scale(JI,-81)

    count=0
    for q in signed_permutation_matrices():
        J=j_matrix(q)
        Jt=j_matrix(transpose(q))
        # S^{-1}=-S because S^2=-I.
        Sinv=scale(S,-1)
        assert matmul(matmul(S,J),Sinv)==Jt
        assert matmul(matmul(S0,J),S0)==scale(Jt,-1)
        count+=1

    return {
        "status":"PASS",
        "tetrahedral_exchange_M_times_9":[list(r) for r in M9],
        "M_orthogonality_scaled":"M9^T M9 = 81 I",
        "M_determinant":"det(M9)=729, hence det(M)=1",
        "M_square":"M9^2 = 81 I",
        "M_trace":"-1",
        "D_M_order":"2",
        "D_M_preserves_J_I":True,
        "combined_plain_exchange_square":"I6",
        "combined_plain_exchange_determinant":-1,
        "combined_oriented_exchange_square":"-I6",
        "combined_oriented_exchange_determinant":1,
        "combined_exchange_Q_identity_checks":2,
        "plain_channel_swap_square":"I6",
        "plain_channel_swap_determinant":-1,
        "oriented_channel_swap_square":"-I6",
        "oriented_channel_swap_determinant":1,
        "relative_complex_structure_checks":count,
        "Q_domain":"48 signed permutation matrices in O(3)",
        "exact_integer_arithmetic":True,
    }


if __name__=="__main__":
    import json
    print(json.dumps(audit(),indent=2,sort_keys=True))
