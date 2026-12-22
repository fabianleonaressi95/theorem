# Jessen C3 orbit, exact three-phase projection, and the 120/240 polynomial

**Status:** EXACT_COORDINATE / EXACT_METRIC / EXACT_SPECTRAL. The geometric three-phase structure is derived from the cyclic coordinate symmetry of the Jessen vertex set. The interpretation of the coefficients 1/120 and 1/240 as a *common geometric law* remains OPEN.

## 1. The Jessen vertex set and its C3 action

Use the twelve vertices
\[
V_J=\{(a,b,0),(0,a,b),(b,0,a):a\in\{\pm2\},\ b\in\{\pm1\}\}.
\]
Every vertex has squared norm 5. Let
\[
C(x,y,z)=(z,x,y)
\]
(or the inverse cyclic convention; both generate the same order-three subgroup). This is an orthogonal order-three transformation fixing the axis
\[
n=(1,1,1).
\]
The twelve vertices split into four C3-orbits of size three, represented by
\[
a=(2,1,0),\quad -a=(-2,-1,0),\quad
b=(2,-1,0),\quad -b=(-2,1,0).
\]

## 2. Orthogonal projection gives an exact three-phase system

Let \(P\) be orthogonal projection onto \(n^\perp\):
\[
P(v)=v-\frac{v\cdot n}{3}n.
\]
For the orbit of \(a=(2,1,0)\), whose coordinate sum is 3, the projected vectors are
\[
w_0=(1,0,-1),\quad
w_1=(-1,1,0),\quad
w_2=(0,-1,1).
\]
They satisfy
\[
w_0+w_1+w_2=0,\qquad
\|w_i\|^2=2,\qquad
w_i\cdot w_j=-1\quad(i\ne j).
\]
Thus the three projected vectors have equal length and pairwise angle exactly 120 degrees. They are a balanced three-phase system, obtained from a single C3 orbit, not imposed as an external phase convention.

For the orbit of \(b=(2,-1,0)\), whose coordinate sum is 1, the projected vectors are
\[
q_0=(5/3,-4/3,-1/3),\quad
q_1=(-1/3,5/3,-4/3),\quad
q_2=(-4/3,-1/3,5/3)
\]
(up to cyclic ordering). They satisfy
\[
q_0+q_1+q_2=0,\qquad
\|q_i\|^2=14/3,\qquad
q_i\cdot q_j=-7/3\quad(i\ne j).
\]
This is a second, larger-radius balanced three-phase orbit. The negative orbits give the antipodal triangles.

Consequently, the twelve projected Jessen vertices form two concentric regular hexagons:
- squared radius 2, from the pair of opposite C3 orbits represented by \(\pm(2,1,0)\);
- squared radius \(14/3\), from the pair represented by \(\pm(2,-1,0)\).

Multiplying projected coordinates by \(\sqrt6\) gives squared radii 12 and 28, matching the earlier double-hexagon projection audit. Each hexagon is the union of two opposite equilateral C3 triangles, offset by 60 degrees.

## 3. Relation to the six Jessen vertex axes and the Vesica construction

The twelve vertices form six unoriented antipodal axes. The C3 orbit of \(a\) selects three of these axes; the C3 orbit of \(b\) selects the other three. Projecting each selected triple to \(n^\perp\) gives the two balanced three-phase systems above.

For any Jessen vertex \(v\), the previously audited equal-sphere construction uses two spheres of radius \(\sqrt5\), centred at \(0\) and \(v\). Their centre separation is also \(\sqrt5\), giving a Vesica with radical-plane circle radius \(\sqrt{15}/2\) and axial chord diameter \(\sqrt{15}\).

The three axes in a C3 family are not themselves 120 degrees apart as vectors in three-dimensional space: their unprojected pairwise dot products are 2 (for the first family) or -2 (for the second family), with norm squared 5. The exact 120-degree statement applies to their orthogonal projections onto \(n^\perp\). This distinction is essential.

## 4. The phase Gram matrix and its spectrum

For either projected three-phase orbit, let \(W\) be the 3-by-3 Gram matrix:
\[
W_{ij}=w_i\cdot w_j.
\]
For the first orbit,
\[
W=
\begin{pmatrix}
2&-1&-1\\
-1&2&-1\\
-1&-1&2
\end{pmatrix}
=3I-J.
\]
For the second orbit this Gram matrix is multiplied by \(7/3\), so its eigenspaces are the same.

The common-mode vector \((1,1,1)\) has eigenvalue 0; the two-dimensional balanced/differential subspace \(x_1+x_2+x_3=0\) has eigenvalue 3. Thus
\[
\operatorname{Spec}(W)=\{0,3,3\}.
\]
Equivalently, the K3 adjacency matrix \(A=J-I\) has spectrum \(\{2,-1,-1\}\), and \(W=2I-A\).

## 5. Apply the previously identified 120/240 polynomial

Take the previously used polynomial
\[
f(x)=\frac12+\frac{x}{120}+\frac{x^2}{240}.
\]
Since \(W^2=3W\),
\[
f(W)=\frac12 I+\left(\frac1{120}+\frac3{240}\right)W
=\frac12 I+\frac1{48}W.
\]
Therefore
\[
\boxed{f(W)=\frac12 P_{\rm common}+\frac9{16}P_{\rm diff}},
\]
where \(P_{\rm common}=J/3\) and \(P_{\rm diff}=I-J/3\). The polynomial acts by 1/2 on the zero-sum/common phase mode and by 9/16 on each balanced phase mode.

For the K3 adjacency matrix \(A=J-I\), the equivalent exact expression is
\[
f(A)=\frac8{15}P_{\rm common}+\frac{119}{240}P_{\rm diff}.
\]
These are exact rational spectral values.

## 6. What the numbers 120 and 240 mean—and what remains open

In the surrounding project, 120 is the number of complete flags of the H3 Coxeter arrangement, and 240 is the number of square 2-faces in the six-dimensional cube Q6. The polynomial uses their reciprocals as coefficients.

The calculation above proves that this particular polynomial gives a well-defined exact spectral filter on the Jessen-derived three-phase Gram operator. It does **not** prove that H3 flags or Q6 squares uniquely force this polynomial, nor that the coefficients are physically universal. Such a derivation would require a canonical map, incidence operator, or normalization theorem connecting the H3 flag set, Q6 square set, and the C3 phase module.

## 7. Exact status ledger

- **EXACT_COORDINATE:** the 12 Jessen vertices split into four C3-orbits of size three.
- **EXACT_METRIC:** each projected orbit is an equilateral 120-degree triad with zero vector sum.
- **EXACT_PROJECTION:** the two projected radii squared are 2 and 14/3; after scale \(\sqrt6\), they are 12 and 28.
- **EXACT_SPECTRAL:** the phase Gram spectrum is \(\{0,3,3\}\), and the displayed values of \(f(W)\) are exact.
- **OPEN:** a canonical incidence/operator construction deriving the coefficients 1/120 and 1/240 from H3 and Q6, rather than inserting them into \(f\).
- **NOT CLAIMED:** the three unprojected Jessen vertex axes have pairwise 120-degree angles; they do not. The 120-degree phase relation is in the projected plane.
