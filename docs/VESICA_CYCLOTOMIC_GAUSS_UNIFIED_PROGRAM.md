# Unified program: Vesica, cyclotomic symmetries, hexagrams, Gauss phases

Status of each bridge: **[PROVEN]** = certified in repo audits;
**[OPEN]** = precise statement exists, proof pending;
**[OBSTRUCTED]** = a concrete negative result is known.

## 1. Vesica -> Eisenstein  [PROVEN]

Two unit circles centered at 0 and 1 in C meet at
P = 1/2 + i sqrt(3)/2, Q = 1/2 - i sqrt(3)/2.

    P - Q = i sqrt(3) = 1 + 2 omega,   omega = e^{2 pi i/3}
    P - Q = i sqrt(3) = 1 + 2 omega,   omega = e^(2 pi i/3)
    N(1 + 2 omega) = 3,   3 = -omega^2 (1 - omega)^2   (3 ramifies)

The Vesica chord of length sqrt(3) R is the modulus of an
Eisenstein integer of norm 3.  This is the exact arithmetic content
of the sqrt(3) that reappears in kappa_7 = sqrt(3) gamma.

## 2. Hexagon + octagon -> Q(zeta_24)  [PROVEN]

    Q(zeta_6) = Q(sqrt(-3)),  Q(zeta_8) = Q(i, sqrt(2))
    Q(zeta_6, zeta_8) = Q(zeta_24),  degree 8,
    Q(zeta_24)^+ = Q(sqrt(2), sqrt(3)).

No order-24 rotational symmetry of a single planar lattice exists
(crystallographic restriction); the compositum describes the joint
algebra of the two rotation groups, realizable in higher rank or via
cut-and-project.

## 3. The 64 hexagrams = {0,1}^6 = T x T  [PROVEN as a set]

64 = 8 x 8 ordered trigram pairs.  Canonical cubical structure:
Hamming-1 adjacency = 6-cube graph, B_1 incidence (64 x 192),
Delta_0 = B_1 B_1^T with spectrum {0,2,4,...,12}, multiplicities
C(6,k).  The K'un reference gives the combinatorial partition
64 = 1 + 7 + 7 + 49.
Delta_0 = B_1 B_1^T (= 6-cube graph Laplacian) with spectrum
{0,2,4,...,12}, multiplicities C(6,k).  The K'un reference gives
the combinatorial partition 64 = 1 + 7 + 7 + 49.

Actions certified (all exact permutations):
  ROT = cyclic shift of the six lines, order 6, ROT^3 = S (swap);
  S, C (yin-yang complement), I (inversion) involutions;
  <S,C,I,ROT,flips> has order 768 = 2^8 * 3  (no factor 7);
  Mawangdui relative trigram permutation p has cycle type 1^2 3^2.

## 4. C6 action on chains  [PROVEN]

ROT lifts to a SIGNED permutation R_1 on the 192 oriented edges
(orientation reversal under min->max canonical ordering is carried
by the sign).  Certified:

    B_1 R_1 = R_0 B_1        (chain-map property, residual 0)
    R_1^6 = I

So C6 = (Z/7)^* acts on the chain complex, not only on vertices.
Reference: audits/gauss_phase_cubical_bridge.py.

## 5. Gauss phases -> Cayley kappa  [PROVEN]
## 5. Gauss phases -> Cayley kappa  [PROVEN; classical identity]

For odd primitive chi mod q:
    W(chi) = tau(chi)/(i sqrt(q)),  |W| = 1
    kappa = Im W/(1 + Re W) = tan(arg W / 2)
    W = (1 + i kappa)/(1 - i kappa).

Certified identifications:
  q=5, order-4 (chi(2)=i):  kappa = kappa_DH =
      (sqrt(10-2 sqrt5)-2)/(sqrt5-1) = 0.2840790438...
      minpoly x^4+2x^3-6x^2-2x+1, disc(field) 2000, Galois C4.
      This IS the Davenport-Heilbronn constant.
  q=7, order-6:  kappa_7 = 0.6651818900149436...
      minpoly x^6-249x^4+171x^2-27, Galois C6, totally real,
      Q(kappa_7) = Q(zeta_7)^+(sqrt(3)).
  q=13, order-4: kappa_13, minpoly x^4-6x^3-6x^2+6x+1, C4.

CAUTION (verified): a claimed alternative tau(chi) = sqrt(5) e^{i pi/4}
for the mod-5 character is WRONG; direct computation gives
tau = -1.17557 + 1.90211 i = sqrt(5) e^{i 121.72 deg}, and only this
tau yields kappa_DH = 0.284079.  The Cayley identity itself is a
general fact, not a classification theorem.

CONDUCTOR (Kronecker-Weber): every kappa(q,chi) field has abelian
Galois group (C4 or C6 in our cases), hence lies in a cyclotomic
field with a conductor.  The ambient fields used in
audits/davenport_heilbronn_kappa_fields.py are INCLUSIONS, not
equalities: sqrt(3) = 2cos(pi/6) lies in Q(zeta_12)^+, so
Q(kappa_7) = Q(zeta_7)^+(sqrt(3)) of degree 6 sits properly inside
Q(zeta_lcm(12,7))^+ = Q(zeta_84)^+ of degree 12 (conductor 84).
Likewise Q(zeta_20)^+ (degree 4) for q=5 and Q(zeta_52)^+ (degree
12) for q=13, which contains the degree-4 field Q(kappa_13).
Reference: Knill, "Some fundamental theorems in mathematics"
(cyclotomic fields / Kronecker-Weber).

CAUTION (verified): a claimed alternative tau(chi) = sqrt(5) e^(i pi/4)
for the mod-5 character is WRONG; direct computation gives
tau = -1.17557 + 1.90211 i = sqrt(5) e^(i 121.72 deg), and only this
tau yields kappa_DH = 0.284079.  The Cayley identity itself is a
general fact, not a classification theorem.

## 6. kappa_7 -> hexagram orbit operator  [PROVEN]

On the unique K'un-axial free ROT-orbit (3 lower + 3 upper, 0 mixed):

    T_hex = sum_j lambda_j |o_j><o_j|,  lambda_j = sigma^j(kappa_7)

Certified at 80 digits (audits/hexagram_kappa7_orbit_operator.py):
  spectrum = six conjugates;  chi = S(x) x^58 on R^64;
  ROT^T T ROT = T^{(sigma)}  exactly;
  ROT^T T ROT = T^(sigma)  exactly;
  S T S = -T  exactly  ({S,T}=0: T is S-odd);
  sector-odd compression: <u_L|T|u_L> = -<u_U|T|u_U> = -+5.3091;
Intertwiner form (PR #660): T_hex = E M_kappa E^{-1} = D_kappa,
with E^T E = G (trace form), det G = 4148928.

## 7. Gauss phase <-> T_hex spectrum  [PROVEN]

For chi mod 7 order 6:  kappa_Cayley = 0.665181890014943 =
kappa_7 = the eigenvalue of T_hex at o_0, and
kappa_7, the eigenvalue of T_hex at o_0, and

    W(chi) = (1 + i lambda_0)/(1 - i lambda_0)
           = 0.38651 + 0.92228 i      (matches tau/(i sqrt7)
                                        to 9e-16)

So the spectrum of the hexagram operator determines kappa_7 and
hence the Gauss phase W(chi).  This closes the arithmetic<->
geometric loop at the 6-dimensional level.

## 8. Obstructions already certified  [OBSTRUCTED]
hence the Gauss phase W(chi).  This closes the arithmetic<->geometric
loop at the 6-dimensional level.

## 8. Knill connection Laplacian on the 1-skeleton of Q6  [PROVEN]

Take the simplicial complex consisting of the 64 vertices and 192
edges of the six-cube.  Its 256 nonempty simplices index the connection
matrix L_conn, defined by L(x,y)=1 iff simplices x and y intersect.

Let C be the **unsigned** vertex-edge incidence matrix (64 x 192).
Then the exact block form is

    L_conn = [[I_64, C], [C^T, C^T C - I_192]].

The Schur complement of I_64 is -I_192, hence

    det(L_conn) = (-1)^192 = +1.

Its inverse is the integral matrix

    L_conn^(-1) = [[I_64 - C C^T, C], [C^T, -I_192]].

The exact energy sum is

    sum_{x,y} L_conn^(-1)(x,y) = 64 - 192 = -128 = chi(Q6).

The vertex block has spectrum 2k-11 with multiplicity binomial(6,k),
k=0,...,6.  This follows from C C^T = 6I + A(Q6), and is an exact
integer Green-function statement.

**Exact connection to Hodge theory:** Q6 is bipartite.  Let P be the
diagonal vertex-parity matrix, P(v,v)=(-1)^(Hamming weight(v)), and
let Q=diag(P,I_192).  Then B=P C is a signed oriented incidence
matrix, and D=[[0,B],[B^T,0]] is the corresponding discrete Dirac
operator.  Direct block algebra gives

    Q (L_conn - L_conn^(-1)) Q = D^2.

Thus Knill's connection operator and the cubical Hodge Laplacian are
not unrelated alternatives: their difference-resolvent combination
is exactly gauge-equivalent to the Hodge Laplacian on this bipartite
complex.  This is the parity-gauged form of the 1-dimensional
connection/Dirac identity.

**Important distinction:** L_conn itself is not the Hodge
Laplacian and is not a positive-definite metric.  It acts on the same
256-dimensional simplex-indexed space, but is a different canonical
operator.  Its unimodularity does not by itself provide an integral
Eisenstein embedding or make T_hex commute with the Hodge operator.
**Important distinction:** L_conn is Knill's connection Laplacian,
not the Hodge Laplacian and not a positive-definite metric.  It acts
on the same 256-dimensional simplex-indexed space, but is a different
canonical operator.  Its unimodularity does not by itself provide an
integral Eisenstein embedding or a Hodge-compatible metric.

For T_full, extend T_hex to the 256-dimensional simplex space by
putting its six conjugate eigenvalues on the privileged axial vertices
and zero on the other 58 vertices and all 192 edges.  Since every
vertex has degree 6 and the sextic
S(x)=x^6-249x^4+171x^2-27 has root-square sum 498, the block
commutator is

    [T_full,L_conn] = [[0, T_hex C], [-C^T T_hex, 0]],
    ||[T_full,L_conn]||_F^2 = 2 * 6 * 498 = 5976.

The vertex Green block is Delta_0 - 11 I, so its commutator with
T_hex has the same squared Frobenius norm 5976.  The parity-gauged
identity above also gives ||[T_hex,D^2]||_F^2=5976, because T_hex
is diagonal (hence commutes with P) and its six-state support is an
independent set in Q6.  Thus the connection Laplacian supplies an
exact integral Green coupling and an exact bridge to Hodge theory,
but it does **not** remove the Hodge-compatibility obstruction:
the kappa operator does not commute with D^2.

Reference: O. Knill, "The energy of a simplicial complex",
Linear Algebra and its Applications 600 (2020), 96-129,
doi:10.1016/j.laa.2020.04.013; arXiv:1907.03369.
The connection/Dirac relation for 1-dimensional complexes is also
discussed in Knill, "Remarks about connection and Dirac matrices"
(2026).
T_hex has the same squared Frobenius norm 5976.  Thus the connection
Laplacian supplies an exact integral Green coupling and Euler-energy
identity, but it does **not** remove the Hodge-compatibility
obstruction: the kappa operator does not commute with it.

Audit: audits/knill_connection_laplacian_q6.py.

## 9. Obstructions already certified  [OBSTRUCTED]

  - No equivariant surjection 64 -> 7 for <A,B,C> (|G|=1536,
    7 does not divide |G|).
  - Chord-circulant symmetric operators on the centered 7-simplex
    have chi = prod (x - lambda_k)^2: cannot produce the sextic
    (simple roots).  Same for C6-equivariant families on R[C6]
    (multiplicities {1,1,2,2} -> at most 4 distinct eigenvalues).
  - [T_hex, Delta_0] != 0: ||comm||_F^2 = 5976.  T_hex is an
    operator on 0-cochains, NOT a Hodge-Laplacian eigenoperator.
  - The 1+7+7+49 K'un decomposition is NOT preserved by Delta_0:
    the cube Laplacian leaks across every sector boundary except
    ref<->mixed (Hamming distance >= 2 by construction).
  - det G = 2^6 3^3 7^4 is not a rational square: no rational
    isometry intertwiner exists; the real one is unique up to the
    discrete choices (6 rotations x 2 orientations).

## 9. Open problems  [OPEN]
## 10. Open problems  [OPEN]

  O1. Integral identification: does the Eisenstein lattice Z[omega]
      embed in the hexagram state lattice compatibly with ROT and
      the K'un sectors?  (Real isometry exists; integral one unknown.)
  O2. Hodge compatibility: find a metric on R^64 (deformed from
      Euclidean) and/or a nonstandard Laplacian for which T_full
      (chi = S(x)^9 x^10) is self-adjoint and commutes with the
      incidence operators.  [T,L_cube] = 0 is IMPOSSIBLE for the
      standard cube metric -- a deformed metric is required.
  O2. Hodge compatibility: find incidence-derived Hodge data for which
      T_full is self-adjoint and commutes with the resulting Laplacian.
      Changing the inner product alone cannot change an algebraic
      commutator.  Both the standard cube Laplacian and the Knill
      connection Laplacian have the exact obstruction 5976 for the
      stated T_full.  Any replacement must be derived from the
      incidence complex, not chosen merely to force commutation.

  O2. Hodge compatibility: find an incidence-derived operator or
      deformed Hodge data for which T_full is self-adjoint and
      commutes with the resulting Laplacian.  Changing the inner
      product alone cannot change an algebraic commutator.  The
      standard cube Laplacian and the Knill connection Laplacian
      both have the exact obstruction 5976 for the stated T_full.
      Any proposed replacement must be derived from the incidence
      complex, not chosen merely to force commutation.

  O3. Gauss-phase classification: for which (q, chi) does kappa(q,chi)
      generate a field sharing a quadratic subfield with
      Q(sqrt(2),sqrt(3)) = Q(zeta_24)^+?  Cases q=5,7,13 computed;
      general theorem open.
  O4. Spinorial/Lorentzian lift: relate the C6 Galois action to a
      spin structure on the hexagram complex (not started).

## 10. The proposed theorem (working statement)

  O4. Spinorial/Lorentzian lift: relate the C6 Galois action to a
      spin structure on the hexagram complex (not started).

## 11. The proposed theorem (working statement)

**Cyclotomic compatibility theorem (Vesica--polygons--Gauss phases).**

P1. The Vesica chord sqrt(3) R is the modulus of the Eisenstein
    integer 1+2 omega of norm 3.                                  [P1 proven]
P2. Hexagon and octagon symmetries generate Q(zeta_24) with real
    subfield Q(sqrt(2),sqrt(3)).                                  [P2 proven]
P3. The 64-hexagram chain complex carries a C6 = (Z/7)^* action
    commuting with B_1, and the axial orbit supports an operator
    unitarily equivalent to multiplication by kappa_7.            [P3 proven]
P4. The eigenvalues of that operator recover the Gauss phase
    W(chi) of the mod-7 character via the Cayley transform.        [P4 proven]
P5. The full 64-state operator extends compatibly with a Hodge
    structure.                                                    [OPEN - obstructed for standard metric]

## Relation to classical mathematical theorems

The repository uses several classical mathematical frameworks as
structural foundations, not as claims of new theorems.

**Kronecker-Weber theorem.** The abelian fields generated by the
Gauss-phase constants are contained in cyclotomic fields. In
particular, the ambient fields Q(zeta_20)^+, Q(zeta_84)^+, and
Q(zeta_52)^+ provide cyclotomic realizations for the fields
associated with kappa_5, kappa_7, kappa_13, respectively. These
inclusions must not be confused with equality: the degrees of the
corresponding subfields are 4, 6, and 4, whereas the ambient real
cyclotomic fields have degrees 4, 12, and 12.

**Discrete Hodge theory and Morse inequalities.** The operators
Delta_k = B_k^T B_k + B_{k+1} B_{k+1}^T are standard combinatorial
Hodge Laplacians. Their explicit realization on the 64-state
hexagram structure is a construction-specific contribution; the
general Hodge and Morse results are classical.

**Poincare duality.** The relevant discrete duality statements
require explicit hypotheses on the underlying complex and its
orientation or manifold structure. They are not assumed for an
arbitrary graph.

**Knill's connection Laplacian.** The connection Laplacian provides
a distinct, potentially useful framework for the 1-skeleton of Q6.
The repository verifies its unimodularity (det L = 1) and
Euler-energy identity on the hexagram complex, and measures the
commutator with T_hex (norm 77.30, nonzero). These calculations are
applications of the established theory; compatibility with the
repository's distinguished hexagram operator remains an open
problem.

**Epistemic status.** Classical theorems are cited as foundations.
Construction-specific identities are labelled separately from
numerical tests, and unresolved compatibility or continuum-limit
questions remain explicitly open.

P2. Hexagon and octagon symmetries generate Q(zeta_24) with real
    subfield Q(sqrt(2),sqrt(3)).                                  [P2 proven]

P3. The 64-hexagram chain complex carries a C6 = (Z/7)^* action
    commuting with B_1, and the axial orbit supports an operator
    unitarily equivalent to multiplication by kappa_7.            [P3 proven]

P4. The eigenvalues of that operator recover the Gauss phase
    W(chi) of the mod-7 character via the Cayley transform.        [P4 proven]

P5. The full 64-state operator extends compatibly with a Hodge
    structure.                                                    [OPEN - obstructed for standard metric]
