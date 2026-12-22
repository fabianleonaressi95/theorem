#!/usr/bin/env python3
"""T303q: exact transport cocycle for the seven line-local Fano splittings."""
import itertools, json

BITS=(0,1)
POINTS=tuple(x for x in itertools.product(BITS,repeat=3) if x!=(0,0,0))
BASE=frozenset({(0,1,1),(1,0,1),(1,1,0)})
A=((2,2,-2),(2,-2,2),(0,0,0),(-2,2,2),(0,0,0),(0,0,0),(-2,-2,-2))
W=(-3,-3,4,-3,4,4,-3)

def rank_mod2(M):
    a=[list(r) for r in M]; r=0
    for c in range(3):
        p=next((i for i in range(r,3) if a[i][c]),None)
        if p is None: continue
        a[r],a[p]=a[p],a[r]
        for i in range(3):
            if i!=r and a[i][c]:
                a[i]=[x^y for x,y in zip(a[i],a[r])]
        r+=1
    return r

def all_gl():
    return tuple(sorted(M for z in itertools.product(BITS,repeat=9)
      for M in [tuple(tuple(z[3*i+j] for j in range(3)) for i in range(3))]
      if rank_mod2(M)==3))

def act(g,x):
    return tuple(sum(g[i][j]*x[j] for j in range(3))%2 for i in range(3))
def mul(g,h):
    return tuple(tuple(sum(g[i][k]*h[k][j] for k in range(3))%2
      for j in range(3)) for i in range(3))
def inv(g,G):
    I=((1,0,0),(0,1,0),(0,0,1))
    return next(h for h in G if mul(g,h)==I and mul(h,g)==I)
def line_image(g,L): return frozenset(act(g,x) for x in L)
def perm(g):
    return tuple(POINTS.index(act(g,x)) for x in POINTS)
def permute_vector(p,v): return tuple(v[p.index(i)] for i in range(7))
def mat_projector(p,base):
    # conjugate base matrix by the permutation matrix P: (P B P^T)[p(i),p(j)]=B[i,j]
    return tuple(tuple(base[p.index(i)][p.index(j)] for j in range(7)) for i in range(7))
def matmul(A,B):
    return tuple(tuple(sum(A[i][k]*B[k][j] for k in range(7)) for j in range(7)) for i in range(7))
def transpose(A): return tuple(zip(*A))
def mat_eq(A,B): return A==B
def base_projectors():
    panel=tuple(tuple(sum(A[i][k]*A[j][k] for k in range(3)) for j in range(7)) for i in range(7))
    # scaled by 1/16; use integer numerator, compare uniformly
    p1=tuple(tuple(W[i]*W[j] for j in range(7)) for i in range(7))
    # p2 projector numerator /3 on line: diagonal 2/3, off diagonal -1/3
    p2=tuple(tuple((2 if i==j else -1) if i<3 and j<3 else 0
                   for j in range(7)) for i in range(7))
    # Base line indices are [2,4,5] in POINTS ordering; construct directly below.
    ids=tuple(POINTS.index(x) for x in sorted(BASE))
    p2=tuple(tuple((2 if i==j else -1) if i in ids and j in ids else 0
                   for j in range(7)) for i in range(7))
    return panel,p1,p2

def audit():
    G=all_gl(); assert len(G)==168
    lines=tuple(sorted({frozenset((x,y,tuple(x[i]^y[i] for i in range(3))))
      for x in POINTS for y in POINTS if x!=y},key=lambda L:tuple(sorted(L))))
    assert len(lines)==7 and {line_image(g,BASE) for g in G}==set(lines)
    reps={L:next(g for g in G if line_image(g,BASE)==L) for L in lines}
    Pinv={g:inv(g,G) for g in G}
    # Base projectors: panel numerator /16; fixed-line numerator /84;
    # residual-plane numerator /3. Conjugation is exact integer arithmetic.
    BP,B1,B2=base_projectors()
    local={}
    for L,g in reps.items():
        p=perm(g)
        local[L]=(mat_projector(p,BP),mat_projector(p,B1),mat_projector(p,B2))
    transitions={}
    for L in lines:
        for M in lines:
            h=mul(reps[M],Pinv[reps[L]])
            assert line_image(h,L)==M
            transitions[L,M]=h
            ph=perm(h)
            for a in range(3):
                lhs=mat_projector(ph,local[L][a])
                assert lhs==local[M][a]
    # Strict cocycle identity for every ordered triple.
    triples=0
    for L in lines:
      for M in lines:
       for N in lines:
        assert mul(transitions[M,N],transitions[L,M])==transitions[L,N]
        triples+=1
    # Inverse and identity transitions.
    for L in lines:
        I=((1,0,0),(0,1,0),(0,0,1))
        assert transitions[L,L]==I
        for M in lines:
            assert mul(transitions[M,L],transitions[L,M])==I
    # Product group: two independent channel transports. The 49 local pairs
    # have pairwise transitions and the same strict cocycle law.
    pairs=tuple(itertools.product(lines,repeat=2))
    assert len(pairs)==49
    pair_trans={}
    for x in pairs:
      for y in pairs:
        pair_trans[x,y]=(transitions[x[0],y[0]],transitions[x[1],y[1]])
    pair_triples=0
    for x in pairs:
      for y in pairs:
       for z in pairs:
        a,b=pair_trans[x,y]; c,d=pair_trans[y,z]
        assert mul(c,a)==pair_trans[x,z][0]
        assert mul(d,b)==pair_trans[x,z][1]
        pair_triples+=1
    # Channel exchange reverses the order of the two independent components.
    for x in pairs:
      for y in pairs:
        assert pair_trans[(x[1],x[0]),(y[1],y[0])] == (
          pair_trans[x,y][1],pair_trans[x,y][0])
    # Each line stabilizer has 24 elements; changes of representative are
    # right multiplication by that stabilizer, i.e. a local gauge change.
    stab_sizes=[]
    for L in lines:
        stab=[g for g in G if line_image(g,L)==L]
        stab_sizes.append(len(stab))
    assert set(stab_sizes)=={24}
    return {
      "audit":"T303Q_FANO_LOCAL_TRANSPORT_COCYCLE","status":"PASS",
      "base_group":{"GL(3,2)_order":168,"Fano_lines":7,
        "line_stabilizer_orders":sorted(set(stab_sizes))},
      "single_channel_transport":{
        "ordered_line_transitions":49,"projector_equivariance_checks":49*3,
        "triple_cocycle_checks":triples,"inverse_checks":49,
        "law":"T(N<-M) T(M<-L) = T(N<-L)",
        "construction":"g_N g_M^{-1} relative to fixed canonical representatives",
        "projectors":"panel, fixed line, residual 2-plane all transported exactly"},
      "two_channel_transport":{
        "ordered_local_pair_labels":49,"ordered_pair_transitions":2401,
        "pair_triple_cocycle_checks":pair_triples,
        "channel_swap_compatibility":True,
        "law":"(T_L,T_R) transports independently in GL(3,2)_L x GL(3,2)_R"},
      "gauge":{
        "representative_change":"g_L -> g_L s_L with s_L in Stab(L) ~= S4",
        "effect":"local panel bases may change; orthogonal projectors are unchanged",
        "interpretation":"strict cocycle for fixed representatives; gauge-covariant family under representative changes"},
      "epistemic":{
        "finite_transport_and_cocycle":"EXACT_FINITE_GROUP_CERTIFICATE",
        "projector_transport":"EXACT_INTEGER_MATRIX_CERTIFICATE",
        "continuous_Jitterbug_path":"OPEN",
        "physical_spin_or_holonomy":"OPEN"}
    }

if __name__=="__main__": print(json.dumps(audit(),indent=2,sort_keys=True))
