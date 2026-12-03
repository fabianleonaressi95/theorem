"""Q6 link curvature, gauge covariance, torsion and cubical FEEC gradients.

This audit supplies the geometric layer needed before a link-based Cartan
action can be varied. It does NOT claim that the discrete Cartan equations
have already been derived or solved.
"""
from __future__ import annotations
import itertools
import math
import unittest

I2=((1+0j,0j),(0j,1+0j))
PAULI=(
    ((0j,1+0j),(1+0j,0j)),
    ((0j,-1j),(1j,0j)),
    ((1+0j,0j),(0j,-1+0j)),
)
SIGMA=(I2,)+PAULI
TOL=2e-9


def mm(A,B):
    return tuple(tuple(sum(A[i][k]*B[k][j] for k in range(2))
                       for j in range(2)) for i in range(2))


def madd(A,B):
    return tuple(tuple(A[i][j]+B[i][j] for j in range(2))
                 for i in range(2))


def msub(A,B):
    return tuple(tuple(A[i][j]-B[i][j] for j in range(2))
                 for i in range(2))


def mscale(c,A):
    return tuple(tuple(c*A[i][j] for j in range(2)) for i in range(2))


def dagger(A):
    return tuple(tuple(A[j][i].conjugate() for j in range(2))
                 for i in range(2))


def inv(A):
    d=A[0][0]*A[1][1]-A[0][1]*A[1][0]
    if abs(d)<1e-14:
        raise ZeroDivisionError("singular SL(2,C) matrix")
    return ((A[1][1]/d,-A[0][1]/d),(-A[1][0]/d,A[0][0]/d))


def det(A):
    return A[0][0]*A[1][1]-A[0][1]*A[1][0]


def err(A,B):
    return max(abs(A[i][j]-B[i][j]) for i in range(2) for j in range(2))


def exp_sl2(A):
    """Exponential of traceless 2x2 matrix, using A^2=q^2 I."""
    q2=A[0][0]*A[0][0]+A[0][1]*A[1][0]
    q=complex(q2)**0.5
    if abs(q)<1e-13:
        return madd(I2,A)
    return madd(mscale(math.cosh(q.real) if abs(q.imag)<1e-14 else
                       (complex(math.cosh(q.real)*math.cos(q.imag),
                                math.sinh(q.real)*math.sin(q.imag))), I2),
                mscale((complex(math.sinh(q.real)*math.cos(q.imag),
                                math.cosh(q.real)*math.sin(q.imag))/q),A))


def sl2_log_near_identity(H, terms=80):
    """Principal log by convergent series; intended only for near-identity plaquettes."""
    X=msub(H,I2)
    power=X
    out=((0j,0j),(0j,0j))
    for n in range(1,terms+1):
        out=madd(out,mscale((1 if n%2 else -1)/n,power))
        power=mm(power,X)
    return out


def rotation(axis, angle):
    return madd(mscale(math.cos(angle/2),I2),
                mscale(-1j*math.sin(angle/2),PAULI[axis]))


def boost(axis, rapidity):
    return madd(mscale(math.cosh(rapidity/2),I2),
                mscale(math.sinh(rapidity/2),PAULI[axis]))


def hermitian_vector(v):
    t,x,y,z=v
    return ((t+z,x-1j*y),(x+1j*y,t-z))


def vector_from_hermitian(X):
    return tuple((sum(SIGMA[a][i][j]*X[j][i] for i in range(2)
                      for j in range(2))/2).real for a in range(4))


def spin_action(G,X):
    return mm(mm(G,X),dagger(G))


def q6_edges():
    return tuple((v,v|(1<<b),b) for v in range(64) for b in range(6)
                 if not (v&(1<<b)))


def q6_faces():
    faces=[]
    for i in range(6):
        for j in range(i+1,6):
            for v in range(64):
                if v&(1<<i) or v&(1<<j):
                    continue
                faces.append((v,v|(1<<i),v|(1<<i)|(1<<j),v|(1<<j)))
    return tuple(faces)


def edge_key(u,v):
    delta=u^v
    if delta==0 or delta&(delta-1):
        raise ValueError("not a Q6 edge")
    b=delta.bit_length()-1
    return (u,v,b) if not (u&delta) else (v,u,b)


def make_links():
    """Distinct, near-identity SL(2,C) links on all 192 oriented Q6 edges."""
    links={}
    for u,v,b in q6_edges():
        k=(u*13+v*7+b*5)%17
        G=mm(boost(b%3,0.0015*(k+1)),
             rotation((b+1)%3,0.0011*((k%7)+1)))
        links[(u,v)]=G
    return links


LINKS=make_links()


def link(u,v,links=LINKS):
    a,b,_=edge_key(u,v)
    G=links[(a,b)]
    return G if (u,v)==(a,b) else inv(G)


def face_holonomy(face,links=LINKS):
    H=I2
    for n in range(4):
        H=mm(H,link(face[n],face[(n+1)%4],links))
    return H


def gauge_transform_links(links,gauge):
    return {(u,v):mm(mm(gauge[u],U),inv(gauge[v]))
            for (u,v),U in links.items()}


def gauge_transform_coframe(edge_values,gauge):
    return {(u,v):spin_action(gauge[u],E)
            for (u,v),E in edge_values.items()}


def coordinate_potential(v):
    """Exact 6->4 integer cochain potential used only for a closure test."""
    columns=((1,0,0,0),(0,1,0,0),(0,0,1,0),
             (0,0,0,1),(1,1,0,0),(0,0,1,1))
    return tuple(sum(columns[b][a] for b in range(6) if v&(1<<b))
                 for a in range(4))


def make_edge_coframes():
    out={}
    for u,v,_ in q6_edges():
        pu,pv=coordinate_potential(u),coordinate_potential(v)
        out[(u,v)]=hermitian_vector(tuple(pv[a]-pu[a] for a in range(4)))
    return out


EDGE_COFRAMES=make_edge_coframes()


def edge_coframe(u,v,values=EDGE_COFRAMES,links=LINKS):
    a,b,_=edge_key(u,v)
    E=values[(a,b)]  # canonical edge coframe is based at a
    if (u,v)==(a,b):
        return E
    # Reverse orientation: move the coframe to b's frame before changing sign.
    return mscale(-1,spin_action(link(u,v,links),E))


def path_transport(path,links=LINKS):
    P=I2
    for u,v in zip(path,path[1:]):
        P=mm(P,link(u,v,links))
    return P


def face_torsion(face,links=LINKS,edge_values=EDGE_COFRAMES):
    """Gauge-covariant closure defect, expressed in the first vertex frame."""
    P=I2
    total=((0j,0j),(0j,0j))
    for n in range(4):
        u,v=face[n],face[(n+1)%4]
        total=madd(total,spin_action(P,edge_coframe(u,v,edge_values,links)))
        P=mm(P,link(u,v,links))
    return total


def q4_vertices():
    return tuple(itertools.product((0,1),repeat=4))


def q4_shape(v,x):
    return math.prod(x[i] if v[i] else 1-x[i] for i in range(4))


def q4_shape_gradient(v,x):
    grad=[]
    for i in range(4):
        sign=1.0 if v[i] else -1.0
        grad.append(sign*math.prod(
            x[j] if v[j] else 1-x[j] for j in range(4) if j!=i))
    return tuple(grad)


def q4_edge_basis(direction,transverse_bits,x):
    """Tensor-product lowest-order cubical Whitney/Nedelec 1-form coefficient."""
    others=[j for j in range(4) if j!=direction]
    return math.prod(x[j] if bit else 1-x[j]
                     for j,bit in zip(others,transverse_bits))


def q4_edge_basis_gradient(direction,transverse_bits,x):
    others=[j for j in range(4) if j!=direction]
    grad=[0.0]*4
    for pos,j in enumerate(others):
        bit=transverse_bits[pos]
        grad[j]=(1.0 if bit else -1.0)*math.prod(
            x[k] if transverse_bits[q] else 1-x[k]
            for q,k in enumerate(others) if q!=pos)
    return tuple(grad)


def q4_coboundary_1_to_2(edge_values,i,j,base):
    """Oriented cubical incidence: (d e)_ij = e_i + e_j - e_i - e_j."""
    vi=base|(1<<i)
    vj=base|(1<<j)
    vij=base|(1<<i)|(1<<j)
    return (edge_values[(base,i)] + edge_values[(vi,j)]
            - edge_values[(vj,i)] - edge_values[(base,j)])


def q4_edge_indices():
    edges=[]
    for i in range(4):
        others=[j for j in range(4) if j!=i]
        for bits in itertools.product((0,1),repeat=3):
            base=sum(bit<<j for j,bit in zip(others,bits))
            edges.append((base,i,bits))
    return tuple(edges)


def cubical_gradient_of_nodal_data(values,x):
    return tuple(sum(values[v]*q4_shape_gradient(v,x)[i]
                     for v in q4_vertices()) for i in range(4))


def cubical_interpolant(values,x):
    return sum(values[v]*q4_shape(v,x) for v in q4_vertices())


class Q6LinkCartanAudit(unittest.TestCase):
    def test_q6_has_192_edges_and_240_faces(self):
        self.assertEqual(len(q6_edges()),192)
        self.assertEqual(len(q6_faces()),240)

    def test_all_links_are_sl2c_and_reverse_links_are_inverses(self):
        for u,v,_ in q6_edges():
            U=link(u,v)
            self.assertLess(abs(det(U)-1),TOL)
            self.assertLess(err(mm(U,link(v,u)),I2),TOL)

    def test_face_holonomy_is_based_and_sl2c_valued(self):
        for f in q6_faces():
            H=face_holonomy(f)
            self.assertLess(abs(det(H)-1),2e-8)
        self.assertTrue(any(err(face_holonomy(f),I2)>1e-8
                            for f in q6_faces()))

    def test_face_holonomy_transforms_by_conjugation(self):
        gauge={v:mm(boost(v%3,0.006*((v%5)+1)),
                    rotation((v+1)%3,0.004*((v%7)+1)))
               for v in range(64)}
        transformed=gauge_transform_links(LINKS,gauge)
        for f in q6_faces():
            H=face_holonomy(f)
            Hp=face_holonomy(f,transformed)
            expected=mm(mm(gauge[f[0]],H),inv(gauge[f[0]]))
            self.assertLess(err(Hp,expected),2e-8)

    def test_face_logarithm_is_traceless_and_gauge_covariant(self):
        gauge={v:boost(v%3,0.002*((v%4)+1)) for v in range(64)}
        transformed=gauge_transform_links(LINKS,gauge)
        for f in q6_faces():
            H=face_holonomy(f)
            X=sl2_log_near_identity(H)
            Xp=sl2_log_near_identity(face_holonomy(f,transformed))
            expected=mm(mm(gauge[f[0]],X),inv(gauge[f[0]]))
            self.assertLess(err(Xp,expected),2e-7)
            self.assertLess(abs(X[0][0]+X[1][1]),2e-7)

    def test_exact_coframe_closure_when_links_are_flat(self):
        flat={(u,v):I2 for u,v,_ in q6_edges()}
        for f in q6_faces():
            total=((0j,0j),(0j,0j))
            for n in range(4):
                total=madd(total,edge_coframe(f[n],f[(n+1)%4],links=flat))
            self.assertLess(err(total,((0j,0j),(0j,0j))),TOL)

    def test_torsion_defect_transforms_covariantly(self):
        gauge={v:mm(boost(v%3,0.003),rotation(v%3,0.002))
               for v in range(64)}
        Uprime=gauge_transform_links(LINKS,gauge)
        Eprime=gauge_transform_coframe(EDGE_COFRAMES,gauge)
        for f in q6_faces():
            T=face_torsion(f)
            Tp=face_torsion(f,Uprime,Eprime)
            expected=spin_action(gauge[f[0]],T)
            self.assertLess(err(Tp,expected),2e-7)

    def test_nonflat_link_connection_produces_torsion_closure_defect(self):
        vals=[face_torsion(f) for f in q6_faces()]
        self.assertTrue(any(err(T,((0j,0j),(0j,0j)))>1e-8 for T in vals))


class CubicalFEECGradientAudit(unittest.TestCase):
    def test_q1_partition_of_unity_and_gradient_sum_zero(self):
        x=(0.23,0.41,0.67,0.82)
        self.assertAlmostEqual(sum(q4_shape(v,x) for v in q4_vertices()),
                               1.0,places=12)
        grad=tuple(sum(q4_shape_gradient(v,x)[i] for v in q4_vertices())
                   for i in range(4))
        for value in grad:
            self.assertAlmostEqual(value,0.0,places=12)

    def test_interpolated_gradient_matches_finite_difference(self):
        values={v:float(sum((i+1)*v[i] for i in range(4))
                        +v[0]*v[2]-2*v[1]*v[3]) for v in q4_vertices()}
        x=(0.31,0.42,0.57,0.69)
        grad=cubical_gradient_of_nodal_data(values,x)
        h=1e-6
        for i in range(4):
            xp=list(x); xm=list(x)
            xp[i]+=h; xm[i]-=h
            fd=(cubical_interpolant(values,tuple(xp))
                -cubical_interpolant(values,tuple(xm)))/(2*h)
            self.assertAlmostEqual(grad[i],fd,places=8)

    def test_cubical_edge_basis_has_unit_edge_integral(self):
        for direction,bits in itertools.product(range(4),itertools.product((0,1),repeat=3)):
            # Along its own edge all transverse coordinates are fixed at bits.
            x=[0.0]*4
            others=[j for j in range(4) if j!=direction]
            for j,b in zip(others,bits):
                x[j]=float(b)
            self.assertAlmostEqual(q4_edge_basis(direction,bits,tuple(x)),
                                   1.0,places=12)

    def test_edge_coboundary_is_boundary_of_boundary_exactly_zero(self):
        # d^1 d^0 phi = 0 for every scalar vertex cochain on every square.
        for i in range(4):
            for j in range(i+1,4):
                for base in range(16):
                    if base&(1<<i) or base&(1<<j):
                        continue
                    phi={v:float((v*7)%13) for v in range(16)}
                    edge={(v,k):phi[v|(1<<k)]-phi[v]
                          for v in range(16) for k in range(4)
                          if not (v&(1<<k))}
                    self.assertAlmostEqual(
                        q4_coboundary_1_to_2(edge,i,j,base),0.0,places=12)


if __name__=="__main__":
    unittest.main(verbosity=2)
