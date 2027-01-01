# GEOM-BB-17 — Fano, Vesica and Vieth–Müller: binocular reduction

## 1. Question

Can the left/right exchange required by a binocular Vesica be obtained as a canonical involution of the full Fano incidence module
\[
W=V_6\oplus V_8,\qquad \dim W=14,
\]
while retaining the full action of \(G=GL(3,2)\)?

The answer is **no** for a \(G\)-equivariant linear involution on \(W\) whose eigenspaces are intended to split the six-dimensional sector into two three-dimensional eye sectors. The binocular exchange must be supplied by additional continuous geometric data (the ordered pair of eye centres / Vesica axis), or by a reduction to a subgroup.

## 2. Exact obstruction from the commutant

The preceding character audit establishes that \(V_6\) and \(V_8\) are inequivalent absolutely irreducible real-type representations, each with multiplicity one in \(W\). Therefore
\[
\operatorname{End}_G(W)\cong\mathbb R\oplus\mathbb R.
\]
Every \(G\)-equivariant endomorphism has the form
\[
S=a\,I_{V_6}\oplus c\,I_{V_8}.
\]
If \(S^2=I\), then \(a,c\in\{+1,-1\}\). Its \(+1\) and \(-1\) eigenspaces consequently have dimensions among
\[
(14,0),\quad(8,6),\quad(6,8),\quad(0,14).
\]
In particular, no such involution has a \(3+3\) eigenspace split inside \(V_6\). The same conclusion follows directly on \(V_6\): irreducibility and real Schur type imply \(\operatorname{End}_G(V_6)=\mathbb R I\), so its only equivariant involutions are \(\pm I\).

This is stronger and more precise than saying that a preferred splitting has not yet been found: a full-\(G\)-equivariant linear splitting of the required type is impossible.

## 3. What the Vesica supplies instead

Take two equal circles in an oriented Euclidean plane, with centres
\[
O_L=(-b/2,0),\qquad O_R=(b/2,0),
\]
and radius \(s\ge b/2\). Their common lens is the (generalized) Vesica. Its half-height is
\[
h=\sqrt{s^2-b^2/4}.
\]
The classical Vesica condition is \(s=b\), in which case
\[
h=\sqrt3\,b/2
\]
and the two triangles formed by the centres and either intersection point are equilateral.

Reflection in the perpendicular bisector,
\[
\sigma(x,y)=(-x,y),
\]
exchanges the two circle centres and the two eye labels. This is a geometric involution of the *chosen binocular configuration*. It is not canonically defined by the abstract Fano plane: it uses the ordered centre pair and the Euclidean plane in which the Vesica is embedded.

Thus the correct structure is a reduction:
\[
\text{Fano incidence module }W
\quad+\quad
\text{chosen Vesica datum }\mathcal V
\quad\longrightarrow\quad
\text{local left/right splitting}.
\]
The full Fano group acts on the incidence data; the Vesica datum selects a local binocular frame and generally reduces the symmetry to its stabilizer. No global \(G\)-invariant \(3+3\) decomposition is claimed.

## 4. Relation to Vieth–Müller geometry

Let the eye centres be \(O_L=(-b/2,0)\), \(O_R=(b/2,0)\), and the fixation point \(F=(0,D)\). The theoretical Vieth–Müller circle through \(O_L,O_R,F\) has radius
\[
R_{\rm VM}=\frac{D^2+b^2/4}{2D}.
\]
The two eye-centred circles of radius
\[
s=|O_LF|=|O_RF|=\sqrt{D^2+b^2/4}
\]
intersect at \(F\) and at a second point. Their lens is a generalized Vesica. It is the classical Vesica precisely when \(s=b\), equivalently \(D=\sqrt3\,b/2\).

The objects must remain distinct:
- the Vesica is the intersection lens of two eye-centred discs;
- the Vieth–Müller circle is the ideal geometric horopter through both eye centres and the fixation point;
- the empirical horopter need not coincide exactly with the theoretical circle.

The Vesica describes overlap geometry; Vieth–Müller describes an ideal locus of zero horizontal disparity under the classical symmetric model. Neither alone is a complete model of biological stereopsis.

## 5. Relative binocular pose and eye exchange

For eye frames \(R_L,R_R\in SO(3)\) and origins \(r_L,r_R\in\mathbb R^3\), define
\[
Q=R_L^{-1}R_R,\qquad b_L=R_L^{-1}(r_R-r_L).
\]
Under exchange of the eye labels, the relative pose transforms as
\[
\boxed{(Q,b_L)\longmapsto
\left(Q^{-1},-Q^{-1}b_L\right).}
\]
Applying this map twice returns \((Q,b_L)\), so it is an involution. It is the natural algebraic counterpart of the Vesica reflection exchanging the two centres. It is external to the Fano representation until an explicit equivariant/reduced-bundle map is constructed.

## 6. Consequences for the six Majoranas

The six Majoranas already carry the diagonal spatial action
\[
\gamma_{1,2,3}\mapsto R\gamma_{1,2,3},\qquad
\gamma_{4,5,6}\mapsto R\gamma_{4,5,6}.
\]
This gives a common \(SO(3)\) action on two triplets. The present result does not identify those triplets with biological eyes. Instead it says what additional structure is needed: a binocular/Vesica reduction selecting an ordered pair of three-dimensional sectors, together with an intertwiner from the reduced Fano module to the Majorana module.

The six maps \(W\to\Lambda^2W\) from GEOM-BB-16 are still maps into bivectors of the 14-dimensional space. They do not automatically become elements of \(\Lambda^2V_6\cong\mathfrak{so}(6)\). The projection/reduction and Clifford compatibility remain separate tasks.

## 7. Exact audit

The companion standard-library audit enumerates all 168 elements of \(GL(3,2)\), recomputes the characters of \(V_6,V_8,W\), and verifies:
- \(\langle\chi_6,\chi_6\rangle=1\);
- \(\langle\chi_8,\chi_8\rangle=1\);
- \(\langle\chi_6,\chi_8\rangle=0\);
- \(\dim\operatorname{End}_G(W)=2\);
- the only possible dimensions of the two eigenspaces of a \(G\)-equivariant involution are \((14,0),(8,6),(6,8),(0,14)\);
- the relative-pose eye-exchange formula is involutive;
- the Vesica and Vieth–Müller formulas, including the classical special case.

All representation-theoretic calculations use integer arithmetic. The Euclidean geometry checks use exact rational identities where possible and a numerical square-root check for the displayed height.

## 8. Epistemic status

- **PROVED:** no \(GL(3,2)\)-equivariant involution on \(W\) can split \(V_6\) into \(3+3\); \(\operatorname{End}_G(W)\cong\mathbb R^2\).
- **EXACT_CERTIFICATE:** exhaustive 168-element character audit and exact commutant-dimension calculation.
- **PROVED:** eye-exchange map \((Q,b_L)\mapsto(Q^{-1},-Q^{-1}b_L)\) is an involution.
- **PROVED:** classical Vesica and ideal Vieth–Müller geometry formulas in the symmetric Euclidean setup.
- **CONDITIONAL:** interpreting the two Majorana triplets as biological left/right eye representations.
- **OPEN:** identify a geometrically selected subgroup/stabilizer and its \(3+3\) reduction; construct the reduced Fano-to-Majorana intertwiner; project the six GEOM-BB-16 channels to physical \(\mathfrak{so}(6)\); connect the continuous binocular geometry to a Q6 lattice/connection; compare with empirical horopter data.

## References

- J.-P. Serre, *Linear Representations of Finite Groups*, Springer GTM 42 (Schur's lemma and character inner products).
- H. von Helmholtz, *Treatise on Physiological Optics* (classical horopter and binocular geometry).
- H. J. C. Ogle, *Researches in Binocular Vision* (empirical horopter and binocular correspondence).
- Wolfram MathWorld, “Vesica Piscis” (classical equal-circle construction).
- Turski, “On the geometric horopter / Vieth–Müller circle” (theoretical versus empirical horopter distinction).
