#!/usr/bin/env python3
"""Self-sufficient certificate for K_7 = Q(s,t):
   s^2 = 3,  t^3 + t^2 - 2t - 1 = 0  (t = 2cos(2pi/7)).

Derives -- does NOT assume -- the trace Gram matrix G and the
Galois matrix A in the power basis b = (1, t, t^2, s, st, st^2),
then checks they coincide with the matrices used by
kappa7_eisenstein_glue_lattice.py / vesica_boundary_to_kappa7_glue.py.

Method (exact rational arithmetic only):
  element = p(t) + s*q(t),  p,q polys of deg < 3 over Q.
  product: (p1+s q1)(p2+s q2) = (p1 p2 + 3 q1 q2) + s(p1 q2 + q1 p2).
  trace:   Tr_{K/Q}(p + s q) = 2 * Tr_{Q(t)/Q}(p)   (s has trace 0).
  Tr_{Q(t)}(t^k) from the multiplication matrix of t in basis
  {1,t,t^2} reduced mod t^3+t^2-2t-1.
  sigma:   sigma(p(t)+s q(t)) = p(t^2-2) - s*q(t^2-2),  reduced.

Integrality of b: disc(Q(t)) = 49 and disc(Q(sqrt3)) = 12 are
coprime, so O_K7 = Z[t] (x) Z[sqrt3] = Z-span of b; asserted via
det G = 49^2 * 12^3 = disc(K7) (index 1).
"""
import sympy as sp

t = sp.symbols('t')
f = t**3 + t**2 - 2*t - 1

def red(p):
    return sp.rem(sp.Poly(p, t), sp.Poly(f, t), t).as_expr()

def tmul(a, b):   # multiply deg<3 polys mod f
    return red(sp.expand(a * b))

def tadd(a, b):
    return sp.expand(a + b)

def tscale(a, c):
    return sp.expand(a * c)

# trace in Q(t): multiplication-by-u matrix trace, u = c0+c1 t+c2 t^2
def tr_qt(u):
    c = sp.Poly(u, t).all_coeffs()          # descending
    c = [sp.Rational(0)]*(3-len(c)) + list(c)
    c0, c1, c2 = c[-3], c[-2], c[-1]        # coeffs of 1,t,t^2
    # columns = u*1, u*t, u*t^2 reduced
    cols = []
    for k in range(3):
        w = red(tmul(u, t**k))
        cols.append(sp.Poly(w, t).all_coeffs())
    M = sp.Matrix([[sp.nsimplify(cols[j][2-i] if len(cols[j])>2-i else 0)
                    for j in range(3)] for i in range(3)])
    # rebuild carefully: col j coeffs of t^0,t^1,t^2
    Mc = sp.zeros(3)
    for j in range(3):
        w = sp.Poly(red(tmul(u, t**j)), t)
        cf = w.all_coeffs()[::-1]           # ascending
        cf = list(cf) + [sp.Rational(0)]*(3-len(cf))
        for i in range(3):
            Mc[i, j] = cf[i]
    return sp.simplify(Mc.trace())

# sanity: Tr(1)=3, Tr(t)=-1, Tr(t^2)=5 (Newton from minpoly)
assert tr_qt(1) == 3 and tr_qt(t) == -1 and tr_qt(t**2) == 5
print("[cert] Tr_Q(t): 1->3, t->-1, t^2->5  (matches minpoly)")

# element as (p,q): value p(t) + s q(t); basis b:
basis_pq = [(1,0),(t,0),(t**2,0),(0,1),(0,t),(0,t**2)]

def kmul(u, v):
    p1,q1 = u; p2,q2 = v
    return (tadd(tmul(p1,p2), tscale(tmul(q1,q2),3)),
            tadd(tmul(p1,q2), tmul(q1,p2)))

def ktrace(u):
    p,q = u
    return 2*tr_qt(p)

G = sp.zeros(6)
for i in range(6):
    for j in range(6):
        G[i,j] = sp.nsimplify(ktrace(kmul(basis_pq[i], basis_pq[j])))
print("[cert] G derived:")
print(G)
G_expected = sp.Matrix([[6,-2,10,0,0,0],[-2,10,-8,0,0,0],[10,-8,26,0,0,0],
                        [0,0,0,18,-6,30],[0,0,0,-6,30,-24],[0,0,0,30,-24,78]])
assert G == G_expected, "derived G differs!"
assert G.det() == 4148928 == 49**2 * 12**3
print("    == hardcoded G; det = 49^2*12^3 = disc(K7), index 1")

# sigma: sigma(p+s q) = p(t^2-2) - s q(t^2-2)
def sigma(u):
    p,q = u
    pt = red(sp.expand(sp.sympify(p).subs(t, t**2 - 2)))
    qt = red(sp.expand(sp.sympify(q).subs(t, t**2 - 2)))
    return (pt, tscale(qt, -1))

# express sigma(b_i) in basis b -> columns of A
A = sp.zeros(6)
for j in range(6):
    p,q = sigma(basis_pq[j])
    pc = sp.Poly(p, t).all_coeffs()[::-1]
    qc = sp.Poly(q, t).all_coeffs()[::-1]
    pc = list(pc)+[sp.Rational(0)]*(3-len(pc)); qc = list(qc)+[sp.Rational(0)]*(3-len(qc))
    for i in range(3): A[i,j] = pc[i]
    for i in range(3): A[3+i,j] = qc[i]
A_expected = sp.Matrix([[1,-2,3,0,0,0],[0,0,-1,0,0,0],[0,1,-1,0,0,0],
                        [0,0,0,-1,2,-3],[0,0,0,0,0,1],[0,0,0,0,-1,1]])
assert A == A_expected, "derived A differs!"
assert A**6 == sp.eye(6) and A.T*G*A == G
print("[cert] A derived from sigma; A^6=I, A^T G A=G")
print("\nALL CHECKS PASSED -- G and A are now DERIVED, not assumed.")
