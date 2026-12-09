# T220 — The Kähler 3-torus behind the Q6 quotient

**Status:** STRUCTURAL IDENTIFICATION / CLASSICAL THEOREM  
**Depends on:** [T203-J](T203-j-q6-jitterbug-metric.md), [T203-Q6](T203-q6-whitney-forms.md), [T204](T204-lefschetz-existence-audit.md), [T208 correction](T208-dual-carrier-correction.md), [T208 PSU audit](T208-psu-hodge-duality.md), [T211](T211-lefschetz-relative-full.md), [T212](T212-torus-lefschetz.md)  
**Purpose:** recover the compact Kähler manifold already implicit in T212 and state exactly what is, and is not, transferred from the Q6/Jitterbug carrier.

The dependency links are file-specific: T203 and T208 each have multiple distinct records, so bare theorem IDs would be ambiguous.

## 1. The manifold is the complex 3-torus

Take coordinates \(x_1,\ldots,x_6\) modulo integers and define
\[
T^6=\mathbb R^6/\mathbb Z^6\cong
\mathbb C^3/\mathbb Z[i]^3,
\qquad
z_1=x_1+i x_4,\quad z_2=x_2+i x_5,\quad
z_3=x_3+i x_6.
\]
The lattice is preserved by the standard complex structure \(J\). In the coordinate frame,
\[
J\partial_{x_j}=\partial_{x_{j+3}},\qquad
J\partial_{x_{j+3}}=-\partial_{x_j},\qquad j=1,2,3.
\]
Let
\[
g=\sum_{j=1}^3(dx_j^2+dx_{j+3}^2),\qquad
\omega=\sum_{j=1}^3 dx_j\wedge dx_{j+3}.
\]
Then \(J^2=-1\), \(g(JX,JY)=g(X,Y)\), \(\omega(X,Y)=g(JX,Y)\) (with the stated convention), and \(d\omega=0\). All tensors are translation-invariant and descend to the quotient. Thus \((T^6,J,g,\omega)\) is a compact flat Kähler manifold, i.e. a complex torus of complex dimension three. Since each coordinate 2-torus has period one, \([\omega]\) is integral.

**Important distinction:** \(I^6\subset\mathbb C^3\) with the same tensors is a Kähler domain with boundary, not a compact Kähler manifold without boundary. The compact manifold is obtained by identifying opposite faces.

## 2. Why the opposite-face quotient is the torus

The quotient \(I^6/(x_i=0\sim x_i=1\text{ for every }i)\) is \(T^6\). Its minimal product CW structure has
\[
\#\,e_k=\binom 6k=(1,6,15,20,15,6,1).
\]
Each k-cell is indexed by a k-element subset of the six circle directions. The two endpoints of every 1-cell are the same 0-cell; more generally, opposite facets of each product cell cancel in its cellular boundary. Hence all cellular boundary maps vanish and
\[
H^k(T^6;\mathbb R)\cong\Lambda^k\mathbb R^6,
\qquad b_k=\binom 6k.
\]
This is the quotient CW complex audited in T212.

**Carrier warning:** this quotient is not the original 64-vertex hypercube graph retained point-for-point. The coordinate-flip quotient identifies all 64 cube vertices to one torus vertex; the six edge-orbits become six circle 1-cells. Therefore the T201 decomposition \(64=1+7+7+49\) and its V6 channel do not automatically descend as a 6-dimensional subspace of torus cohomology. T212 already records that representation-theoretic embedding as open.

## 3. Hard Lefschetz: exact algebraic proof

Write the cohomology generators in Darboux order:
\[
a_1=[dx_1],\ a_2=[dx_4],\
a_3=[dx_2],\ a_4=[dx_5],\
a_5=[dx_3],\ a_6=[dx_6].
\]
Then
\[
[\omega]=a_1\wedge a_2+a_3\wedge a_4+a_5\wedge a_6.
\]
The cohomology ring is the exterior algebra on these six generators. The linear-algebraic hard Lefschetz theorem for a symplectic vector space of dimension six states that
\[
L^{3-k}:\Lambda^k\mathbb R^6\longrightarrow
\Lambda^{6-k}\mathbb R^6,\qquad
u\longmapsto[\omega]^{3-k}\wedge u
\]
is an isomorphism for \(k=0,1,2,3\). It applies directly because the displayed form is nondegenerate and the torus cohomology is the exterior algebra of invariant 1-forms.

The dimensions and exact ranks are:
| k | source | target | rank of \(L^{3-k}\) |
|---:|---:|---:|---:|
| 0 | 1 | 1 | 1 |
| 1 | 6 | 6 | 6 |
| 2 | 15 | 15 | 15 |
| 3 | 20 | 20 | 20 |

For \(k=0\), \(\omega^3=6\,a_1\wedge\cdots\wedge a_6\ne0\); for \(k=3\), the map is the identity. The intermediate cases are the standard symplectic Lefschetz isomorphisms. This is a theorem-level conclusion, not an inference from floating-point rank alone. T212's audit independently constructs the exterior-power matrices and reports the same ranks for its consecutive Darboux pairing.

## 4. Reconciliation with T203-J and T204

There is no contradiction between the Kähler torus and the T204 obstruction.

- On the cube \(I^6\), the Kähler form is closed but the cube is contractible; its absolute cohomology class vanishes.
- On the truncated 2-skeleton, the restricted class tested in T204 is exact and there are no degree-4 cells to support a nontrivial Lefschetz product.
- On the opposite-face quotient \(T^6\), the 2-form is globally defined and represents a nonzero integral cohomology class. It generates a genuine Lefschetz module.
- The rank-three Jitterbug map \(I^6\to\mathbb R^3\) still induces a degenerate pullback metric. The flat product metric on the six-dimensional torus is a separate intrinsic metric; it is not induced by the Jitterbug embedding.
- The same-primal-carrier Hodge-star ansatz corrected in T208 is structurally impossible in degrees 0, 1, and 2 by the rank bounds (1, 12, 60) < (64, 192, 240); its degree-3 candidate also fails the involution test. Hard Lefschetz on torus cohomology does not repair or imply a discrete primal/dual Hodge-star isomorphism on the original Q6 ball.

## 5. What is established, and what remains open

**Established**
1. A compact flat Kähler manifold \(T^6\cong\mathbb C^3/\mathbb Z[i]^3\) with the coordinate pairing used in T203-J.
2. An integral Kähler class \([\omega]\in H^2(T^6;\mathbb Z)\).
3. The torus CW cohomology algebra \(H^*(T^6;\mathbb R)=\Lambda^*\mathbb R^6\).
4. Classical hard Lefschetz for this class, with ranks \(1,6,15,20\).

**Not established by this note**
1. A homeomorphism or diffeomorphism from the Jitterbug realization or the original Q6 ball to \(T^6\).
2. Descent of the 64-vertex ANOVA decomposition \(1+7+7+49\), or of the T201 V6 channel, to torus cohomology.
3. Compatibility of the Whitney subcomplex with the continuous complex structure, wedge product, or Hodge star.
4. A barycentric/circumcentric dual cellulation and a valid primal-dual discrete Hodge star on the original carrier.
5. Survival or normalization of the PSU throat relative class under the torus quotient.
6. The Adiprasito face-ring / Artinian-reduction realization of Theorem 9.2. Classical torus cohomology Hard Lefschetz is not a proof of that distinct face-ring statement.

## 6. Next falsifiable tasks

- **T221:** construct the quotient chain map from the cubical ball to the torus CW complex and explicitly record its kernel; determine which Q6 sectors survive, become identified, or become quotient artifacts.
- **T222:** test whether any geometrically defined throat cycle/class descends to \(T^6\), with exact integral cohomology coordinates and period normalization.
- **T223:** separately build a triangulation of \(T^6\) compatible with the intended symmetry and the face-ring data needed for Adiprasito Theorem 9.2.

**Verdict:** the remembered Kähler variety is recovered: it is the compact complex 3-torus \(T^6\). Its classical Hard Lefschetz theorem is established. The bridge from this torus back to the original Q6/Jitterbug/PSU data remains a separate, explicitly open problem.
