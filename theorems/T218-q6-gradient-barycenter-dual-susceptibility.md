# T218 — Gradient–barycenter susceptibility on the Q6 barycentric subdivision

**Status:** EXACT LOCAL LEMMA + NUMERICAL IDENTITY CHECK. **Not** a discrete Hodge-star theorem.

This note tests whether the gradient–barycenter law can contribute to the missing geometric part of T208/T210. It can: it supplies a positive local susceptibility tensor on each top-dimensional simplex of the barycentric subdivision. It does not construct the dual cell incidence maps and does not repair the same-primal-carrier rank obstruction.

## 1. Exact gradient–barycenter law

Let landmarks (x_i\in\mathbb R^n), positive base weights (a_i), and a gradient (g\in\mathbb R^n) be given. Define
[
p_i(\tau)=\frac{a_i e^{\tau g\cdot x_i}}{\sum_j a_j e^{\tau g\cdot x_j}},
\qquad c(\tau)=\sum_i p_i(\tau)x_i.
]
Then, exactly,
[
\boxed{\frac{dc}{d\tau}=\Sigma(\tau)g,\qquad
\Sigma(\tau)=\sum_i p_i(\tau)(x_i-c)(x_i-c)^T.}
]
Indeed (p_i'=p_i(g\cdot x_i-g\cdot c)); substituting into (c'=\sum_i p_i'x_i) gives the covariance formula. For an affinely spanning landmark set, (\Sigma(\tau)) is positive definite; otherwise it is positive definite on the affine tangent span and zero on its orthogonal complement.

This is the T170/T171 susceptibility identity, not an assumption about a Hodge operator.

## 2. Barycentric subdivision of the cubical 6-cell

For every cubical face (F\subset I^6), let (b_F\in\mathbb R^6) be its Euclidean barycenter. The barycentric subdivision has one 6-simplex for every maximal flag
[
F_0\subset F_1\subset\cdots\subset F_6=I^6,
\qquad \dim F_j=j.
]
A maximal flag is determined by:
- an ordering of the six coordinate axes (\(6!\) choices);
- a starting cube vertex (\(2^6\) choices).

Thus there are exactly
[
6!\,2^6=46,080
]
top-dimensional barycentric simplices.

For a representative flag, choose the order (1,\ldots,6) and starting vertex (0). Its seven barycenters are
[
x_k=\tfrac12(\underbrace{1,\ldots,1}_{k},
\underbrace{0,\ldots,0}_{6-k}),\qquad k=0,\ldots,6.
]
The homogeneous determinant of these seven points has absolute value (2^{-6}=1/64); hence they are affinely independent. Every other maximal-flag simplex is its image under a coordinate permutation, coordinate reflections, and a translation. All are therefore nondegenerate and have congruent covariance spectra.

With equal landmark weights at (\tau=0), the local susceptibility is
[
\Sigma_T=\frac17\sum_{k=0}^6(x_k-\bar x_T)(x_k-\bar x_T)^T
=\frac1{196}
\begin{pmatrix}
6&5&4&3&2&1\\
5&10&8&6&4&2\\
4&8&12&9&6&3\\
3&6&9&12&8&4\\
2&4&6&8&10&5\\
1&2&3&4&5&6
\end{pmatrix}.
]
This matrix is positive definite. Other flags give (P\Sigma_TP^T) for a signed permutation matrix (P).

## 3. What this contributes to the dual-block construction

For each barycentric top simplex (T), the tensor (\Sigma_T) is a local, positive gradient-response/susceptibility tensor. It can be used to:

1. measure how a linear potential displaces the simplex landmark barycenter;
2. define local quadrature and centroid-response diagnostics on barycentric dual blocks;
3. compare local response tensors after the T209 (3+3) split and the PSU block metric;
4. assemble a volume-weighted response tensor on a dual block, restricting it to that block's affine tangent span.

For a dual block of dimension (q<6), its covariance has rank at most (q). This is expected: it is a tangent susceptibility, not a nondegenerate ambient 6D metric. Do not invert it in the ambient space.

The T209 metric ansatz (G=\operatorname{diag}(g_\parallel I_3,g_\perp I_3)) must remain an explicit independent input. Under a linear coordinate map (A), the response transforms covariantly as (\Sigma\mapsto A\Sigma A^T). The hyperoctahedrally averaged Q6 flag family is isotropic; it cannot by itself generate the PSU anisotropy.

## 4. What it does not prove

The susceptibility law does **not**:
- supply the primal-to-dual incidence map;
- identify absolute and relative boundary subcomplexes;
- prove Poincare–Lefschetz duality;
- define a discrete Hodge star or prove its double-star identity;
- establish a (V_6\to H^2) coupling;
- produce a distinguished \(\sqrt3\) in Q6.

In particular, T192 already checked the 64-point Q6 carrier and its polar caps: the response law holds numerically to about (10^{-11}), the two caps are isotropic, and the polar covariance ratio is \((c_o/c_i)^2\). Its \(\sqrt3\)-crossings under a parameter sweep were generic, not a distinguished signature. The earlier T098 tetrahedral covariance coefficient is specific to its 3D tetrahedron and must not be copied into this 6D construction.

## 5. Correct role in T210's next geometric stage

Keep the tasks separate:

- **Topology / duality:** construct the barycentric dual blocks (D(F)), their orientations, and the relative boundary chain complex; certify the incidence identity exactly.
- **Geometry / response:** attach (\Sigma_T) to each barycentric 6-simplex, transform it with the declared PSU metric, and assemble tangent-restricted block susceptibilities.
- **Hodge operator:** only after the primal/dual chain complexes and metric inner products are fixed, construct the primal/dual Hodge pair and test the signed double-star relation.

**Verdict:** the gradient–barycenter law is useful as a local geometric metric/response ingredient and as an independent diagnostic for the barycentric dual. It is not the missing duality itself.
