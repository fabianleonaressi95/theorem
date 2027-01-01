#!/usr/bin/env python3
"""GEOM-BB-23: genuinely 2O-valued, non-flat Q6 edge connection.

All quaternion arithmetic is exact in Q(sqrt(2)); no floating-point values.
The connection has constant noncommuting 2O links h,k in the left 01-plane.
"""
from __future__ import annotations
from itertools import combinations, product
import json

ZERO=(0,0)
def pmul(a,b):
    x,y=a; u,v=b
    return (x*u+2*y*v, x*v+y*u)
def padd(*xs): return (sum(x[0] for x in xs),sum(x[1] for x in xs))
def pneg(x): return (-x[0],-x[1])
def qmul(a,b):
    w,x,y,z=a; W,X,Y,Z=b
    raw=(
      padd(pmul(w,W),pneg(pmul(x,X)),pneg(pmul(y,Y)),pneg(pmul(z,Z))),
      padd(pmul(w,X),pmul(x,W),pmul(y,Z),pneg(pmul(z,Y))),
      padd(pmul(w,Y),pneg(pmul(w,Z)) if False else pneg(pmul(x,Z)),pmul(y,W),pmul(z,X)),
      padd(pmul(w,Z),pmul(x,Y),pneg(pmul(y,X)),pmul(z,W)),
    )
    assert all(c%4==0 and d%4==0 for c,d in raw), raw
    return tuple((c//4,d//4) for c,d in raw)
def qinv(q):
    return (q[0],tuple(-v for v in q[1]),tuple(-v for v in q[2]),tuple(-v for v in q[3]))
def qneg(q): return tuple(pneg(c) for c in q)
ONE=((4,0),ZERO,ZERO,ZERO)
MINUS_ONE=((-4,0),ZERO,ZERO,ZERO)
E1=(ZERO,(4,0),ZERO,ZERO)
E2=(ZERO,ZERO,(4,0),ZERO)
E3=(ZERO,ZERO,ZERO,(4,0))

def build_2o():
    group=set()
    for axis in range(4):
        for sign in (-1,1):
            q=[ZERO]*4; q[axis]=(4*sign,0); group.add(tuple(q))
    for signs in product((-1,1),repeat=4):
        group.add(tuple((2*s,0) for s in signs))
    for a,b in combinations(range(4),2):
        for sa,sb in product((-1,1),repeat=2):
            q=[ZERO]*4; q[a]=(0,2*sa); q[b]=(0,2*sb); group.add(tuple(q))
    return tuple(sorted(group))
TWO_O=build_2o()
Q8={ONE,MINUS_ONE,E1,qneg(E1),E2,qneg(E2),E3,qneg(E3)}
assert len(TWO_O)==48 and len(Q8)==8

# h=(1+i)/sqrt(2), k=(1+j)/sqrt(2), in exact pair-over-4 notation.
H=((0,2),(0,2),ZERO,ZERO)
K=((0,2),ZERO,(0,2),ZERO)
CURVATURE=qmul(qmul(qmul(H,K),qinv(H)),qinv(K))
assert H in TWO_O and K in TWO_O and H not in Q8 and K not in Q8
assert qmul(H,K)!=qmul(K,H) and CURVATURE in TWO_O and CURVATURE not in Q8
def quaternion_order(q):
    value=ONE
    for n in range(1,49):
        value=qmul(value,q)
        if value==ONE: return n
    raise AssertionError("element order did not divide 48")
assert quaternion_order(H)==8 and quaternion_order(K)==8
assert quaternion_order(CURVATURE)==6

N=6
VERTICES=tuple(range(1<<N))
def cells(k):
    out=[]
    for free in combinations(range(N),k):
        fixed=[d for d in range(N) if d not in free]
        for bits in range(1<<len(fixed)):
            base=sum(((bits>>j)&1)<<d for j,d in enumerate(fixed))
            out.append((base,free))
    return tuple(out)
EDGES,FACES,CUBES=cells(1),cells(2),cells(3)
assert (len(EDGES),len(FACES),len(CUBES))==(192,240,160)

def link(channel,direction,base):
    if channel=="L" and direction==0: return H
    if channel=="L" and direction==1: return K
    return ONE

def old_B(channel,base,a,b):
    # The GEOM-BB-20 Q8-specific central 2-cochain.
    if channel=="L" and (a,b)==(0,1) and ((base>>2)&1): return MINUS_ONE
    if channel=="R" and (a,b)==(3,4) and ((base>>5)&1): return MINUS_ONE
    return ONE

def gauged_link(channel,direction,base,gauge):
    head=base|(1<<direction)
    return qmul(qmul(gauge[base],link(channel,direction,base)),qinv(gauge[head]))

def prodq(items):
    out=ONE
    for item in items: out=qmul(out,item)
    return out

def plaquette(channel,base,a,b,gauge=None):
    get=(lambda d,x:link(channel,d,x)) if gauge is None else (
      lambda d,x:gauged_link(channel,d,x,gauge))
    xa=base|(1<<a); xb=base|(1<<b)
    return prodq((get(a,base),get(b,xa),qinv(get(a,xb)),qinv(get(b,base))))

def cube_faces(channel,base,axes,gauge=None,apply_old_B=False):
    get=(lambda d,x:link(channel,d,x)) if gauge is None else (
      lambda d,x:gauged_link(channel,d,x,gauge))
    out=[]
    for position,missing in enumerate(axes):
        a,b=tuple(d for d in axes if d!=missing)
        for upper in (False,True):
            face_base=base|((1<<missing) if upper else 0)
            face=plaquette(channel,face_base,a,b,gauge)
            if upper:
                connector=get(missing,base)
                face=qmul(qmul(connector,face),qinv(connector))
            if apply_old_B: face=qmul(face,old_B(channel,face_base,a,b))
            sign=((-1)**position) if upper else -((-1)**position)
            out.append((sign,face))
    return tuple(out)

def bianchi(channel,base,axes,gauge=None,apply_old_B=False):
    return prodq(face if sign==1 else qinv(face)
                 for sign,face in cube_faces(channel,base,axes,gauge,apply_old_B))

def gauge_sample(sample,offset):
    return {v:TWO_O[(sample*7+v*13+offset)%48] for v in VERTICES}

def audit():
    raw=[]; twisted=[]
    for base,axes in CUBES:
        for channel in ("L","R"):
            raw.append(bianchi(channel,base,axes))
            twisted.append(bianchi(channel,base,axes,apply_old_B=True))
    assert all(x==ONE for x in raw)
    assert twisted.count(ONE)==304 and twisted.count(MINUS_ONE)==16
    curvature_faces=[]
    for base,free in FACES:
        a,b=free
        for channel in ("L","R"):
            p=plaquette(channel,base,a,b)
            if p!=ONE: curvature_faces.append((channel,base,free,p))
    assert len(curvature_faces)==16
    assert all(ch=="L" and free==(0,1) and p==CURVATURE
               for ch,base,free,p in curvature_faces)

    edge_checks=face_checks=transport_checks=bianchi_checks=0
    for sample in range(24):
        for channel,offset in (("L",1),("R",5)):
            gauge=gauge_sample(sample,offset)
            for base,free in EDGES:
                d=free[0]
                assert gauged_link(channel,d,base,gauge)==qmul(
                    qmul(gauge[base],link(channel,d,base)),qinv(gauge[base|(1<<d)]))
                edge_checks+=1
            for base,free in FACES:
                a,b=free
                expected=qmul(qmul(gauge[base],plaquette(channel,base,a,b)),qinv(gauge[base]))
                assert plaquette(channel,base,a,b,gauge)==expected
                face_checks+=1
            for base,axes in CUBES:
                original=cube_faces(channel,base,axes)
                transformed=cube_faces(channel,base,axes,gauge)
                for (_,f0),(_,f1) in zip(original,transformed):
                    assert f1==qmul(qmul(gauge[base],f0),qinv(gauge[base]))
                    transport_checks+=1
                assert bianchi(channel,base,axes,gauge)==ONE
                bianchi_checks+=1
    return {
      "audit":"GEOM_BB_23_GENUINE_2O_Q6_CURVATURE",
      "status":"PASS",
      "group":{"binary_octahedral_order":48,"h_order":8,"k_order":8,
               "h_and_k_noncommute":True},
      "connection":{
        "channel":"L","nontrivial_directions":[0,1],
        "link_values":"h=(1+i)/sqrt(2), k=(1+j)/sqrt(2), both in 2O\Q8",
        "curvature":"[h,k]=h k h^-1 k^-1",
        "curvature_exact_coordinates":"(1/2,1/2,-1/2,1/2)",
        "curvature_order":6,"nontrivial_plaquettes":16,
        "is_genuinely_2O_valued":True,"is_nonflat":True
      },
      "bianchi":{
        "uncorrected_checks":len(raw),"uncorrected_identity_checks":raw.count(ONE),
        "uncorrected_nonidentity":len(raw)-raw.count(ONE),
        "old_Q8_B_applied_checks":len(twisted),
        "old_Q8_B_identity_checks":twisted.count(ONE),
        "old_Q8_B_minus_one_defects":twisted.count(MINUS_ONE),
        "status":"EXACT_CERTIFICATE"
      },
      "2O_gauge_covariance":{
        "samples":24,"edge_checks":edge_checks,"face_checks":face_checks,
        "common_basepoint_face_checks":transport_checks,
        "bianchi_checks":bianchi_checks,"status":"EXACT_CERTIFICATE"
      },
      "BBGN":{"H":"vol_L-vol_R",
              "reason":"Ad(2O) is contained in SO(3), preserving channel volume forms.",
              "channel_exchange":"H maps to -H"},
      "epistemic":{
        "genuine_nonabelian_2O_edge_connection":"EXACT_CERTIFICATE",
        "nonflat_commutator_curvature_and_order_6":"EXACT_CERTIFICATE",
        "cubical_Bianchi_without_old_Q8_B":"EXACT_CERTIFICATE",
        "old_Q8_B_is_not_universal":"EXACT_CERTIFICATE",
        "2O_vertex_gauge_covariance":"EXACT_CERTIFICATE",
        "general_nonconstant_2O_connection_Bianchi_classification":"OPEN",
        "full_GL3_2_equivariance_in_fixed_Q6_chart":"OPEN",
        "B7_T381_chain_level_torsion_equivalence":"OPEN"
      }
    }

if __name__=="__main__":
    print(json.dumps(audit(),indent=2,sort_keys=True))
