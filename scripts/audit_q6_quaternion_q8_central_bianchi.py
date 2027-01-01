#!/usr/bin/env python3
"""GEOM-BB-20: quaternionic Q8 lift and central Z2 correction on Q6.

Exact arithmetic in Hamilton's quaternion algebra. The SO(3) V4 links lift
to Q8 in SU(2); the lift has a central -1 cubical Bianchi defect on the
two channel-internal 3-cells. An explicit central Z2 plaquette 2-cochain
cancels that defect without changing the projected SO(3) connection.
"""
from __future__ import annotations
from itertools import combinations
import json

I = (1, 0, 0, 0)
NEG_I = (-1, 0, 0, 0)
Q_I = (0, 1, 0, 0)
Q_J = (0, 0, 1, 0)
Q_K = (0, 0, 0, 1)
Q8 = (I, NEG_I, Q_I, (0,-1,0,0), Q_J, (0,0,-1,0), Q_K, (0,0,0,-1))
N = 6
CHANNELS = {"L": (0,1,2), "R": (3,4,5)}
NEXT = {0:1, 1:2, 2:0, 3:4, 4:5, 5:3}
LIFTS = {"L": (Q_I,Q_J,Q_K), "R": (Q_I,Q_J,Q_K)}
VERTICES = tuple(range(1 << N))

def mul(a,b):
    w,x,y,z=a; W,X,Y,Z=b
    return (w*W-x*X-y*Y-z*Z,
            w*X+x*W+y*Z-z*Y,
            w*Y-x*Z+y*W+z*X,
            w*Z+x*Y-y*X+z*W)

def inv(a):
    return (a[0],-a[1],-a[2],-a[3])

def prod(items):
    out=I
    for item in items: out=mul(out,item)
    return out

def cells(k):
    out=[]
    for free in combinations(range(N),k):
        fixed=[d for d in range(N) if d not in free]
        for bits in range(1 << len(fixed)):
            base=sum(((bits>>j)&1)<<d for j,d in enumerate(fixed))
            out.append((base,free))
    return tuple(out)

EDGES, FACES, CUBES = cells(1), cells(2), cells(3)
assert (len(VERTICES),len(EDGES),len(FACES),len(CUBES))==(64,192,240,160)

def link(channel,direction,base):
    axes=CHANNELS[channel]
    if direction not in axes or not ((base >> NEXT[direction]) & 1):
        return I
    return LIFTS[channel][axes.index(direction)]

def gauged_link(channel,direction,base,gauge):
    head=base | (1 << direction)
    return mul(mul(gauge[base],link(channel,direction,base)),inv(gauge[head]))

def plaquette(channel,base,a,b,gauge=None):
    get=(lambda d,x: link(channel,d,x)) if gauge is None else (
         lambda d,x: gauged_link(channel,d,x,gauge))
    xa=base | (1<<a); xb=base | (1<<b)
    return prod((get(a,base),get(b,xa),inv(get(a,xb)),inv(get(b,base))))

def central_2cochain(channel,base,a,b):
    # dB=-1 on the unique channel-internal 3-direction cube; dB=+1
    # on every other cubical 3-cell. The value is central in Q8.
    if channel=="L" and (a,b)==(0,1) and ((base>>2)&1): return NEG_I
    if channel=="R" and (a,b)==(3,4) and ((base>>5)&1): return NEG_I
    return I

def cube_faces(channel,base,axes,gauge=None,corrected=False):
    get=(lambda d,x: link(channel,d,x)) if gauge is None else (
         lambda d,x: gauged_link(channel,d,x,gauge))
    out=[]
    for position,missing in enumerate(axes):
        a,b=tuple(d for d in axes if d!=missing)
        for upper in (False,True):
            face_base=base | ((1<<missing) if upper else 0)
            h=plaquette(channel,face_base,a,b,gauge)
            if upper:
                connector=get(missing,base)
                h=mul(mul(connector,h),inv(connector))
            if corrected:
                h=mul(h,central_2cochain(channel,face_base,a,b))
            sign=((-1)**position) if upper else -((-1)**position)
            out.append((sign,h))
    return tuple(out)

def bianchi(channel,base,axes,gauge=None,corrected=False):
    faces=cube_faces(channel,base,axes,gauge,corrected)
    return prod(h if sign==1 else inv(h) for sign,h in faces)

def gauge_sample(sample,offset):
    return {v:Q8[(sample*(3+offset)+v*(5+offset)+offset)%8]
            for v in VERTICES}

def audit():
    raw=CounterLike()
    fixed=CounterLike()
    for base,axes in CUBES:
        for ch in ("L","R"):
            raw.add(bianchi(ch,base,axes))
            fixed.add(bianchi(ch,base,axes,corrected=True))
    assert raw.count(NEG_I)==16 and raw.count(I)==304 and raw.total==320
    assert fixed.count(I)==320 and fixed.total==320

    edge_checks=face_checks=transport_checks=bianchi_checks=0
    for sample in range(24):
        for ch,offset in (("L",1),("R",5)):
            gauge=gauge_sample(sample,offset)
            for base,free in EDGES:
                d=free[0]
                expected=mul(mul(gauge[base],link(ch,d,base)),
                             inv(gauge[base|(1<<d)]))
                assert gauged_link(ch,d,base,gauge)==expected
                edge_checks+=1
            for base,free in FACES:
                a,b=free
                expected=mul(mul(gauge[base],plaquette(ch,base,a,b)),
                             inv(gauge[base]))
                assert plaquette(ch,base,a,b,gauge)==expected
                corrected=mul(expected,central_2cochain(ch,base,a,b))
                actual=mul(plaquette(ch,base,a,b,gauge),
                           central_2cochain(ch,base,a,b))
                assert actual==corrected
                face_checks+=1
            for base,axes in CUBES:
                original=cube_faces(ch,base,axes,corrected=True)
                transformed=cube_faces(ch,base,axes,gauge,corrected=True)
                for (_,h0),(_,h1) in zip(original,transformed):
                    expected=mul(mul(gauge[base],h0),inv(gauge[base]))
                    assert h1==expected
                    transport_checks+=1
                assert bianchi(ch,base,axes,gauge,corrected=True)==I
                bianchi_checks+=1

    return {
      "audit":"GEOM_BB_20_Q8_CENTRAL_BIANCHI",
      "status":"PASS",
      "quaternion_lift":{
        "group":"Q8={+/-1,+/-i,+/-j,+/-k} subset SU(2)",
        "projection":"Ad: SU(2)->SO(3), with i,j,k projecting to the three coordinate half-turns",
        "commutator":"[i,j]=-1; [j,k]=-1; [k,i]=-1",
        "image_in_SO3":"V4",
        "lift_is_nonabelian":True
      },
      "Q6_cells":{"vertices":64,"edges":192,"squares":240,"cubes":160},
      "uncorrected_lift_Bianchi":{
        "checks":raw.total,"central_minus_one_defects":raw.count(NEG_I),
        "identity_cubes":raw.count(I),
        "defect_support":"exactly the 8 left-channel and 8 right-channel internal 3-cubes",
        "status":"EXACT_CERTIFICATE"
      },
      "central_2_cochain":{
        "left":"B_01(x)=(-1)^(x_2)",
        "right":"B_34(x)=(-1)^(x_5)",
        "other_plaquettes":"B_ab(x)=+1",
        "coboundary":"dB=-1 on each channel-internal 3-cube and +1 on every mixed cube",
        "corrected_Bianchi_checks":fixed.total,
        "corrected_defects":fixed.count(NEG_I),
        "status":"EXACT_CERTIFICATE"
      },
      "gauge_covariance":{
        "vertexwise_Q8_gauge_samples":24,
        "edge_checks":edge_checks,"face_checks":face_checks,
        "common_basepoint_face_checks":transport_checks,
        "corrected_Bianchi_checks":bianchi_checks,
        "status":"EXACT_CERTIFICATE"
      },
      "BBGN":{
        "H":"vol_L-vol_R",
        "adjoint_compatibility": "Ad(Q8) is contained in SO(3), so H is preserved by independent channel gauge transformations",
        "channel_exchange":"H maps to -H"
      },
      "epistemic":{
        "Q8 lift and central Bianchi defect":"EXACT_CERTIFICATE",
        "explicit Z2 2-cochain cancellation":"EXACT_CERTIFICATE",
        "corrected cubical Bianchi and Q8 gauge covariance":"EXACT_CERTIFICATE",
        "binary-octahedral 2O gauge extension":"OPEN",
        "full GL(3,2) equivariance in a fixed Q6 chart":"OPEN",
        "B7 T381 chain-level torsion equivalence":"OPEN"
      }
    }

class CounterLike:
    def __init__(self): self.data={}
    def add(self,x): self.data[x]=self.data.get(x,0)+1
    def count(self,x): return self.data.get(x,0)
    @property
    def total(self): return sum(self.data.values())

if __name__=="__main__":
    print(json.dumps(audit(),indent=2,sort_keys=True))
