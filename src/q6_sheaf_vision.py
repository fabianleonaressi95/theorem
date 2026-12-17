"""Finite rank-two cellular sheaf on the Q6 binocular state graph.

The algebraic core is feature-agnostic. The D6 integration interprets
R^2 stalk values as local horizontal/vertical binocular-disparity
coordinates in spherical tangent frames.
"""
from __future__ import annotations
from dataclasses import dataclass
from math import cos, sin
from typing import Mapping, Sequence

Vector = tuple[float, float]
Matrix = tuple[tuple[float, float], tuple[float, float]]
I: Matrix = ((1.0, 0.0), (0.0, 1.0))

def mv(a: Matrix, x: Vector) -> Vector:
    return (a[0][0]*x[0]+a[0][1]*x[1], a[1][0]*x[0]+a[1][1]*x[1])

def tr(a: Matrix) -> Matrix:
    return ((a[0][0],a[1][0]),(a[0][1],a[1][1]))

def mm(a: Matrix,b: Matrix) -> Matrix:
    return tuple(tuple(sum(a[i][k]*b[k][j] for k in range(2)) for j in range(2)) for i in range(2))

def sub(a: Vector,b: Vector) -> Vector:
    return (a[0]-b[0],a[1]-b[1])

def rot(t: float) -> Matrix:
    c,s=cos(t),sin(t)
    return ((c,-s),(s,c))

def q6_edges() -> tuple[tuple[int,int,int],...]:
    return tuple((v,v|(1<<k),k) for v in range(64) for k in range(6) if not v&(1<<k))

def q6_squares() -> tuple[tuple[int,int,int,int],...]:
    out=[]
    for i in range(6):
        for j in range(i+1,6):
            for b in range(64):
                if b&((1<<i)|(1<<j)): continue
                out.append((b,b|(1<<i),b|(1<<i)|(1<<j),b|(1<<j)))
    return tuple(out)

def _validate(u: Matrix) -> None:
    p=mm(tr(u),u)
    if any(abs(p[i][j]-I[i][j])>1e-10 for i in range(2) for j in range(2)):
        raise ValueError("transports must be orthogonal 2x2 matrices")

@dataclass(frozen=True)
class Q6BinocularSheaf:
    """Vertex/edge stalks are R^2; restrictions are (U_e,I).

The feature meaning is supplied by the observation adapter, not hard-coded
in this algebraic operator.
"""
    transports: Mapping[tuple[int,int],Matrix]

    @classmethod
    def flat(cls) -> "Q6BinocularSheaf":
        return cls({(u,v):I for u,v,_ in q6_edges()})

    @classmethod
    def coordinate_rotations(cls, angles: Sequence[float]) -> "Q6BinocularSheaf":
        if len(angles)!=6: raise ValueError("six coordinate angles required")
        return cls({(u,v):rot(angles[k]) for u,v,k in q6_edges()})

    def __post_init__(self):
        expected={(u,v) for u,v,_ in q6_edges()}
        if set(self.transports)!=expected: raise ValueError("one transport per Q6 edge required")
        for u in self.transports.values(): _validate(u)

    def transport(self, source: int,target: int) -> Matrix:
        if source==target or (source^target).bit_count()!=1:
            raise ValueError("transport requires adjacent vertices")
        lo,hi=sorted((source,target))
        u=self.transports[(lo,hi)]
        return u if source==lo else tr(u)

    def coboundary(self,x: Sequence[Vector]) -> tuple[Vector,...]:
        if len(x)!=64: raise ValueError("0-cochain must have 64 stalk values")
        return tuple(sub(mv(self.transports[(u,v)],x[u]),x[v]) for u,v,_ in q6_edges())

    def energy(self,x: Sequence[Vector]) -> float:
        return sum(a*a for r in self.coboundary(x) for a in r)

    def laplacian(self,x: Sequence[Vector]) -> tuple[Vector,...]:
        if len(x)!=64: raise ValueError("0-cochain must have 64 stalk values")
        y=[[0.0,0.0] for _ in range(64)]
        for u,v,_ in q6_edges():
            U=self.transports[(u,v)]
            r=sub(mv(U,x[u]),x[v])
            a=mv(tr(U),r)
            y[u][0]+=a[0]; y[u][1]+=a[1]
            y[v][0]-=r[0]; y[v][1]-=r[1]
        return tuple((a[0],a[1]) for a in y)

    def square_holonomy(self,face: Sequence[int]) -> Matrix:
        if len(face)!=4: raise ValueError("square requires four vertices")
        v0,v1,v2,v3=face
        return mm(self.transport(v3,v0),mm(self.transport(v2,v3),
                   mm(self.transport(v1,v2),self.transport(v0,v1))))

    def curvature_energy(self) -> float:
        return sum((self.square_holonomy(f)[i][j]-I[i][j])**2
                   for f in q6_squares() for i in range(2) for j in range(2))

def sheaf_neural_layer(features: Sequence[Vector], sheaf: Q6BinocularSheaf,
                       self_weight: Matrix=I,
                       laplacian_weight: Matrix=((0.1,0.0),(0.0,0.1)),
                       bias: Vector=(0.0,0.0)) -> tuple[Vector,...]:
    """One shared-weight layer: ReLU(Ws h_v - Wl (L_F h)_v + b)."""
    if len(features)!=64: raise ValueError("64 Q6 feature vectors required")
    lap=sheaf.laplacian(features); out=[]
    for h,lh in zip(features,lap):
        a,b=mv(self_weight,h),mv(laplacian_weight,lh)
        out.append((max(0.0,a[0]-b[0]+bias[0]),max(0.0,a[1]-b[1]+bias[1])))
    return tuple(out)
