# Q6 permutohedral facet-form collapse: exact obstruction to the naive AHK–Giesler degree-one map

**Status:** EXACT_CERTIFICATE — exact integer identity and finite audit. This is a no-go result for one proposed map, not a no-go theorem for every possible AHK–Giesler comparison.

## 1. Setup

Let
\[
b=(0,1,2,3,4,5),\qquad
\Pi_6=\operatorname{conv}\{\sigma(b):\sigma\in S_6\}.
\]
Let \(\mathcal P=\Pi_6\cap(b+M)\), with \(|\mathcal P|=2932\), and let
\[
f_A(y)=\sum_{x\in\mathcal P}A_x y^{x-b}
\]
over the universal coefficient field \(K=\mathbb Q(A_x:x\in\mathcal P)\).

For a nonempty proper subset \(S\subset[6]\), write \(k=|S|\) and
\[
\lambda_S(x)=\sum_{i\in S}x_i-\frac{k(k-1)}2.
\]
Use the repository's affine facet-slack expression (which is distinct from Giesler's actual root Laurent polynomials \(w_{-\alpha}(f)\) in Corollary 8.4) and the logarithmic Jacobian generators recorded in the Q6 Giesler card:
\[
g_S(f_A)=x_0\sum_{x\in\mathcal P}A_x\lambda_S(x)y^{x-b},
\quad
F_0=x_0f_A,\quad
F_j=x_0y_j\frac{\partial f_A}{\partial y_j}\quad(1\leq j\leq5).
\]

## 2. Exact identity

Since \(\sum_i(x_i-b_i)=0\), for every \(S\) one has
\[
\lambda_S(x)=
\left(\sum_{i\in S}b_i-\frac{k(k-1)}2\right)
+\sum_{j=1}^5
(\mathbf1_{j\in S}-\mathbf1_{6\in S})(x_j-b_j).
\]
Multiplying by \(A_xy^{x-b}\), summing over all lattice points, and using
\[
F_j=x_0\sum_{x\in\mathcal P}A_x(x_j-b_j)y^{x-b},
\]
gives the identity in the degree-one semigroup component:
\[
\boxed{
g_S(f_A)=
\left(\sum_{i\in S}b_i-\frac{k(k-1)}2\right)F_0
+\sum_{j=1}^5
(\mathbf1_{j\in S}-\mathbf1_{6\in S})F_j.
}
\]

This holds for every coefficient vector, not merely generically, and over \(\mathbb Z[A_x]\). In particular it holds over \(K\).

## 3. Rank consequence

The 62 vectors \(g_S(f_A)\) lie in the six-dimensional span of \(F_0,\ldots,F_5\). The span has dimension exactly six: the six singleton subsets give the six affine coordinate functions \(x_1,\ldots,x_6\), which are linearly independent as functions on the affine hyperplane \(\sum_i x_i=15\). Equivalently, the exact \(62\times6\) coefficient matrix of the displayed identity has rational rank six.

Thus
\[
\operatorname{rank}_K\{g_S(f_A):\varnothing\ne S\subsetneq[6]\}=6
\]
provided the six logarithmic Jacobian generators are independent, as already certified in the Q6 Batyrev card. More importantly, independently of that rank statement,
\[
\operatorname{span}_K\{g_S(f_A)\}
\subseteq\operatorname{span}_K\{F_0,\ldots,F_5\}.
\]

Therefore every \(g_S\) vanishes in the quotient by \((F_0,\ldots,F_5)\). It cannot be the image of a nonzero AHK divisor class under a proposed degree-one map into that quotient.

## 4. Consequence for the AHK comparison

The full Q6 Hodge-12 AHK Chow ring has
\[
\dim A^1(M_{12}^{\rm full})=57.
\]
The 62 facet expressions above have only a six-dimensional span before quotienting and become zero after quotienting by the six logarithmic Jacobian generators. Hence the naive assignment
\[
x_S\longmapsto[g_S(f_A)]
\]
does **not** define a useful injective realization of \(A^1(M_{12}^{\rm full})\) in the Batyrev logarithmic-Jacobian quotient. This failure is exact, not a numerical rank artefact.

This calculation audits only the repository's facet-slack candidate; it is not an obstruction to Giesler's actual Kodaira–Spencer construction. In Giesler's Corollary 8.4 the additional kernel vectors are \(w_{-\alpha}(f)=\sum_m\operatorname{ht}_{-\alpha}(m)a_mx^{m-\alpha}\), indexed by Demazure roots of the minimal-model fan. The Q6 root audit proves that this root set is empty, so the Giesler kernel has only the five torus logarithmic directions. This does not rule out a comparison through:
- a different graded piece of \(R_{\mathrm{Int},f_A}\);
- the full deformation space or the period-map target in Giesler's infinitesimal Torelli theorem;
- a residue/polarization construction;
- a quotient, primitive subspace, or associated graded built from a separately defined filtration.

Any such map must be defined independently of the collapsed facet assignment and checked against the exact dimensions.

## 5. Reproducibility

Run:

~~~bash
python scripts/q6_giesler_ahk_degree1_obstruction.py
python -m unittest tests.test_q6_giesler_ahk_degree1_obstruction
~~~

Regression-test source: tests/test_q6_giesler_ahk_degree1_obstruction.py.

The audit enumerates all 2,932 lattice points, checks all 62 affine identities (181,784 exact integer checks), verifies the 560 interior points, and computes the \(62\times6\) coefficient rank over \(\mathbb Q\) using exact fractions.

## 6. Status

- Affine facet/Jacobian identity: **PROVED**.
- Exact finite enumeration and coefficient rank: **EXACT_CERTIFICATE**.
- Naive AHK divisor-to-facet-generator map: **OBSTRUCTED**.
- Alternative AHK–Giesler graded map: **OPEN**.
- Pairing compatibility with Adiprasito's biased Poincaré duality: **OPEN**.

## References

- Existing Q6 Giesler/Kodaira–Spencer theorem: theorems/Q6_PERMUTOHEDRAL_KODAIRA_SPENCER_TORELLI_THEOREM.md.
- Exact universal-field Jacobian dimensions: theorems/Q6_PERMUTOHEDRAL_BATYREV_INTERIOR_JACOBIAN_DIMENSIONS.md.
- Full Q6 Hodge-12 AHK Chow ring: theorems/Q6_FULL_HODGE12_AHK_PERMUTOHEDRAL_THEOREM.md.
- Giesler, The Kodaira–Spencer map for minimal toric hypersurfaces, arXiv:2203.01092.
