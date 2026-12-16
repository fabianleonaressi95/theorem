# Q6–II_{9,1} Lorentzian cut-and-project: first exact audit

**Status:** exact lattice/Coxeter identities plus a numerical eigenvalue-location diagnostic.  
**Primary source:** L. Boyle and S. Mygdalas, *Spacetime Quasicrystals*, arXiv:2601.07769v2 (13 Feb 2026), §IV.D.2.

## 1. What the source actually constructs

The source uses the even unimodular Lorentzian lattice II_{9,1}, with the E10 simple-root Gram (Schläfli) matrix. Its Coxeter element has one real reciprocal eigenvalue pair and four complex-conjugate pairs. The authors choose the real pair and one of the four complex pairs to define a four-dimensional invariant physical space of signature (3,1). The complementary invariant space is six-dimensional Euclidean, R^{6,0}. Thus there are four inequivalent 3+1 physical / 6D internal splittings.

This is **not** a direct orthogonal decomposition II_{9,1} = D6 ⊕ (Minkowski lattice). The irrational invariant subspaces are real subspaces of R^{9,1}; the lattice is the full rank-10 Lorentzian lattice.

## 2. Exact reconstruction in the simple-root basis

Let S be the 10x10 symmetric matrix with diagonal entries 2 and off-diagonal entries -1 at the E10 diagram edges:
(0,1),(1,2),(2,3),(3,4),(4,5),(5,6),(6,7),(1,8),(8,9).
All other off-diagonal entries vanish.

For column vectors, the simple reflection in root i is
R_i = I - e_i(e_i^T S).
The Coxeter element is C = R_0 R_1 ... R_9. The audit checks exactly:
- det S = -1, and the exact LDL/Sylvester pivots have nine positive and one negative entry (signature (9,1));
- S is integral and even (diagonal root norms 2; since S is integral symmetric with even diagonal, x^T S x is even for every integer x);
- C is integral, det C = 1, and C^T S C = S;
- the characteristic polynomial is
  lambda^10 + lambda^9 - lambda^7 - lambda^6 - lambda^5 - lambda^4 - lambda^3 + lambda + 1.

These are exact integer/rational certificates. The numerical root-location diagnostic finds two real reciprocal roots and eight unit-circle roots. Selecting one of the four unit-circle conjugate pairs with the real pair gives the paper's four candidate 4D physical invariant subspaces; the remaining six dimensions form the internal invariant subspace. The spectral classification is marked NUMERIC here, not an exact algebraic root-isolation proof.

## 3. Relation to the existing Q6 work

The repository already contains three distinct constructions that must not be conflated:

1. Q6_D6_H3_CUT_AND_PROJECT_AUDIT: the Euclidean D6 / Z6 -> R3 ⊕ R3 golden projection.
2. Q6_MINKOWSKI_HOPF_S2_BRIDGE: a conformal (2,4)-signature Clifford/Hopf chart, dependent on a chosen 2+4 coordinate split.
3. Q6_MINKOWSKI_CUT_PROJECT_C5_C6_AUDIT: the cyclotomic Q(zeta_30) rank-eight construction with R2 ⊕ R6.

The present audit concerns a fourth object: the E10 Coxeter action on II_{9,1}, with four possible invariant R^{3,1} ⊕ R^6 decompositions.

The shared dimension six is a research lead, not an identification. In particular, the 6D internal real subspace is not automatically the root lattice D6, and Q6's 64 Boolean states are not yet mapped into it.

## 4. Next exact gates

- **G1 — source matrix replay:** done by this audit.
- **G2 — exact algebraic splitting:** isolate the Salem real pair and the four unit-circle quadratic factors over their algebraic number fields; construct exact spectral projectors.
- **G3 — internal representation comparison:** express the four 6D internal representations in an exact basis and compare their characteristic polynomials, invariant forms and integral structures with the existing D6 -> H3 representation.
- **G4 — Q6 intertwiner:** seek an explicit map from the six-coordinate Q6 carrier into the 10D lattice or its internal representation, preserving the stated Boolean labels and testing rank/kernel/equivariance. Do not identify the 49-dimensional mixed sector with six internal coordinates.
- **G5 — cut-and-project acceptance:** specify a bounded internal window/weight and physical sampling rule for II_{9,1}; verify regularity and a finite patch. The Q6 shell alone is not the infinite model set.
- **G6 — null cone and spinors:** only after G2–G5, compare the induced Lorentzian physical sector with the standard null cone, celestial sphere and SL(2,C) spin lift.

## 5. Reproduction

Run: python scripts/audit_ii91_e10_coxeter.py  
Run: python -m pytest tests/test_ii91_e10_coxeter.py -q

The script uses SymPy. Exact lattice and Coxeter identities are separated from the floating-point eigenvalue-location diagnostic.


## 6. Exact comparison: D6 versus E10 Coxeter generators

A second audit constructs the finite D6 Coxeter element from the D6 Dynkin diagram
(three arms of lengths 3, 1, 1) and compares it with the E10 Coxeter element
used above. It obtains the exact D6 characteristic polynomial
\[
\chi_{D6}(x)=(x+1)^2\Phi_{10}(x)
=(x+1)^2(x^4-x^3+x^2-x+1),
\]
and verifies \(C_{D6}^{10}=I\), \(C_{D6}^{5}\ne I\).

For the E10 element, exact polynomial gcd calculations give
\[
\gcd(\chi_{E10}(x),x^{10}-1)=1,
\qquad
\gcd(\chi_{E10}(x),x^{30}-1)=1.
\]
Therefore none of the E10 Coxeter eigenvalues is a 10th or 30th root of unity.
In particular, no invariant restriction of this E10 element can be conjugate
to the selected finite D6 Coxeter generator (nor to a finite order-30 Coxeter
generator) as a linear operator: the minimal polynomial of a restriction
would still have to divide the full characteristic polynomial, while a
finite-order restriction has only roots of unity as eigenvalues.

**Scope:** this is a precise obstruction to identifying these particular
Coxeter generators. It does not rule out an embedding of W(D6) or H3 through
a different subgroup/action, an intertwiner involving another E10 element,
or a Q6 Boolean-module map into the internal space.

Reproduction:
- `python scripts/audit_d6_e10_coxeter_obstruction.py`
- `python -m pytest tests/test_d6_e10_coxeter_obstruction.py -q`

Classification: `EXACT_CERTIFICATE` for the characteristic-polynomial gcd obstruction.


## 7. Exact positive bridge: a D6 parabolic subsystem with Minkowski complement

The E10 Dynkin diagram contains the six-node subdiagram
\[
\{0,1,2,3,4,8\},
\]
whose induced Cartan/Gram graph is D6: a trivalent node with arms of lengths
3, 1, 1. Let A be the 10x6 coordinate inclusion of these six simple roots.
Its Gram matrix is positive definite with determinant 4, hence the span is
a Euclidean D6 root space.

An explicit integral basis B for the orthogonal complement
\(\ker(A^T S)\subset\mathbb R^{9,1}\) is given by the columns
\[
B=\begin{pmatrix}
0&0&1&-1\\
0&0&2&-2\\
0&0&2&-3\\
0&0&2&-4\\
0&0&2&-5\\
0&0&2&-6\\
1&0&0&0\\
0&1&0&0\\
0&0&1&0\\
0&0&0&2
\end{pmatrix}.
\]
Direct exact multiplication gives \(A^T S B=0\) and
\[
B^T S B=
\begin{pmatrix}
2&-1&-2&6\\
-1&2&0&0\\
-2&0&4&-14\\
6&0&-14&50
\end{pmatrix},
\qquad \det(B^T S B)=-4.
\]
The leading principal minors are \((2,3,4,-4)\), so the LDL/Sylvester
pivots are \((2,3/2,4/3,-2)\): the complement has exact signature
\((3,1)\). The gcd of its maximal minors is 1, so B is a primitive
integral basis of the lattice intersection with this rational subspace.

For each of the six selected simple reflections \(R_i\), exact matrix
multiplication verifies
\[
R_i A=A\,s_i^{D_6},\qquad R_i B=B.
\]
Thus the standard parabolic Weyl subgroup \(W(D_6)\subset W(E_{10})\)
acts on the Euclidean D6 root span and fixes the Lorentzian complement
pointwise. This supplies an exact real orthogonal splitting
\[
\boxed{\mathbb R^{9,1}=E_{D_6}^{6,0}\oplus E_{M}^{3,1}}
\]
adapted to a finite D6 subgroup of the E10 reflection group.

The combined 10x10 basis [A B] has determinant -4. Consequently the two
integral orthogonal sublattices have discriminants 4 and -4 and their
orthogonal direct sum has index 4 in the unimodular lattice \(II_{9,1}\).
The ambient lattice is therefore a finite-index overlattice/gluing of
\(D_6\oplus K_{3,1}\), not an integral orthogonal direct sum. This
distinction is essential.

**Interpretation:** this is a stronger bridge than the shared dimension six:
the D6 root lattice is literally a parabolic root subsystem of E10, and
its orthogonal complement is Lorentzian four-space. It is not the same
decomposition as the four Coxeter-spectral splittings in §2: the full E10
Coxeter element need not preserve this parabolic splitting. The D6 Weyl
subgroup does preserve it.

**Still open:** identify the H3 golden projection inside this D6 subsystem,
then determine whether its 3D physical projection can be related to a
celestial section of the Lorentzian complement by an equivariant map. The
six-dimensional D6 space and the four-dimensional Minkowski complement
are orthogonal sectors; do not identify the H3 physical 3-space with the
Minkowski 3+1-space.

Reproduction:
- `python scripts/audit_e10_d6_parabolic_minkowski.py`
- `python -m pytest tests/test_e10_d6_parabolic_minkowski.py -q`

Classification: `EXACT_CERTIFICATE` for the D6 parabolic embedding, orthogonal
complement signature, primitive complement basis, and reflection action.


## 8. Exact H3 subgroup, Q6 corner orbits, and the Lorentzian representation

The previously open H3 identification is now explicit. The construction follows
Al-Siyabi, Koca and Koca, *Icosahedral Polyhedra from D6 Lattice and Danzer's
ABCK Tiling*, **Symmetry 12** (2020), 1983, §2, equations (1), (3), (5)-(7),
DOI: https://doi.org/10.3390/sym12121983.

### 8.1 Integral six-dimensional generators

In the orthonormal D6 coordinates l_1,...,l_6, let r_i exchange
l_i,l_{i+1} for i=1,...,5, and let r_6 exchange l_5 with -l_6. Define
\[
R_1=r_1r_5,\qquad R_2=r_2r_4,\qquad R_3=r_3r_6.
\]
These are explicit integral signed-permutation matrices preserving the
D6 root lattice. Exact matrix multiplication verifies
\[
R_i^2=1,\quad (R_1R_2)^3=1,\quad
(R_2R_3)^5=1,\quad (R_3R_1)^2=1.
\]
An exact breadth-first closure of the generated matrices has 120 distinct
elements. Thus this is the full Coxeter group W(H3), not merely its
rotational subgroup.

### 8.2 Golden and conjugate three-dimensional representations

Put tau=(1+sqrt(5))/2 and sigma=1-tau=-1/tau.
The paper's six-to-three projection matrix P_parallel and its
three-dimensional generators rho_i(tau) satisfy the exact intertwining
identities
\[
P_\parallel R_i=\rho_i(\tau)P_\parallel.
\]
The identities are checked in the exact quadratic field Q(sqrt(5)),
reducing by tau^2-tau-1=0. Algebraic conjugation tau -> sigma gives
the second exact three-dimensional representation on the complementary
space. Both representations are therefore obtained from the same
integral D6 action; the golden projection is not a numerical fit.

### 8.3 Exact action on the 64 Q6 corners

The 64 vertices v in {+/-1}^6 all lie in
\[
D_6=\{m\in\mathbb Z^6:\;\sum_i m_i\equiv0\pmod2\}.
\]
The H3 action partitions these 64 corners into four exact orbits:
\[
\boxed{64=12+12+20+20.}
\]
Representatives may be taken as
\[
(1,1,1,1,1,1)\;(20),\quad
(-1,-1,1,1,1,1)\;(12),\quad
(-1,1,1,1,1,1)\;(20),\quad
(-1,-1,-1,-1,-1,1)\;(12).
\]
This is an orbit decomposition under the H3 subgroup. It is not the
separate graded decomposition 64=1+7+7+49; the two structures must
not be conflated.

The standard D6 simple-root basis is aligned with the E10 parabolic roots
on nodes [4,3,2,1,0,8]. Mapping a corner by v -> A L^{-1}v gives 64
distinct vectors in the E10 D6 parabolic lattice. Exact checks show that
all three H3 generators act equivariantly on these embedded corners.

### 8.4 The Lorentzian representation and its precise limitation

The golden three-dimensional representation is orthogonal. Adjoining a
fixed timelike coordinate gives
\[
\widehat\rho(h)=
\begin{pmatrix}\rho_\parallel(h)&0\\0&1\end{pmatrix},
\qquad
\eta=\operatorname{diag}(1,1,1,-1).
\]
The orientation-preserving subgroup has order 60 and is A5; its
matrices lie in SO^+(3,1), preserve the future time axis, and induce
the standard icosahedral action on the celestial sphere (the
projectivized future null cone). The full order-120 group, including
reflections, lies in the corresponding time-preserving Lorentz group
with both spatial orientations.

There is, however, an essential distinction. In the specific parabolic
embedding W(D6) subset W(E10) certified in §7, every D6 reflection fixes
the Lorentzian orthogonal complement pointwise. Hence this parabolic H3
action on the E10 complement is trivial. The nontrivial A5 subset
SO^+(3,1) just constructed is an exact abstract Lorentzian representation
of the same group, but it is not the action inherited from that parabolic
subgroup. The common fixed space of the golden three-dimensional
representation is zero, so there is no nonzero spatial intertwiner to
the trivial parabolic action. A different E10 subgroup/action would be
needed to obtain a nontrivial Lorentzian action directly from the lattice.

**Status:** EXACT_CERTIFICATE for the H3 subgroup of W(D6), its order and
Coxeter relations, the two Galois-conjugate 3D intertwiners, the Q6 corner
orbit decomposition, the equivariant embedding of the 64 corners into the
E10 D6 parabolic, and the abstract A5 Lorentz representation.
**Updated by §9:** a nontrivial Lorentzian action induced by an E10 Weyl
subgroup is now obtained on an invariant 3+1 subspace using the E8 parabolic.
The earlier D6 parabolic complement is still pointwise fixed.
**OPEN:** explicit E10 simple-root words for the chosen H3 generators;
a Q6-compatible cut-and-project window; and the relation of the H3 orbit
split to the separate 1+7+7+49 grading.

Reproduction:
- python scripts/audit_h3_d6_q6_lorentzian.py
- python -m pytest tests/test_h3_d6_q6_lorentzian.py -q


## 9. A nontrivial E10-induced Lorentzian action via the E8 parabolic

This closes the previous obstruction without changing or misidentifying the
D6 parabolic complement. The key is to use a different finite parabolic
subgroup of W(E10).

### 9.1 The E8 parabolic inside II(9,1)

With the E10 numbering used in the audit scripts, take the E8 simple-root
nodes
\[
I_{E8}=[0,1,2,3,4,5,8,9].
\]
Let A be the 10-by-8 inclusion matrix of these simple-root basis vectors
and S the E10 Gram matrix. The exact Gram matrix G8=A^TSA has leading
principal minors
\[
(2,3,4,5,6,7,4,1)
\]
and determinant 1. Thus this is a positive-definite E8 root sublattice.

An integral basis of its orthogonal complement is
\[
B=\begin{pmatrix}
0&3\\0&6\\0&5\\0&4\\0&3\\0&2\\0&1\\1&0\\0&4\\0&2
\end{pmatrix},
\qquad A^TSB=0,
\]
with
\[
B^TSB=\begin{pmatrix}2&-1\\-1&0\end{pmatrix}.
\]
In particular
\[
t=B\binom{1}{2}
=(6,12,10,8,6,4,2,1,8,4)^T,
\qquad t^TSt=-2,
\]
is an explicit integral timelike vector orthogonal to the E8 parabolic.
The E8 Weyl group therefore embeds in W(E10) and fixes t.

### 9.2 H3 inside W(E8)

Koca, Koc and Al-Barwani construct the noncrystallographic Coxeter group
H4 as a subgroup of W(E8), giving its generators in the E8/icosian
realization and displaying the two four-dimensional irreducible blocks:
M. Koca, R. Koc, M. Al-Barwani, Noncrystallographic Coxeter group H4 in
E8, J. Phys. A: Math. Gen. 34 (2001), 11201–11213,
DOI: https://doi.org/10.1088/0305-4470/34/50/303.
The first three simple generators of this H4 Coxeter system form its
rank-three H3 parabolic subgroup (the 5--3 subdiagram).

In the four-dimensional defining reflection representation of H4,
the span U_H3 of the first three simple roots is a positive-definite
invariant 3-space; the orthogonal line in that block is fixed. Koca et al.
also exhibit the 8-dimensional E8 representation as 4+4' after an
orthogonal change of basis (their equations (11)-(13), pp. 11205-11206).
Restricting either 4-dimensional H4 block to the rank-three parabolic
therefore gives a 3+1 decomposition. This establishes the representation-
theoretic route to an invariant 3-space inside the real E8 root span.

The exact standard H3 reflection matrices used as an abstract model by
this audit are defined by the simple roots
\[
\alpha_1=e_2,\quad
\alpha_2=-\tfrac12((\tau-1)e_1+e_2+\tau e_3),\quad
\alpha_3=e_3,
\qquad \tau^2=\tau+1.
\]
They satisfy, exactly over Q(sqrt(5)),
\[
s_i^2=1,\quad(s_1s_2)^3=1,\quad
(s_2s_3)^5=1,\quad(s_1s_3)^2=1.
\]
The exact matrix closure has 120 elements; its determinant +1 subgroup
has 60 elements and is A5.

### 9.3 The induced Minkowski sector

The direct sum
\[
\boxed{M^{3,1}=U_{H3}\oplus\mathbb Rt}
\]
is invariant under this H3 subgroup of W(E8) subset W(E10). Its metric
is the positive Euclidean metric on U_H3 and the negative norm on t,
so its signature is exactly (3,1). In orthonormal coordinates the
generators act as
\[
\widehat s_i=\begin{pmatrix}s_i&0\\0&1\end{pmatrix},
\qquad \eta=\operatorname{diag}(1,1,1,-1).
\]
The script verifies the Coxeter relations, the order 120/60 split,
orthogonality of all 120 abstract H3 matrices, and
widehat{s}_i^T eta widehat{s}_i=eta exactly. These are exact checks of
the abstract H3 representation and its Lorentz lift; the script does not
yet transport the generators through Koca et al.'s 8-by-8 E8 basis-change
matrix into the ten E10 simple-root coordinates. The even subgroup
A5 preserves both spatial and time orientation, hence
\[
\boxed{A_5\hookrightarrow SO^+(3,1).}
\]
Its action on the projectivized future null cone is the icosahedral
action on the celestial S2.

At the group-theoretic level, this gives an E10-Weyl-induced
representation: Koca et al. place H4 (hence its H3 parabolic) inside
W(E8), and W(E8) is the selected parabolic subgroup of W(E10); the
timelike axis t is an explicit E10 lattice vector fixed by W(E8).
The invariant 3-space in the E8 real root span follows by transporting
the standard H4 reflection block through the published orthogonal
block-diagonalization. However, the actual 8-by-8-to-10-dimensional
transport matrix and the resulting E10-coordinate basis for U_H3 have
not yet been encoded or checked in this repository. Thus the existence
argument is representation-theoretic with a published input, while the
explicit lattice-coordinate realization remains an OPEN implementation
gate.

The distinction with §7 remains important: the earlier D6 parabolic
subgroup fixes its own four-dimensional orthogonal complement pointwise.
The new E8-parabolic construction instead supplies an invariant 3+1
Minkowski subspace inside the E10 space. It does not claim that the
D6 complement and this new Minkowski sector are the same subspace.

Status:
- EXACT_CERTIFICATE: E8 parabolic Gram matrix and positive definiteness;
  integral orthogonal complement; explicit timelike vector of norm -2;
  exact abstract H3 Coxeter matrices over Q(sqrt(5)); order 120 and A5
  order 60; exact Lorentz-form preservation for the abstract lift.
- LITERATURE_INPUT: H4 inside W(E8), its 4+4' decomposition, and the
  standard H4/H3 parabolic restriction, from Koca–Koc–Al-Barwani (2001).
- CONDITIONAL: the resulting invariant Minkowski 3+1 subspace inside
  the E10 real vector space, pending explicit transport of the published
  8D block basis into the E10 simple-root basis.
- OPEN: explicit E10 simple-reflection words and coordinate intertwiners;
  coupling to the 64 labelled Q6 corners while preserving 1+7+7+49;
  cut-and-project window and celestial/spinorial transport.

Reproduction:
- python scripts/audit_e8_h3_minkowski.py
- python -m pytest tests/test_e8_h3_minkowski.py -q
