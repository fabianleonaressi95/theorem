"""Lorentzian Cartan and two-sheet connection audit on Q6.

This is a finite kinematic discretization, not a continuum gravity solver.
Spin(1,3) is represented by SL(2,C) acting on Hermitian 2x2 Minkowski vectors.
The coframe edge data and link connection are specified independently.
"""
from __future__ import annotations
import math
import unittest

I2 = [[1+0j,0j],[0j,1+0j]]
SX = [[0j,1+0j],[1+0j,0j]]
SY = [[0j,-1j],[1j,0j]]
SZ = [[1+0j,0j],[0j,-1+0j]]
PAULI = (SX,SY,SZ)
TOL = 1e-10


def mm(A,B):
    return [[sum((A[i][k]*B[k][j] for k in range(len(B))),0j)
             for j in range(len(B[0]))] for i in range(len(A))]


def madd(A,B):
    return [[A[i][j]+B[i][j] for j in range(len(A[0]))]
            for i in range(len(A))]


def msub(A,B):
    return [[A[i][j]-B[i][j] for j in range(len(A[0]))]
            for i in range(len(A))]


def mscale(c,A):
    return [[c*x for x in row] for row in A]


def dagger(A):
    return [[A[j][i].conjugate() for j in range(len(A))]
            for i in range(len(A[0]))]


def tr(A):
    return sum(A[i][i] for i in range(min(len(A),len(A[0]))))


def det2(A):
    return A[0][0]*A[1][1]-A[0][1]*A[1][0]


def inv2(A):
    d=det2(A)
    if abs(d)<1e-14: raise ZeroDivisionError("singular 2x2 matrix")
    return [[A[1][1]/d,-A[0][1]/d],[-A[1][0]/d,A[0][0]/d]]


def comm(A,B):
    return msub(mm(A,B),mm(B,A))


def err(A,B):
    return max(abs(A[i][j]-B[i][j])
               for i in range(len(A)) for j in range(len(A[0])))


def sl2_rotation(axis, angle):
    """exp(-i angle sigma_axis/2), determinant one."""
    return madd(mscale(math.cos(angle/2),I2),
                mscale(-1j*math.sin(angle/2),PAULI[axis]))


def sl2_boost(axis, rapidity):
    """exp(rapidity sigma_axis/2), determinant one."""
    return madd(mscale(math.cosh(rapidity/2),I2),
                mscale(math.sinh(rapidity/2),PAULI[axis]))


def minkowski_matrix(v):
    """(t,x,y,z) -> t I + x sigma_x + y sigma_y + z sigma_z."""
    t,x,y,z=v
    return [[t+z,x-1j*y],[x+1j*y,t-z]]


def minkowski_det(v):
    t,x,y,z=v
    return t*t-x*x-y*y-z*z


def spinor_action(G, X):
    return mm(mm(G,X),dagger(G))


def q6_edges():
    return tuple((v,v|(1<<b),b) for v in range(64) for b in range(6)
                 if not (v&(1<<b)))


def q6_faces():
    faces=[]
    for i in range(6):
        for j in range(i+1,6):
            for v in range(64):
                if v&(1<<i) or v&(1<<j): continue
                faces.append((v,v|(1<<i),v|(1<<i)|(1<<j),v|(1<<j)))
    return tuple(faces)


# Six independently assigned connection links: non-commuting boosts.
LINKS=tuple(sl2_boost(b%3,0.035*(b+1)) for b in range(6))


def link(u,v):
    delta=u^v
    if delta==0 or delta&(delta-1): raise ValueError("not a Q6 edge")
    b=delta.bit_length()-1
    return LINKS[b] if not (u&delta) else inv2(LINKS[b])


def face_holonomy(face):
    H=I2
    for n in range(4):
        H=mm(H,link(face[n],face[(n+1)%4]))
    return H


def coordinate_potential(v):
    """Toy linear 6->4 coframe potential; not a physical cut-and-project."""
    columns=((1,0,0,0),(0,1,0,0),(0,0,1,0),(0,0,0,1),
             (1,1,0,0),(0,0,1,1))
    return tuple(sum(columns[b][a] for b in range(6) if v&(1<<b))
                 for a in range(4))


def edge_coframe(u,v):
    pu,pv=coordinate_potential(u),coordinate_potential(v)
    return minkowski_matrix(tuple(pv[a]-pu[a] for a in range(4)))


def face_torsion(face):
    """Transport edge coframes to the first face frame and sum around face."""
    P=I2
    total=[[0j,0j],[0j,0j]]
    for n in range(4):
        u,v=face[n],face[(n+1)%4]
        E=edge_coframe(u,v)
        total=madd(total,spinor_action(P,E))
        P=mm(P,link(u,v))
    return total


def kron(A,B):
    return [[A[i//len(B)][j//len(B[0])]*B[i%len(B)][j%len(B[0])]
             for j in range(len(A[0])*len(B[0]))]
            for i in range(len(A)*len(B))]


def sheet_connection(spin_connection, mixing=0.0, asymmetry=0.0):
    """A = I_sheet⊗A_spin + mixing σx⊗I + asymmetry σz⊗I."""
    return madd(madd(kron([[1,0],[0,1]],spin_connection),
                     mscale(mixing,kron(SX,I2))),
                mscale(asymmetry,kron(SZ,I2)))


def sheet_swap():
    return kron(SX,I2)


class LorentzSpinAudit(unittest.TestCase):
    def test_sl2c_rotation_and_boost_have_unit_determinant(self):
        for axis in range(3):
            self.assertLess(abs(det2(sl2_rotation(axis,0.37))-1),TOL)
            self.assertLess(abs(det2(sl2_boost(axis,0.29))-1),TOL)

    def test_lorentz_spinor_action_preserves_minkowski_determinant(self):
        vectors=((2.0,0.2,-0.3,0.4),(1.0,0.0,0.0,0.0),
                 (1.0,0.6,0.0,0.0))
        transforms=(sl2_rotation(1,0.7),sl2_boost(0,0.4),
                    mm(sl2_rotation(2,0.3),sl2_boost(1,-0.2)))
        for v in vectors:
            X=minkowski_matrix(v)
            for G in transforms:
                Xp=spinor_action(G,X)
                self.assertLess(abs(det2(Xp)-minkowski_det(v)),1e-9)

    def test_lorentz_lie_algebra_commutators(self):
        # J_i=-i sigma_i/2; K_i= sigma_i/2.
        J=[mscale(-0.5j,s) for s in PAULI]
        K=[mscale(0.5,s) for s in PAULI]
        eps=lambda i,j,k: (1 if (i,j,k) in ((0,1,2),(1,2,0),(2,0,1))
                           else -1 if (i,j,k) in ((0,2,1),(2,1,0),(1,0,2))
                           else 0)
        for i in range(3):
            for j in range(3):
                rhs_jj=[[0j,0j],[0j,0j]]
                rhs_jk=[[0j,0j],[0j,0j]]
                rhs_kk=[[0j,0j],[0j,0j]]
                for k in range(3):
                    e=eps(i,j,k)
                    rhs_jj=madd(rhs_jj,mscale(e,J[k]))
                    rhs_jk=madd(rhs_jk,mscale(e,K[k]))
                    rhs_kk=madd(rhs_kk,mscale(-e,J[k]))
                self.assertLess(err(comm(J[i],J[j]),rhs_jj),TOL)
                self.assertLess(err(comm(J[i],K[j]),rhs_jk),TOL)
                self.assertLess(err(comm(K[i],K[j]),rhs_kk),TOL)


class DiscreteCartanAudit(unittest.TestCase):
    def test_q6_cell_counts_and_sl2c_link_inverses(self):
        self.assertEqual(len(q6_edges()),192)
        self.assertEqual(len(q6_faces()),240)
        for u,v,_ in q6_edges():
            G=link(u,v)
            self.assertLess(abs(det2(G)-1),TOL)
            self.assertLess(err(mm(G,link(v,u)),I2),TOL)

    def test_independent_connection_has_nontrivial_face_curvature(self):
        holonomies=[face_holonomy(f) for f in q6_faces()]
        self.assertEqual(len(holonomies),240)
        self.assertTrue(any(err(H,I2)>1e-7 for H in holonomies))
        for H in holonomies:
            self.assertLess(abs(det2(H)-1),1e-9)

    def test_exact_coframe_closes_when_connection_is_trivial(self):
        for face in q6_faces():
            total=[[0j,0j],[0j,0j]]
            for n in range(4):
                u,v=face[n],face[(n+1)%4]
                total=madd(total,edge_coframe(u,v))
            self.assertLess(err(total,[[0j,0j],[0j,0j]]),TOL)

    def test_independent_connection_produces_discrete_torsion_diagnostic(self):
        values=[face_torsion(f) for f in q6_faces()]
        self.assertEqual(len(values),240)
        # Exact coframe closure is broken by parallel transport with the
        # independently specified non-flat connection.
        self.assertTrue(any(err(T,[[0j,0j],[0j,0j]])>1e-8 for T in values))


class TwoSheetConnectionAudit(unittest.TestCase):
    def test_exchange_operator_is_an_involution(self):
        S=sheet_swap()
        S2=mm(S,S)
        I4=[[1 if i==j else 0 for j in range(4)] for i in range(4)]
        self.assertLess(err(S2,I4),TOL)

    def test_symmetric_sheet_connection_commutes_with_exchange(self):
        A=sheet_connection(sl2_boost(2,0.17),mixing=0.23,asymmetry=0.0)
        self.assertLess(err(comm(A,sheet_swap()),[[0j]*4 for _ in range(4)]),TOL)

    def test_sheet_asymmetry_breaks_exchange_symmetry(self):
        A=sheet_connection(sl2_boost(2,0.17),mixing=0.23,asymmetry=0.11)
        self.assertGreater(err(comm(A,sheet_swap()),[[0j]*4 for _ in range(4)]),1e-8)

    def test_mixing_is_off_diagonal_between_sheets(self):
        A=sheet_connection([[0j,0j],[0j,0j]],mixing=0.31)
        self.assertAlmostEqual(abs(A[0][2]),0.31,places=12)
        self.assertAlmostEqual(abs(A[2][0]),0.31,places=12)


if __name__=="__main__":
    unittest.main(verbosity=2)
