# Q6: first explicit interior-Jacobian monomial basis

**Status:** degree-one basis EXACT_CERTIFICATE; degrees 2–5 and explicit residue-pairing matrices OPEN.

## Degree one

For the standard permutohedron
\[
\Pi_6=\operatorname{conv}\{\sigma(0,1,2,3,4,5):\sigma\in S_6\},
\]
the relative-interior lattice points are exactly the integer vectors
\[
x=(x_1,\ldots,x_6),\quad 0\le x_i\le5,\quad
\sum_i x_i=15,
\]
satisfying the strict majorization inequalities
\[
\sum_{i=1}^{r}x_{(i)}>\frac{r(r-1)}2,
\qquad r=1,\ldots,5,
\]
where \(x_{(1)}\le\cdots\le x_{(6)}\) is the sorted coordinate list.

The exact enumeration yields 560 distinct points. In degree one the interior module is the span of the interior support monomials, and the universal-field dimension certificate already gives \(\dim R^1_{\mathrm{Int},f}=560\). Therefore these 560 monomials form a basis:
\[
\boxed{
\mathcal E_1=
\{y^{(x_1,x_2,x_3,x_4,x_5)-(0,1,2,3,4)}:
x\in\operatorname{Int}(\Pi_6)\cap M\}.
}
\]
Here the sixth exponent is determined by the affine-lattice relation \(\sum_i x_i=15\); the displayed five coordinates are the chosen basis of the rank-five character lattice.

The complete lexicographically ordered list, with both affine lattice coordinates and Laurent exponent coordinates, is committed in `data/q6_interior_jacobian_degree1_basis.csv`. The generator and exact regression tests are:
- `scripts/q6_interior_jacobian_degree1_basis.py`
- `tests/test_q6_interior_jacobian_degree1_basis.py`

This supplies explicit representatives for the 560-dimensional \(R^1_{\mathrm{Int},f}\) side. It does **not** give a basis of \(R^5_{\mathrm{Int},f}\), a residue normalization, or the entries of the perfect pairing matrix. Giesler duality proves that the opposite graded piece has dimension 560 and pairs perfectly, but a chosen dual basis still requires an explicit trace/residue computation.

## Exact status

- **EXACT_CERTIFICATE:** 560 degree-one interior monomials, distinct and in bijection with the already certified dimension of \(R^1_{\mathrm{Int},f}\).
- **OPEN:** explicit bases in degrees 2, 3, 4, 5.
- **OPEN:** residue representatives/comparison maps and normalization.
- **OPEN:** all numerical blocks \(M^{(k)}\), including the \(560\times560\) endpoint pairing.

