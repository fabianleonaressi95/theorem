"""Finite audit: SU(3)xSU(2)xU(1)_Y on a 32-state Fock space,
plus a quaternionic/SU(2) transport and tetrad scaffold on Q6.

Standard-library only. Run:
    python audits/rgs_quaternionic_tetrad_bridge.py

Exact algebraic claims are checked up to floating-point tolerance because the
chosen normalized generators contain irrational normalization constants.
This is an algebraic/finite-geometry audit, not a derivation of the Standard
Model from Bagua/PSU and not yet a dynamical Lorentzian gravity model.
"""
from __future__ import annotations

import math
import unittest
from collections import Counter

NMODES = 5
DIM = 1 << NMODES
TOL = 1.0e-10


def zeros(n, m=None):
    m = n if m is None else m
    return [[0j for _ in range(m)] for _ in range(n)]


def mat_add(A, B):
    return [[A[i][j] + B[i][j] for j in range(len(A[0]))]
            for i in range(len(A))]


def mat_sub(A, B):
    return [[A[i][j] - B[i][j] for j in range(len(A[0]))]
            for i in range(len(A))]


def mat_mul(A, B):
    return [[sum((A[i][k] * B[k][j] for k in range(len(B))), 0j)
             for j in range(len(B[0]))] for i in range(len(A))]


def mat_scale(c, A):
    return [[c * x for x in row] for row in A]


def mat_dagger(A):
    return [[A[j][i].conjugate() for j in range(len(A))]
            for i in range(len(A[0]))]


def mat_commutator(A, B):
    return mat_sub(mat_mul(A, B), mat_mul(B, A))


def max_abs(A):
    return max((abs(x) for row in A for x in row), default=0.0)


def assert_matrix_close(testcase, A, B, tol=TOL):
    testcase.assertEqual(len(A), len(B))
    testcase.assertEqual(len(A[0]), len(B[0]))
    testcase.assertLessEqual(max_abs(mat_sub(A, B)), tol)


def embed_block(block, start, size=NMODES):
    out = zeros(size)
    for i in range(len(block)):
        for j in range(len(block)):
            out[start + i][start + j] = block[i][j]
    return out


def gell_mann_over_two():
    """Hermitian fundamental SU(3) generators lambda_a/2 on modes 0..2."""
    rt3 = math.sqrt(3.0)
    mats = []
    def pair(i, j, upper):
        M = zeros(3)
        M[i][j] = upper
        M[j][i] = upper.conjugate()
        return M
    mats.append(pair(0, 1, 0.5))
    mats.append(pair(0, 1, -0.5j))
    M = zeros(3); M[0][0] = 0.5; M[1][1] = -0.5
    mats.append(M)
    mats.append(pair(0, 2, 0.5))
    mats.append(pair(0, 2, -0.5j))
    mats.append(pair(1, 2, 0.5))
    mats.append(pair(1, 2, -0.5j))
    M = zeros(3)
    M[0][0] = 1/(2*rt3); M[1][1] = 1/(2*rt3); M[2][2] = -1/rt3
    mats.append(M)
    return [embed_block(M, 0) for M in mats]


def pauli_over_two():
    """Hermitian fundamental SU(2) generators sigma_a/2 on modes 3..4."""
    mats = []
    M = zeros(2); M[0][1] = 0.5; M[1][0] = 0.5
    mats.append(M)
    M = zeros(2); M[0][1] = -0.5j; M[1][0] = 0.5j
    mats.append(M)
    M = zeros(2); M[0][0] = 0.5; M[1][1] = -0.5
    mats.append(M)
    return [embed_block(M, 3) for M in mats]


def hypercharge_fundamental():
    """Y=diag(-1/3,-1/3,-1/3,+1/2,+1/2), with Tr(Y)=0."""
    Y = zeros(NMODES)
    for i in range(3):
        Y[i][i] = -1/3
    for i in (3, 4):
        Y[i][i] = 1/2
    return Y


def apply_cdag_c(state, create_mode, annihilate_mode):
    """Return (new_state, sign) for c^+_i c_j on an occupation bitstring."""
    if not ((state >> annihilate_mode) & 1):
        return None
    if create_mode != annihilate_mode and ((state >> create_mode) & 1):
        return None
    sign = (-1) ** ((state & ((1 << annihilate_mode) - 1)).bit_count())
    after_annihilation = state ^ (1 << annihilate_mode)
    sign *= (-1) ** ((after_annihilation & ((1 << create_mode) - 1)).bit_count())
    return after_annihilation | (1 << create_mode), sign


def second_quantize(A):
    """dGamma(A)=sum_ij A_ij c_i^+ c_j on the full 5-mode Fock space."""
    out = zeros(DIM)
    for state in range(DIM):
        for i in range(NMODES):
            for j in range(NMODES):
                if abs(A[i][j]) < 1e-15:
                    continue
                action = apply_cdag_c(state, i, j)
                if action is not None:
                    target, sign = action
                    out[target][state] += A[i][j] * sign
    return out


def matrix_is_hermitian(A, tol=TOL):
    return max_abs(mat_sub(A, mat_dagger(A))) <= tol


# Quaternion q=(a,b,c,d)=a+b*i+c*j+d*k, i^2=j^2=k^2=ijk=-1.
def qmul(p, q):
    a,b,c,d = p; e,f,g,h = q
    return (a*e-b*f-c*g-d*h,
            a*f+b*e+c*h-d*g,
            a*g-b*h+c*e+d*f,
            a*h+b*g-c*f+d*e)


def qconj(q):
    return (q[0], -q[1], -q[2], -q[3])


def qnorm2(q):
    return sum(x*x for x in q)


def qinv(q):
    n = qnorm2(q)
    if n == 0:
        raise ZeroDivisionError("zero quaternion")
    qc = qconj(q)
    return tuple(x/n for x in qc)


def qexp_axis(axis, angle):
    """Unit quaternion exp((angle/2)*axis), axis one of i,j,k."""
    s = math.sin(angle/2)
    q = [math.cos(angle/2), 0.0, 0.0, 0.0]
    q[1 + axis] = s
    return tuple(q)


def qrotate(q, vector):
    pure = (0.0, vector[0], vector[1], vector[2])
    rotated = qmul(qmul(q, pure), qconj(q))
    return rotated[1:]


def q_to_su2(q):
    """Faithful 2x2 complex representation of the quaternion algebra."""
    a,b,c,d = q
    return [[complex(a,b), complex(c,d)],
            [complex(-c,d), complex(a,-b)]]


def q6_edges():
    return tuple((v, v | (1 << bit), bit)
                 for v in range(64) for bit in range(6)
                 if not (v & (1 << bit)))


def q6_square_faces():
    faces = []
    for i in range(6):
        for j in range(i + 1, 6):
            for base in range(64):
                if base & (1 << i) or base & (1 << j):
                    continue
                faces.append((base, base | (1 << i),
                              base | (1 << i) | (1 << j),
                              base | (1 << j)))
    return tuple(faces)


# Six Q6 directions are assigned to three quaternionic axes cyclically.
LINK_Q = tuple(qexp_axis(direction % 3, 0.07 * (direction + 1))
               for direction in range(6))


def link_transport(u, v):
    """Directed edge transporter; reverse orientation gives its inverse."""
    delta = u ^ v
    if delta == 0 or delta & (delta - 1):
        raise ValueError("u and v must be adjacent Q6 vertices")
    bit = delta.bit_length() - 1
    if (u & delta) == 0:
        return LINK_Q[bit]
    return qinv(LINK_Q[bit])


def face_holonomy(face):
    h = (1.0, 0.0, 0.0, 0.0)
    for index in range(4):
        h = qmul(h, link_transport(face[index], face[(index + 1) % 4]))
    return h


def vertex_frame_transport(vertex):
    """Choose the canonical monotone path 0 -> vertex and multiply links."""
    q = (1.0, 0.0, 0.0, 0.0)
    current = 0
    for bit in range(6):
        if vertex & (1 << bit):
            nxt = current | (1 << bit)
            q = qmul(q, link_transport(current, nxt))
            current = nxt
    return q


def tetrad_from_quaternion(q):
    """Orthonormal coframe e^a_mu: time axis plus quaternion-rotated triad."""
    E = zeros(4)
    E[0][0] = 1.0
    for mu in range(3):
        basis = tuple(1.0 if k == mu else 0.0 for k in range(3))
        rotated = qrotate(q, basis)
        for a in range(3):
            E[a + 1][mu + 1] = rotated[a]
    return E


def tetrad_metric(E):
    eta = (-1.0, 1.0, 1.0, 1.0)
    g = zeros(4)
    for mu in range(4):
        for nu in range(4):
            g[mu][nu] = sum(eta[a] * E[a][mu] * E[a][nu]
                            for a in range(4))
    return g


class GaugeGeneratorAudit(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.su3_1p = gell_mann_over_two()
        cls.su2_1p = pauli_over_two()
        cls.y_1p = hypercharge_fundamental()
        cls.su3 = [second_quantize(A) for A in cls.su3_1p]
        cls.su2 = [second_quantize(A) for A in cls.su2_1p]
        cls.y = second_quantize(cls.y_1p)

    def test_fundamental_generators_are_hermitian(self):
        for A in self.su3_1p + self.su2_1p + [self.y_1p]:
            self.assertTrue(matrix_is_hermitian(A))

    def test_su3_and_su2_traceless_and_u1_normalization(self):
        self.assertAlmostEqual(sum(self.y_1p[i][i].real for i in range(5)), 0.0)
        for A in self.su3_1p + self.su2_1p:
            self.assertAlmostEqual(sum(A[i][i].real for i in range(5)), 0.0)

    def test_second_quantization_preserves_lie_brackets(self):
        groups = (self.su3_1p, self.su2_1p)
        lifted = (self.su3, self.su2)
        for one_particle, fock in zip(groups, lifted):
            for a in range(len(one_particle)):
                for b in range(len(one_particle)):
                    lhs = mat_commutator(fock[a], fock[b])
                    rhs = second_quantize(mat_commutator(
                        one_particle[a], one_particle[b]))
                    assert_matrix_close(self, lhs, rhs)

    def test_su3_su2_and_u1_commute_pairwise(self):
        for A in self.su3 + self.su2:
            assert_matrix_close(self, mat_commutator(A, self.y), zeros(DIM))
        for A in self.su3:
            for B in self.su2:
                assert_matrix_close(self, mat_commutator(A, B), zeros(DIM))

    def test_u1_hypercharge_spectrum_on_even_chirality_sector(self):
        spectrum = Counter()
        for state in range(DIM):
            if state.bit_count() % 2 == 0:
                charge = sum((-1/3 if i < 3 else 1/2)
                             for i in range(5) if (state >> i) & 1)
                spectrum[round(charge, 10)] += 1
        self.assertEqual(spectrum, Counter({
            -0.6666666667: 3, -0.5: 2, 0.0: 1,
            0.1666666667: 6, 0.3333333333: 3, 1.0: 1
        }))

    def test_quadratic_casimirs_resolve_even_sector_irreducible_blocks(self):
        def casimir(generators):
            result = zeros(DIM)
            for G in generators:
                result = mat_add(result, mat_mul(G, G))
            return result
        C3 = casimir(self.su3)
        C2 = casimir(self.su2)
        expected = {
            -0.6666666667: (4/3, 0.0),
            -0.5: (0.0, 3/4),
            0.0: (0.0, 0.0),
            0.1666666667: (4/3, 3/4),
            0.3333333333: (4/3, 0.0),
            1.0: (0.0, 0.0),
        }
        for state in range(DIM):
            if state.bit_count() % 2:
                continue
            charge = sum((-1/3 if i < 3 else 1/2)
                         for i in range(5) if (state >> i) & 1)
            y = round(charge, 10)
            c3, c2 = expected[y]
            for row in range(DIM):
                target3 = c3 if row == state else 0.0
                target2 = c2 if row == state else 0.0
                self.assertLessEqual(abs(C3[row][state] - target3), 1e-9)
                self.assertLessEqual(abs(C2[row][state] - target2), 1e-9)

    def test_all_gauge_generators_preserve_16_plus_16_chirality(self):
        generators = self.su3 + self.su2 + [self.y]
        for G in generators:
            for row in range(DIM):
                for col in range(DIM):
                    if (row.bit_count() % 2) != (col.bit_count() % 2):
                        self.assertLessEqual(abs(G[row][col]), TOL)


class QuaternionTetradAudit(unittest.TestCase):
    def test_complex_i_is_a_real_quarter_turn(self):
        J = ((0, -1), (1, 0))
        J2 = tuple(tuple(sum(J[i][k]*J[k][j] for k in range(2))
                         for j in range(2)) for i in range(2))
        self.assertEqual(J2, ((-1, 0), (0, -1)))

    def test_quaternion_units_and_su2_matrix_homomorphism(self):
        one = (1.0, 0.0, 0.0, 0.0)
        qi = (0.0, 1.0, 0.0, 0.0)
        qj = (0.0, 0.0, 1.0, 0.0)
        qk = (0.0, 0.0, 0.0, 1.0)
        self.assertEqual(qmul(qi, qi), (-1.0, 0.0, 0.0, 0.0))
        self.assertEqual(qmul(qj, qj), (-1.0, 0.0, 0.0, 0.0))
        self.assertEqual(qmul(qk, qk), (-1.0, 0.0, 0.0, 0.0))
        self.assertEqual(qmul(qi, qj), qk)
        A = q_to_su2(qmul(qi, qj))
        B = mat_mul(q_to_su2(qi), q_to_su2(qj))
        assert_matrix_close(self, A, B)
        self.assertEqual(qmul(one, qi), qi)

    def test_q6_counts(self):
        self.assertEqual(len(q6_edges()), 192)
        self.assertEqual(len(q6_square_faces()), 240)

    def test_link_transport_is_unit_and_reverse_is_inverse(self):
        for u, v, _ in q6_edges():
            q = link_transport(u, v)
            qr = link_transport(v, u)
            self.assertAlmostEqual(qnorm2(q), 1.0, places=12)
            product = qmul(q, qr)
            self.assertAlmostEqual(product[0], 1.0, places=12)
            self.assertLess(max(abs(x) for x in product[1:]), TOL)

    def test_all_face_holonomies_are_unit_quaternions(self):
        faces = q6_square_faces()
        self.assertEqual(len(faces), 240)
        for face in faces:
            self.assertAlmostEqual(qnorm2(face_holonomy(face)), 1.0, places=10)

    def test_quaternionic_tetrads_reconstruct_minkowski_metric(self):
        eta = [[-1.0 if i == j == 0 else
                1.0 if i == j else 0.0 for j in range(4)] for i in range(4)]
        for vertex in range(64):
            qv = vertex_frame_transport(vertex)
            self.assertAlmostEqual(qnorm2(qv), 1.0, places=10)
            E = tetrad_from_quaternion(qv)
            self.assertLess(abs(max_abs(E)), 2.0)
            assert_matrix_close(self, tetrad_metric(E), eta, 1e-9)


if __name__ == "__main__":
    unittest.main(verbosity=2)
