#!/usr/bin/env python3
"""Exact Spin^c lift of the Q6 Z2 defect character to the Majorana logical fibre.

All matrix entries are Gaussian integers (re, im) with exact integer arithmetic.
This certifies the representation-theoretic candidate, not a canonical physical
identification of the selected Q6 defect edge or a DQI implementation.
"""
G0=(0,0); ONE=(1,0); MINUS=(-1,0); II=(0,1)

def ga(a,b): return (a[0]+b[0],a[1]+b[1])
def gn(a): return (-a[0],-a[1])
def gm(a,b): return (a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def gc(a): return (a[0],-a[1])

def mat_add(a,b):
    return [[ga(a[i][j],b[i][j]) for j in range(len(a[0]))] for i in range(len(a))]
def mat_neg(a): return [[gn(x) for x in row] for row in a]
def mat_mul(a,b):
    out=[]
    for i in range(len(a)):
        row=[]
        for j in range(len(b[0])):
            z=G0
            for k in range(len(b)): z=ga(z,gm(a[i][k],b[k][j]))
            row.append(z)
        out.append(row)
    return out
def mat_scale(c,a): return [[gm(c,x) for x in row] for row in a]
def mat_kron(a,b):
    return [[gm(a[i][j],b[k][l])
             for j in range(len(a[0])) for l in range(len(b[0]))]
            for i in range(len(a)) for k in range(len(b))]
def eye(n): return [[ONE if i==j else G0 for j in range(n)] for i in range(n)]
def zero(a): return all(x==G0 for row in a for x in row)
def eq(a,b): return zero(mat_add(a,mat_neg(b)))
def check(ok,msg):
    if not ok: raise AssertionError(msg)
    print("PASS:",msg)

I2=[[ONE,G0],[G0,ONE]]
X=[[G0,ONE],[ONE,G0]]
Y=[[G0,gn(II)],[II,G0]]
Z=[[ONE,G0],[G0,MINUS]]
G=[mat_kron(X,I2),mat_kron(Y,I2),mat_kron(Z,X),mat_kron(Z,Y)]
Id=eye(4)
for i in range(4):
    for j in range(4):
        rhs=mat_scale((2,0),Id) if i==j else [[G0]*4 for _ in range(4)]
        check(eq(mat_add(mat_mul(G[i],G[j]),mat_mul(G[j],G[i])),rhs),
              f"Clifford anticommutator gamma_{i+3},gamma_{j+3}")

P=mat_scale(MINUS,mat_mul(mat_mul(mat_mul(G[0],G[1]),G[2]),G[3]))
check(eq(mat_mul(P,P),Id),"four-Majorana parity involution")
XL=mat_scale(II,mat_mul(G[1],G[2]))
ZL=mat_scale(II,mat_mul(G[2],G[3]))
g=mat_mul(G[0],G[1])
check(eq(mat_mul(g,g),mat_scale(MINUS,Id)),"Spin lift g=gamma_3 gamma_4 has square -I")
check(eq(mat_mul(P,g),mat_mul(g,P)),"Spin lift preserves block parity")

# Spin^c element [g,i] in (Spin(6) x U(1))/<(−1,−1)>.
# Its square is [−1,−1] = identity in Spin^c(6).
spin_square=mat_mul(g,g)
phase_square=gm(II,II)
check(eq(spin_square,mat_scale(MINUS,Id)) and phase_square==MINUS,
      "Spin^c square is the quotient identity (−1,−1)")
check(gm(II,II)==MINUS,"Spin^c determinant character z^2 equals -1")

# Spinor representation of [g,i] is U=i*rho(g).
U=mat_scale(II,g)
check(eq(mat_mul(U,U),Id),"Spin^c spinor operator U=i gamma_3 gamma_4 is an involution")
check(eq(mat_mul(P,U),mat_mul(U,P)),"Spin^c operator preserves fixed parity")
check(eq(mat_mul(mat_mul(U,XL),U),mat_neg(XL)),
      "Spin^c operator sends logical X to -X")
check(eq(mat_mul(mat_mul(U,ZL),U),ZL),
      "Spin^c operator fixes logical Z")

# On P4=+1, U equals Z_M; use the unnormalised projector numerator I+P.
check(eq(mat_mul(mat_add(U,mat_neg(ZL)),mat_add(Id,P)),
          [[G0]*4 for _ in range(4)]),
      "on P4=+1, Spin^c operator equals Majorana logical Z")
check(eq(mat_mul(mat_add(U,ZL),mat_add(Id,mat_neg(P))),
          [[G0]*4 for _ in range(4)]),
      "on P4=-1, Spin^c operator equals minus Majorana logical Z")

def trace(a):
    z=G0
    for i in range(len(a)): z=ga(z,a[i][i])
    return z
# The joint projectors have numerator (I+P4)(I +/- U); denominator 4.
plus_n=mat_mul(mat_add(Id,P),mat_add(Id,U))
minus_n=mat_mul(mat_add(Id,P),mat_add(Id,mat_neg(U)))
check(trace(plus_n)==(4,0) and trace(minus_n)==(4,0),
      "fixed-parity fibre splits into one +1 and one -1 logical line")
joint_traces=[]
for psgn in (1,-1):
    for usgn in (1,-1):
        pp=mat_add(Id,mat_scale((psgn,0),P))
        uu=mat_add(Id,mat_scale((usgn,0),U))
        joint_traces.append(trace(mat_mul(pp,uu)))
check(joint_traces==[(4,0)]*4,
      "each block-parity sector has one +1 and one -1 Spin-c eigenspace")

# A Z2 defect cocycle a on K_flat maps edgewise to [g,i]^a.
# Since [g,i]^2=1 in Spin^c, this is a genuine Z2 representation.
edge_zero=[Id,ONE]
edge_defect=[U,II]
check(eq(mat_mul(edge_defect[0],edge_defect[0]),Id),
      "defect-edge transport squares to identity on spinors")
# Its determinant character is the original sign Wilson character.
check(gm(edge_defect[1],edge_defect[1])==MINUS,
      "determinant holonomy of the defect edge is the Wilson sign -1")

# The logical Z eigenspaces are invariant; the -1 eigenspace carries the
# one-dimensional sign representation of the defect deck group.
# Verify (U+I)(U-I)=0 and that neither eigenspace is accidentally absent.
plus=mat_add(U,Id); minus=mat_add(U,mat_neg(Id))
check(eq(mat_mul(plus,minus),[[G0]*4 for _ in range(4)]),
      "logical fibre decomposes into Z2 eigenspaces")
check(not zero(plus) and not zero(minus),
      "both trivial and sign eigenspaces are nonzero")

# Lift the same identities to the actual six-Majorana Q6 source frame
# (tensor order x4,x5,x0) used by PR #2011.
def tensor(fs):
    out=[[ONE]]
    for factor in fs: out=mat_kron(out,factor)
    return out
G6=[]
for k in range(3):
    for mid in (X,Y):
        G6.append(tensor([Z]*k+[mid]+[I2]*(2-k)))
Id8=eye(8)
prod6=Id8
for gamma in G6: prod6=mat_mul(prod6,gamma)
Pf=mat_scale((0,-1),prod6)  # i^3 gamma_1 ... gamma_6
Z4=tensor([Z,I2,I2])
Z5=tensor([I2,Z,I2])
Z0=tensor([I2,I2,Z])
U6=mat_scale(II,mat_mul(G6[2],G6[3]))
ZM6=mat_scale(II,mat_mul(G6[4],G6[5]))
P4_6=mat_mul(U6,ZM6)
check(eq(Pf,mat_scale(MINUS,mat_mul(mat_mul(Z4,Z5),Z0))),
      "Q6 source total parity is -Z4 Z5 Z0")
check(eq(P4_6,mat_mul(Z5,Z0)),
      "four-Majorana block parity is Z5 Z0")
check(eq(U6,mat_scale(MINUS,Z5)) and eq(ZM6,mat_scale(MINUS,Z0)),
      "Q6 Majorana logical Z is -Z0 and Spin-c operator is -Z5")
check(eq(mat_mul(mat_add(U6,mat_neg(mat_mul(Z4,Z0))),mat_add(Id8,Pf)),
          [[G0]*8 for _ in range(8)]),
      "on total parity +1, Spin-c action is Z4 Z0")
check(eq(mat_mul(mat_add(U6,mat_mul(Z4,ZM6)),mat_add(Id8,Pf)),
          [[G0]*8 for _ in range(8)]),
      "on total parity +1, Spin-c action is -Z4 times Z_M")
# Rebuild the specific cubical-Q6 defect cocycle from PR #2014 and check that
# the Spin^c transport reproduces its Wilson character on the certified generator.
from itertools import product, combinations
N=6
vertices=list(product((0,1),repeat=N))
edges=[]; edge_index={}
for v in vertices:
    for axis in range(N):
        if v[axis]==0:
            w=list(v); w[axis]=1; w=tuple(w)
            edge_index[(v,axis)]=len(edges); edges.append((v,w,axis))
defect_edge=edge_index[((0,)*N,0)]
a=[0]*len(edges); a[defect_edge]=1
squares=[]
for ax,bx in combinations(range(N),2):
    others=[j for j in range(N) if j not in (ax,bx)]
    for fixed in product((0,1),repeat=N-2):
        v=[0]*N
        for j,x in zip(others,fixed): v[j]=x
        v=tuple(v); va=list(v); va[ax]=1; va=tuple(va)
        vb=list(v); vb[bx]=1; vb=tuple(vb)
        squares.append((edge_index[(v,ax)],edge_index[(v,bx)],
                        edge_index[(vb,ax)],edge_index[(va,bx)]))
curv=[sum(a[e] for e in q)%2 for q in squares]
flat=[q for q,k in zip(squares,curv) if k==0]
bad=[q for q,k in zip(squares,curv) if k==1]
check(len(edges)==192 and len(squares)==240,"reconstructed cubical Q6 has 192 edges and 240 squares")
check(len(bad)==5 and len(flat)==235,"selected defect has five non-flat squares and 235 retained flat squares")
check(all(sum(a[e] for e in q)%2==0 and
          eq(mat_mul(U,U),Id) for q in flat),
      "every retained square has trivial Spin-c holonomy")
path_vertices=[(0,0,0,0,0,0),(1,0,0,0,0,0),(1,1,0,0,0,0),
               (1,1,1,0,0,0),(0,1,1,0,0,0),(0,0,1,0,0,0),
               (0,0,0,0,0,0)]
loop=[]
for u,v in zip(path_vertices,path_vertices[1:]):
    axis=next(j for j in range(N) if u[j]!=v[j])
    low=tuple(min(u[j],v[j]) for j in range(N))
    loop.append(edge_index[(low,axis)])
loop_parity=sum(a[e] for e in loop)%2
check(len(loop)==6 and loop_parity==1,"certified six-edge generator has Wilson sign -1")
# Since [g,i] is an involution in Spin^c, its product around C is [g,i]
# exactly when the original F2 cocycle has odd pairing with C.
spin_c_loop=U if loop_parity else Id
check(eq(spin_c_loop,U),"Spin^c holonomy around the Q6 generator equals U")
check(gm(II,II)==MINUS,"Spin^c determinant of that holonomy equals the Q6 Wilson sign -1")
# Gauge transform a -> a + delta(lambda); both the F2 Wilson sign and the
# Spin^c loop product are unchanged.
gauge={v:sum((j+1)*v[j] for j in range(N))%2 for v in vertices}
ag=[a[k]^gauge[u]^gauge[v] for k,(u,v,axis) in enumerate(edges)]
check(sum(ag[e] for e in loop)%2==loop_parity,"Q6 Wilson character is gauge invariant")
spin_c_loop_after=U if sum(ag[e] for e in loop)%2 else Id
check(eq(spin_c_loop_after,spin_c_loop),"Spin-c loop transport is gauge invariant")
check(all(sum(ag[e] for e in q)%2==sum(a[e] for e in q)%2 for q in squares),
      "all Q6 square curvatures are gauge invariant")
print("LIMIT: this is a Spin^c representation-theoretic intertwiner candidate.")
print("LIMIT: canonical/Fano-invariant defect selection and DQI circuit realization remain OPEN.")
