# Dodecahedron–icosahedron–Q6 count bridge and quadratic functional audit

**Status:** exact finite combinatorial identities + candidate correspondence; no geometric derivation of the quadratic coefficients has yet been established.

## 1. The geometric count

For a dodecahedron, (V,E,F)=(20,30,12), with five edges on each face. Its barycentric subdivision has one 2-simplex for each flag v < e < F. Each edge has two endpoints and is incident to two faces, hence contributes four flags:

\[
N_{\mathrm{flag}}=4E=4\cdot30=120.
\]

The dual icosahedron has (V,E,F)=(12,30,20), so it has the same number of flags, also 120. Duality exchanges the vertex and face entries of each flag; it does not create a second independent set of 120 objects.

These are combinatorial triangles in the barycentric subdivision. They should not be called Euclidean right triangles without an additional metric construction.

## 2. The Q6 count

A square 2-face of the six-cube is specified by choosing two varying coordinates and fixing the other four:

\[
N_{Q_6}^{(2)}=\binom62 2^4=15\cdot16=240.
\]

Thus 240=2·120. This suggests a two-sheeted flag lift as a candidate indexing scheme, but cardinality alone does not provide an incidence-preserving, symmetry-equivariant map from dodecahedral flags to Q6 squares. Such a map must be explicitly constructed and checked against the relevant group actions before it can be called geometric.

The six antipodal pairs of icosahedral vertices are another useful six-element structure. They are not, by themselves, a canonical identification with the six coordinate directions of Q6: an explicit labeling and equivariance statement are still required.

## 3. What the count does and does not explain about f

The polynomial previously recorded is

\[
f(x)=\frac12+\frac{x}{120}+\frac{x^2}{240}.
\]

The denominators can be rewritten using the counts above:

\[
f(x)=\frac12+\frac{x}{N_{\mathrm{flag}}}
              +\frac{x^2}{N_{Q_6}^{(2)}}.
\]

That rewrite is exact, but it is not yet a derivation. To derive the coefficients from geometry one would need a canonical operator or bilinear form whose normalization produces, respectively, the flag count and the square-face count, and then prove that its functional calculus is quadratic.

The earlier RGS interpolation is a separate exact algebraic reconstruction on the selected three-point spectrum:

\[
L_{\mathrm{red}}=\operatorname{diag}(0,4,6),\qquad
f(0)=\frac12,\quad f(4)=\frac35,\quad f(6)=\frac7{10}.
\]

Solving these three constraints gives the displayed coefficients. Since three data points determine a polynomial of degree at most two, the zero interpolation residual is not an independent geometric validation.

Indeed, for any constant c,

\[
f_c(x)=f(x)+c\,x(x-4)(x-6)
\]

has the same values at 0, 4 and 6. Thus even the three spectral constraints do not determine a unique polynomial unless the degree-at-most-two condition is independently justified.

## 4. Falsifiable next construction

A genuine geometric derivation must supply all of the following:

1. A concrete bijection (or chain map) between the 120 dodecahedral flags and a specified 120-element half of the 240 Q6 squares.
2. The second sheet and its involution, including the action on incidence data.
3. Equivariance under the icosahedral/dodecahedral symmetry group and the relevant Q6 symmetry subgroup.
4. An explicitly defined operator assembled from the incidence maps, with a stated inner product and normalization.
5. A proof that its restriction to the RGS/Q6 reduced sector has the required quadratic functional calculus, without fitting the three target eigenvalues first.
6. Stability under a change of labeling and under an independently generated coordinate realization.

Until these conditions are met, the proper epistemic label is **CANDIDATE correspondence**, not PROVED geometric origin.

## 5. Audit implementation

The companion audit checks exact combinatorial counts and rational interpolation, and records the non-uniqueness obstruction. Its tests are finite arithmetic checks; they do not certify the missing geometric map.
