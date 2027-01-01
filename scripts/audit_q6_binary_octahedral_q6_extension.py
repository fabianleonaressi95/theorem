#!/usr/bin/env python3
"""GEOM-BB-22: exact binary-octahedral extension of the Q8 Q6 gauge lift.

Coordinates are exact pairs (a,b) representing (a+b*sqrt(2))/4.
No floating-point arithmetic is used.
"""
from __future__ import annotations
from itertools import combinations, permutations, product
import json

ZERO=(0,0)
def pmul(a,b):
    x,y=a; u,v=b
    return (x*u+2*y*v, x*v+y*u)
def padd(*xs):
    return (sum(x[0] for x in xs),sum(x[1] for x in xs))
def pneg(x): return (-x[0],-x[1])

def qmul(a,b):
    w,x,y,z=a; W,X,Y,Z=b
    raw=(
      padd(pmul(w,W),pneg(pmul(x,X)),pneg(pmul(y,Y)),pneg(pmul(z,Z))),
      padd(pmul(w,X),pmul(x,W),pmul(y,Z),pneg(pmul(z,Y))),
      padd(pmul(w,Y),pneg(pmul(x,Z)),pmul(y,W),pmul(z,X)),
      padd(pmul(w,Z),pmul(x,Y),pneg(pmul(y,X)),pmul(z,W)),
    )
    assert all(c%4==0 and d%4==0 for c,d in raw), raw
    return tuple((c//4,d//4) for c,d in raw)

def qinv(q):
    return (q[0], tuple(-v for v in q[1]), tuple(-v for v in q[2]), tuple(-v for v in q[3]))

def qadd(*qs):
    return tuple(padd(*(q[i] for q in qs)) for i in range(4))

def qneg(q): return tuple(pneg(x) for x in q)

ONE=((4,0),ZERO,ZERO,ZERO)
MINUS_ONE=((-4,0),ZERO,ZERO,ZERO)
E1=(ZERO,(4,0),ZERO,ZERO)
E2=(ZERO,ZERO,(4,0),ZERO)
E3=(ZERO,ZERO,ZERO,(4,0))

def build_2o():
    group=set()
    # Q8: eight integral unit quaternions.
    for axis in range(4):
        for sign in (-1,1):
            q=[ZERO]*4; q[axis]=(4*sign,0); group.add(tuple(q))
    # 16 Hurwitz half-integral units.
    for signs in product((-1,1), repeat=4):
        group.add(tuple((2*s,0) for s in signs))
    # 24 edge-type units: two coordinates +/-sqrt(2)/2.
    for a,b in combinations(range(4),2):
        for sa,sb in product((-1,1), repeat=2):
            q=[ZERO]*4; q[a]=(0,2*sa); q[b]=(0,2*sb); group.add(tuple(q))
    return tuple(sorted(group))

TWO_O=build_2o()
Q8={ONE,MINUS_ONE,E1,qneg(E1),E2,qneg(E2),E3,qneg(E3)}
assert len(TWO_O)==48 and len(Q8)==8

def conj(q,x): return qmul(qmul(q,x),qinv(q))

def axis_image(q,axis):
    basis=(E1,E2,E3)[axis]
    out=conj(q,basis)
    assert all(c in ((-4,0),ZERO,(4,0)) for c in out)
    nz=[(i,c) for i,c in enumerate(out[1:]) if c!=ZERO]
    assert len(nz)==1 and out[0]==ZERO
    return nz[0][0], 1 if nz[0][1]==(4,0) else -1

def rotation_matrix(q):
    cols=[axis_image(q,i) for i in range(3)]
    rows=[]
    for r in range(3):
        rows.append(tuple(cols[c][1] if cols[c][0]==r else 0 for c in range(3)))
    return tuple(rows)

def det3(m):
    return (m[0][0]*(m[1][1]*m[2][2]-m[1][2]*m[2][1])
          -m[0][1]*(m[1][0]*m[2][2]-m[1][2]*m[2][0])
          +m[0][2]*(m[1][0]*m[2][1]-m[1][1]*m[2][0]))

def line_permutation(m):
    # Four body diagonals, represented by sign triples modulo overall sign.
    lines=((1,1,1),(1,1,-1),(1,-1,1),(1,-1,-1))
    images=[]
    for v in lines:
        w=tuple(sum(m[r][c]*v[c] for c in range(3)) for r in range(3))
        if w[0]<0: w=tuple(-x for x in w)
        images.append(lines.index(w))
    return tuple(images)

def verify_group():
    members=set(TWO_O)
    closure=0
    for a in TWO_O:
        assert qmul(a,qinv(a))==ONE
        for b in TWO_O:
            assert qmul(a,b) in members
            closure+=1
    assert all(qmul(a,b)==qmul(b,a) for a in Q8 for b in TWO_O if a in (ONE,MINUS_ONE))
    assert all(conj(g,q) in Q8 for g in TWO_O for q in Q8)
    center=[g for g in TWO_O if all(qmul(g,h)==qmul(h,g) for h in TWO_O)]
    matrices={rotation_matrix(g) for g in TWO_O}
    assert len(center)==2 and set(center)=={ONE,MINUS_ONE}
    assert len(matrices)==24 and all(det3(m)==1 for m in matrices)
    perms={line_permutation(m) for m in matrices}
    assert len(perms)==24
    kernel=[g for g in TWO_O if rotation_matrix(g)==((1,0,0),(0,1,0),(0,0,1))]
    assert set(kernel)=={ONE,MINUS_ONE}
    return {
      "order":len(TWO_O),"closure_products":closure,
      "Q8_normal_subgroup_order":len(Q8),
      "Q8_normality_checks":len(TWO_O)*len(Q8),
      "center_order":len(center),
      "adjoint_image_order":len(matrices),
      "adjoint_kernel_order":len(kernel),
      "SO3_image_is_proper_octahedral":True,
      "induced_action_on_four_body_diagonals_order":len(perms),
      "quotient_2O_by_center":"S4",
      "extension":"1 -> {+/-1} -> 2O -> S4 -> 1",
    }

# The following lattice checks use the already-defined Q8 connection and
# central face correction from GEOM-BB-20, but permit arbitrary 2O vertex gauges.
# Self-contained Q6 cell and Q8 background definitions.  This audit is
# executable as a file (python scripts/...) without importing a sibling script.
from itertools import combinations as _combinations

QI=(1,0,0,0)
QNEG_I=(-1,0,0,0)
Q_I=(0,1,0,0)
Q_J=(0,0,1,0)
Q_K=(0,0,0,1)
CHANNELS={"L":(0,1,2),"R":(3,4,5)}
NEXT={0:1,1:2,2:0,3:4,4:5,5:3}
LIFTS={"L":(Q_I,Q_J,Q_K),"R":(Q_I,Q_J,Q_K)}
VERTICES=tuple(range(64))

def _cells(k):
    out=[]
    for free in _combinations(range(6),k):
        fixed=[d for d in range(6) if d not in free]
        for bits in range(1 << len(fixed)):
            base=sum(((bits>>j)&1)<<d for j,d in enumerate(fixed))
            out.append((base,free))
    return tuple(out)

EDGES,FACES,CUBES=_cells(1),_cells(2),_cells(3)

def q8_link(channel,direction,base):
    axes=CHANNELS[channel]
    if direction not in axes or not ((base >> NEXT[direction]) & 1):
        return QI
    return LIFTS[channel][axes.index(direction)]

def q8_B(channel,base,a,b):
    if channel=="L" and (a,b)==(0,1) and ((base>>2)&1): return QNEG_I
    if channel=="R" and (a,b)==(3,4) and ((base>>5)&1): return QNEG_I
    return QI

def lift_q8(q):
    return tuple((4*c,0) for c in q)

def link(channel,direction,base):
    return lift_q8(q8_link(channel,direction,base))

def B(channel,base,a,b):
    return lift_q8(q8_B(channel,base,a,b))

def gauged_link(channel,direction,base,gauge):
    head=base|(1<<direction)
    return qmul(qmul(gauge[base],link(channel,direction,base)),qinv(gauge[head]))

def prodq(items):
    out=ONE
    for item in items: out=qmul(out,item)
    return out

def plaquette(channel,base,a,b,gauge=None):
    get=(lambda d,x: link(channel,d,x)) if gauge is None else (
        lambda d,x: gauged_link(channel,d,x,gauge))
    xa=base|(1<<a); xb=base|(1<<b)
    return prodq((get(a,base),get(b,xa),qinv(get(a,xb)),qinv(get(b,base))))

def cube_faces(channel,base,axes,gauge=None,corrected=False):
    get=(lambda d,x: link(channel,d,x)) if gauge is None else (
        lambda d,x: gauged_link(channel,d,x,gauge))
    out=[]
    for position,missing in enumerate(axes):
        a,b=tuple(d for d in axes if d!=missing)
        for upper in (False,True):
            face_base=base|((1<<missing) if upper else 0)
            h=plaquette(channel,face_base,a,b,gauge)
            if upper:
                connector=get(missing,base)
                h=qmul(qmul(connector,h),qinv(connector))
            if corrected: h=qmul(h,B(channel,face_base,a,b))
            sign=((-1)**position) if upper else -((-1)**position)
            out.append((sign,h))
    return tuple(out)

def bianchi(channel,base,axes,gauge=None,corrected=False):
    faces=cube_faces(channel,base,axes,gauge,corrected)
    return prodq(h if sign==1 else qinv(h) for sign,h in faces)

def gauge_sample(sample,offset):
    return {v:TWO_O[(sample*7+v*13+offset)%48] for v in VERTICES}

def audit():
    group=verify_group()
    edge_checks=face_checks=transport_checks=bianchi_checks=0
    for sample in range(24):
        for ch,offset in (("L",1),("R",5)):
            gauge=gauge_sample(sample,offset)
            for base,free in EDGES:
                d=free[0]
                expected=qmul(qmul(gauge[base],link(ch,d,base)),qinv(gauge[base|(1<<d)]))
                assert gauged_link(ch,d,base,gauge)==expected
                edge_checks+=1
            for base,free in FACES:
                a,b=free
                expected=qmul(qmul(gauge[base],plaquette(ch,base,a,b)),qinv(gauge[base]))
                assert plaquette(ch,base,a,b,gauge)==expected
                face_checks+=1
            for base,axes in CUBES:
                original=cube_faces(ch,base,axes,corrected=True)
                transformed=cube_faces(ch,base,axes,gauge,corrected=True)
                for (_,h0),(_,h1) in zip(original,transformed):
                    assert h1==qmul(qmul(gauge[base],h0),qinv(gauge[base]))
                    transport_checks+=1
                assert bianchi(ch,base,axes,gauge,corrected=True)==ONE
                bianchi_checks+=1
    return {
      "audit":"GEOM_BB_22_BINARY_OCTAHEDRAL_Q6_EXTENSION",
      "status":"PASS","binary_octahedral_group":group,
      "2O_vertex_gauge_extension":{
        "samples":24,"edge_covariance_checks":edge_checks,
        "face_holonomy_covariance_checks":face_checks,
        "common_basepoint_face_checks":transport_checks,
        "corrected_cubical_Bianchi_checks":bianchi_checks,
        "base_connection_remains_Q8_valued":True,
        "transformed_links_take_values_in":"2O",
        "status":"EXACT_CERTIFICATE"
      },
      "BBGN":{
        "H":"vol_L-vol_R",
        "reason":"The adjoint image is contained in SO(3), preserving each channel volume form.",
        "channel_exchange":"H maps to -H"
      },
      "epistemic":{
        "finite_binary_octahedral_group_and_double_cover":"EXACT_CERTIFICATE",
        "Q8_normality_and_2O_adjoint_S4_action":"EXACT_CERTIFICATE",
        "2O_vertex_gauge_covariance_of_Q8_corrected_Q6_connection":"EXACT_CERTIFICATE",
        "genuinely_2O_valued_nonflat_edge_connection":"OPEN",
        "full_GL3_2_equivariance_in_fixed_Q6_chart":"OPEN",
        "B7_T381_chain_level_torsion_equivalence":"OPEN"
      }
    }

if __name__=="__main__":
    print(json.dumps(audit(),indent=2,sort_keys=True))
