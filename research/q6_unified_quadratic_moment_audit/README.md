# Q6–Vesica–Jessen–bipyramid: quadratic-moment audit

**Status:** exact algebraic derivations in this note; repository CI has not yet been run.  
**Epistemic labels:** `EXACT_CERTIFICATE` for the displayed finite sums and identities; `OPEN` for a common equivariant geometric realization.

## 1. Purpose and scope

This note tests whether the affine barycenter, Euclidean median lengths, the Vesica Piscis, Jessen's orthogonal icosahedron, the regular heptagonal bipyramid, and the standard 6-cube can be compared through one invariant: the centered second-moment (Gram/covariance) tensor.

The tensor is useful, but it does **not** by itself prove that two point configurations are congruent, nor that a group action preserves all pairwise distances. The distinction is essential for the Singer action on Q6.

## 2. Triangle: affine barycenter and metric median identity

Let (A,B,C\in\mathbb R^d), let (G=(A+B+C)/3), and put
(x_A=A-G), (x_B=B-G), (x_C=C-G). Then
(x_A+x_B+x_C=0).

The midpoint of (AB), relative to (G), is
\[
m_{AB}-G=\frac{x_A+x_B}{2}=-\frac{x_C}{2}.
\]
Hence the median from (C) has vector
\[
C-m_{AB}=\frac32x_C,
\]
so (CG=\frac23m_c), an affine ratio, while
\[
m_c^2=\frac94\|x_C\|^2
=\frac{2a^2+2b^2-c^2}{4}.
\]
Summing cyclically gives Apollonius' median identity
\[
\boxed{m_a^2+m_b^2+m_c^2
=\frac34(a^2+b^2+c^2).}
\]
For a right triangle with hypotenuse (c), this becomes
\[
\boxed{m_a^2+m_b^2+m_c^2=\frac32c^2,\qquad
m_c=\frac c2,\qquad CG=\frac c3.}
\]

Equivalently, for the centered second-moment tensor
(C_\triangle=\sum_{v\in\{A,B,C\}}(v-G)(v-G)^T),
\[
\operatorname{tr}(C_\triangle)=\frac{a^2+b^2+c^2}{3},
\qquad
\sum m_i^2=\frac94\operatorname{tr}(C_\triangle).
\]
This is the precise affine-to-metric bridge: the ratio (2:1) is affine; the median lengths enter through the Euclidean quadratic form.

## 3. Four-point Vesica cross

Normalize the circle radius to (r=1), put the circle centers at
((-1/2,0),(1/2,0)), and the two intersection points at
((0,\pm\sqrt3/2)). These four distinguished points have centroid zero and second-moment tensor
\[
C_{\rm ves}=\sum_{p}pp^T
=\begin{pmatrix}1/2&0\\0&3/2\end{pmatrix}.
\]
For general radius (r), multiply by (r^2). Thus the eigenvalue ratio is (3:1), and the ratio of the corresponding principal-axis lengths is \(\sqrt3:1\).

**Scope:** this tensor is for the four-point cross (two centres plus two circle intersections), not for the continuous lens region or its entire boundary. Mauro Maria Baldi's paper proves the converse characterization of the Vesica by the relevant \(\sqrt3\) cross ratio: [On a property of the Vesica Piscis (2020)](https://hdl.handle.net/11393/324790).

## 4. Jessen orthogonal icosahedron

Use the twelve vertices given by the cyclic permutations of
\((\pm2,\pm1,0)\), with independent signs on the two nonzero entries. The centroid is zero. Directly summing the twelve outer products gives
\[
C_{\rm Jessen}=\sum_{v}vv^T=20I_3.
\]
Consequently
\[
\sum_v\|v\|^2=\operatorname{tr}(C_{\rm Jessen})=60,
\qquad \|v\|^2=5\text{ for every vertex}.
\]
For any (P\in\mathbb R^3), the Leibniz identity is therefore
\[
\boxed{\sum_v\|P-v\|^2=60+12\|P\|^2.}
\]

The known edge lengths in this normalization are \(\sqrt6\) (24 short edges) and \(4\) (6 long edges). A triangular face of type \((\sqrt6,\sqrt6,\sqrt6)\) has median \(3\sqrt2/2\). A face of type \((\sqrt6,\sqrt6,4)\) has median to its long base \(\sqrt2\), and the two other medians \(\sqrt{38}/2\).

References: [MathWorld: Jessen's Orthogonal Icosahedron](https://mathworld.wolfram.com/JessensOrthogonalIcosahedron.html); [Doyle–Ellison, Isometric polyhedra](https://math.dartmouth.edu/~doyle/docs/rigidity-examples/).

## 5. Regular heptagonal bipyramid

Let the equatorial vertices be
\[
q_j=(r\cos(2\pi j/7),r\sin(2\pi j/7),0),
\quad j=0,\ldots,6,
\]
and the apices be \(p_\pm=(0,0,\pm h)\). The centroid is zero. Using the root-of-unity sums,
\[
\sum_{j=0}^6 q_jq_j^T
=\operatorname{diag}(7r^2/2,7r^2/2,0),
\]
and hence
\[
C_{\rm bipyr}
=\operatorname{diag}(7r^2/2,7r^2/2,2h^2).
\]
In particular,
\[
\boxed{\sum_{v}\|P-v\|^2
=7r^2+2h^2+9\|P\|^2.}
\]
The metric is axisymmetric, not generally isotropic. Its isotropy condition would be
\(7r^2/2=2h^2\), i.e. \(h^2=7r^2/4\); this is an optional metric specialization, not part of the combinatorial definition.

Combinatorially the bipyramid has 9 vertices, 21 edges and 14 triangular faces. The dihedral action on the equator is (D_7); the full regular solid's reflection symmetries include the horizontal reflection as well.

## 6. Standard Q6 cube: isotropic second moment, but not Singer-isometric

Embed the 64 binary states as the vertices
\[
x(\epsilon)=(\epsilon_1-1/2,\ldots,\epsilon_6-1/2),
\quad \epsilon\in\{0,1\}^6.
\]
The centroid is \(G=0\), and independent sign cancellation gives
\[
C_{Q_6}=\sum_{\epsilon}x(\epsilon)x(\epsilon)^T=16I_6.
\]
Every vertex has squared norm \(6/4=3/2\), so
\[
\boxed{\sum_{\epsilon}\|P-x(\epsilon)\|^2
=96+64\|P\|^2.}
\]

This isotropy is a statement about the *whole vertex set's second moment*. It does not imply that every permutation of the 64 vertices is induced by an orthogonal map of \(\mathbb R^6\).

For the previously audited Singer matrix
\[
S=\begin{pmatrix}0&0&1\\1&0&1\\0&1&0\end{pmatrix}
\quad\text{over }\mathbb F_2,
\qquad \widetilde S=\operatorname{diag}(S,S),
\]
one has \(Se_3=(1,1,0)\). The standard cube distance from (0) to (e_3) is (1), whereas the distance from (0) to (Se_3) is \(\sqrt2\). Thus the Singer lift does not preserve the standard Hamming/cubical metric. This is consistent with the previously recorded edge-orbit obstruction: the affine Singer action produces edge-orbit sizes 448 and 1568, not the 192 edges of the standard 6-cube (see repository audits #1945 and #1948).

A permutation representation on \(\mathbb R^{64}\) can of course be made orthogonal using the standard basis; that produces a different 64-dimensional geometry and does not restore the 6-dimensional cube adjacency.

## 7. Comparison table

| Configuration | Centred second-moment tensor | Spectral shape |
|---|---|---|
| Vesica four-point cross | \(r^2\operatorname{diag}(1/2,3/2)\) | anisotropy ratio 3 |
| Jessen 12 vertices | \(20I_3\) | isotropic |
| Heptagonal bipyramid | \(\operatorname{diag}(7r^2/2,7r^2/2,2h^2)\) | axial |
| Standard Q6 cube | \(16I_6\) | isotropic |

The common exact identity is the barycentric/Leibniz variance decomposition
\[
\sum_i\|P-X_i\|^2
=\sum_i\|G-X_i\|^2+N\|P-G\|^2.
\]
The tensors above are its configuration-specific second moments. Their spectra are not all equal, and their dimensions differ; no canonical common linear isometry follows.

## 8. Conclusions and open theorem

**EXACT_CERTIFICATE (algebraic derivations):**
- the triangle median identity and the right-triangle specialization;
- the four-point Vesica cross tensor;
- the Jessen second-moment tensor and median lengths;
- the heptagonal-bipyramid second-moment tensor;
- the standard Q6 cube second-moment tensor;
- the explicit Singer failure to preserve a cubical edge length.

**OPEN (not claimed):**
- a single common quadratic form whose restrictions realize all four configurations;
- a Singer-equivariant realization preserving the standard Q6 cubical 1-skeleton;
- an incidence-preserving identification of the 64 Q6 states with the 9 bipyramid vertices;
- a derivation of the Vesica, Jessen and bipyramid metric ratios from one common Q6 spectrum.

The next legitimate step is to specify an explicit representation space and linear maps between these configurations, then test Gram intertwining equations \(T^TC_YT=C_X\) and group-equivariance separately. A match of eigenvalue ratios alone is not sufficient.

## 9. Reproducibility status

This is a hand-derived exact-rational/algebraic research note. No Python, GAP or Lean test is claimed as run by this commit. The repository PR is intentionally a draft and must not be merged until independent checks and CI pass.
