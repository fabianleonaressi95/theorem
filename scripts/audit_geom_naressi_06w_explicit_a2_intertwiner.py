#!/usr/bin/env python3
"""Exact quotient-basis intertwiner: 06T Fano H1 -> 06U A2 module."""
from itertools import product
I3=(1,2,4)
L={1,2,3}
def act_cols(A,x):
    y=0
    for i in range(3):
        if (x>>i)&1: y ^= A[i]
    return y
def compose_cols(A,B):
    return tuple(act_cols(A,b) for b in B)
def order_cols(A):
    x=I3
    for n in range(1,169):
        x=compose_cols(A,x)
        if x==I3: return n
    raise AssertionError("order not found")
def inv_cols(A):
    x=I3
    for _ in range(order_cols(A)-1): x=compose_cols(A,x)
    return x
def act_rows(M,x):
    return sum(((M[r]&x).bit_count()&1)<<r for r in range(3))
def split(q):
    lam=q.bit_count()&1
    return (lam,(q&1)^lam,((q>>2)&1)^lam)
def join(v):
    lam,a,b=v
    return (lam^a)|((lam^a^b)<<1)|((lam^b)<<2)
def split_action(M):
    cols=[]
    for j in range(3):
        v=tuple(1 if i==j else 0 for i in range(3))
        cols.append(split(act_rows(M,join(v))))
    return tuple(tuple(cols[j][i] for j in range(3)) for i in range(3))
def mat2(A,B):
    return tuple(tuple(sum(A[i][k]*B[k][j] for k in range(2))&1 for j in range(2)) for i in range(2))
def generated_group(gens):
    group={((1,0),(0,1))}
    todo=list(group)
    while todo:
        A=todo.pop()
        for B in gens:
            C=mat2(A,B)
            if C not in group:
                group.add(C); todo.append(C)
    return group
def main():
    A_R=(3,1,4); A_S=(1,3,4)
    assert {act_cols(A_R,x) for x in L}==L
    assert {act_cols(A_S,x) for x in L}==L
    assert order_cols(A_R)==3 and order_cols(A_S)==2
    assert compose_cols(compose_cols(A_S,A_R),A_S)==inv_cols(A_R)
    M_R=(4,1,2); M_S=(2,1,4)
    assert act_rows(M_R,7)==7 and act_rows(M_S,7)==7
    assert split_action(M_R)==((1,0,0),(0,0,1),(0,1,1))
    assert split_action(M_S)==((1,0,0),(0,1,1),(0,0,1))
    R=((0,1),(1,1)); S=((1,1),(0,1))
    assert mat2(R,R)==((1,1),(1,0))
    assert mat2(mat2(R,R),R)==((1,0),(0,1))
    assert mat2(S,S)==((1,0),(0,1))
    assert mat2(mat2(S,R),S)==mat2(R,R)
    assert len(generated_group((R,S)))==6
    for q in range(8): assert join(split(q))==q
    for lam,a,b in product(range(2),repeat=3):
        assert split(join((lam,a,b)))==(lam,a,b)
    print("left Fano A_R columns:",A_R,"order",order_cols(A_R))
    print("left Fano A_S columns:",A_S,"order",order_cols(A_S))
    print("06T induced H1 M_R rows:",M_R)
    print("06T induced H1 M_S rows:",M_S)
    print("quotient map q -> (lambda=q1+q2+q3,a=q1+lambda,b=q3+lambda)")
    print("inverse (lambda,a,b) -> (lambda+a,lambda+a+b,lambda+b)")
    print("split action R:",split_action(M_R))
    print("split action S:",split_action(M_S))
    print("A2 restriction R:",R,"S:",S)
    print("SRS=R^-1; R^3=S^2=I; generated group order 6: PASS")
    print("EXACT_CERTIFICATE: canonical 06T quotient action intertwines with 06U A2 module")
if __name__=="__main__": main()
