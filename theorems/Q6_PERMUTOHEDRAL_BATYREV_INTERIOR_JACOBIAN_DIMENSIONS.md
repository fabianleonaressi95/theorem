# Q6 permutohedral Batyrev interior-Jacobian dimension theorem

**Status:** proved exactly over the universal coefficient field for the degree-one and degree-two dimensions and for the degree-three lower bound; the exact degree-three relation rank remains open.

## 1. Lattice polytope and generic hypersurface

Let
\[
M=\{m\in\mathbb Z^6:\sum_{i=1}^6m_i=0\},\qquad
b=(0,1,2,3,4,5),
\]
and let
\[
\Pi_6=\operatorname{conv}\{\sigma(b):\sigma\in S_6\},
\qquad \Delta=\Pi_6-b\subset M_\mathbb R.
\]
Write
\[
\mathcal P=\Pi_6\cap(b+M).
\]
Exact enumeration against the 62 facet inequalities gives
\[
|\mathcal P|=2932,\qquad
|\operatorname{Int}(\Pi_6)\cap(b+M)|=560.
\]
For each \(x\in\mathcal P\), let \(A_x\) be algebraically independent over \(\mathbb Q\), and set
\[
K=\mathbb Q(A_x:x\in\mathcal P),\qquad
f_A(y)=\sum_{x\in\mathcal P}A_x y^{x-b}.
\]
The generic point of the coefficient space belongs to the nondegenerate locus, so the Batyrev and Giesler constructions apply over \(K\).

For each nonempty proper subset \(S\subset[6]\), put \(k=|S|\). The corresponding facet form is
\[
\lambda_S(x)=\sum_{i\in S}x_i-\frac{k(k-1)}2,
\]
and its Giesler facet generator is
\[
g_S(f_A)=x_0\sum_{x\in\mathcal P}A_x\lambda_S(x)y^{x-b}.
\]
The 62 forms are nonnegative on \(\mathcal P\), and their zero sets are precisely the corresponding facets.

## 2. Theorem

**Theorem.** For the universal generic Laurent polynomial \(f_A\) above, the following statements hold.

1. The first Batyrev Jacobian component has dimension
   \[
   \dim_K R_{f_A}^1=2926,
   \qquad
   \dim_K R_{\mathrm{Int},f_A}^1=560.
   \]

2. The second interior-Jacobian component has the exact dimension
   \[
   \boxed{\dim_K R_{\mathrm{Int},f_A}^2=5199.}
   \]

3. The full Batyrev Jacobian component in degree two has dimension
   \[
   \boxed{\dim_K R_{f_A}^2=45106.}
   \]

4. The third interior-Jacobian component satisfies
   \[
   \boxed{\dim_K R_{\mathrm{Int},f_A}^3\ge55884.}
   \]
   No equality is asserted: the exact rank of the degree-three relation space is not determined by the present argument.

All dimensions are over the rational function field \(K\); none is inferred from a floating-point matrix rank or from a rational specialization of the coefficients.

## 3. Proof

### 3.1 Degree one

The degree-one semigroup component has one monomial for each point of \(\mathcal P\), hence dimension 2932. The six logarithmic Jacobian generators are
\[
F_0=x_0f_A,\qquad
F_j=x_0y_j\frac{\partial f_A}{\partial y_j},
\quad j=1,\ldots,5.
\]
They are linearly independent: a linear dependence would give an affine-linear function vanishing on the support \(\mathcal P-b\). The support affinely spans \(M_\mathbb R\); an exact unimodular witness is \(b\) together with its five adjacent transpositions, whose difference matrix in the first five coordinates has determinant \(+1\). Thus
\[
\dim_KR_{f_A}^1=2932-6=2926.
\]
By Giesler's definition, \(R_{\mathrm{Int},f_A}^1\cong L^*(\Delta)\), so its dimension is the interior count 560.

### 3.2 Degree two of the interior module

Giesler's Proposition 3.3 presents
\[
R_{\mathrm{Int},f_A}^2\cong L^*(2\Delta)/U_{f_A,2}.
\]
For degree two, the generators in that proposition are linearly independent. Exact lattice enumeration gives
\[
\ell^*(2\Delta)=27281.
\]
For a facet \(\gamma_S\), exact relative-interior enumeration gives
\[
\ell^*(2\gamma_S)=
\begin{cases}
1281,&|S|=1\text{ or }5,\\
79,&|S|=2\text{ or }4,\\
49,&|S|=3.
\end{cases}
\]
There are respectively 6, 15, 20, 15, and 6 subsets of these sizes. Hence
\[
\sum_{S}\ell^*(2\gamma_S)
=12(1281)+30(79)+20(49)=18722.
\]
The six distinguished-facet families contribute \(6\cdot560=3360\) independent relations. Therefore
\[
\dim_KU_{f_A,2}=3360+18722=22082
\]
and
\[
\dim_KR_{\mathrm{Int},f_A}^2=27281-22082=5199.
\]

### 3.3 Degree two of the full Batyrev Jacobian ring

For a nondegenerate Laurent polynomial, the logarithmic Jacobian generators form a regular sequence of length \(n+1=6\) in the Cohen–Macaulay semigroup ring (Batyrev–Cox, Theorem 4.8). Consequently
\[
H_{R_{f_A}}(t)=H_{S_\Delta}(t)(1-t)^6,
\qquad
\dim S_\Delta^j=|j\Delta\cap M|.
\]
The exact counts are
\[
|\Delta\cap M|=2932,\qquad |2\Delta\cap M|=62683.
\]
Taking the coefficient of \(t^2\) gives
\[
\dim_KR_{f_A}^2
=62683-6(2932)+\binom62
=45106.
\]

### 3.4 Degree three: a rigorous lower bound

Giesler's Proposition 3.3 gives
\[
R_{\mathrm{Int},f_A}^3\cong L^*(3\Delta)/U_{f_A,3}.
\]
Exact enumeration gives
\[
\ell^*(3\Delta)=238292.
\]
The displayed generators of \(U_{f_A,3}\) consist of two families:

- six distinguished facets multiplied by admissible interior lattice points of \(2\Delta\); their number is at most \(6\ell^*(2\Delta)=6(27281)\);
- all facets multiplied by relative-interior lattice points of the corresponding doubled facets; their total number is \(18722\).

Thus the number of listed generators is bounded above by
\[
6(27281)+18722=182408.
\]
The dimension of a span is at most the number of its listed generators, whether or not those generators are independent. It follows that
\[
\dim_KU_{f_A,3}\le182408,
\]
and therefore
\[
\dim_KR_{\mathrm{Int},f_A}^3
\ge238292-182408=55884.
\]
This argument does not assume degree-three independence. Giesler's independence assertion is specific to degree two; consequently the exact degree-three rank and the exact dimension remain open.

## 4. Reproducibility and proof boundary

The integer counts, facet-orbit counts, affine-span determinant, and stated dimension arithmetic are implemented in:

- `scripts/q6_permutohedral_batyrev_jacobian.py`
- `tests/test_q6_permutohedral_batyrev_jacobian.py`

The audit uses integer enumeration and fraction-free Bareiss elimination. The mathematical conclusions above use only the exact counts and the cited regular-sequence / quotient theorems.

**Not proved here:** the exact rank of \(U_{f_A,3}\); a rational coefficient specialization with an explicit nondegeneracy certificate; higher interior-module dimensions; an explicit period-map matrix; or an identification of \(R_{\mathrm{Int},f_A}\) with the Q6 AHK Chow ring. In particular, the value 5199 is not an AHK Chow dimension, and the lower bound 55884 is not an equality claim.

## References

- J. Giesler, *Jacobian rings and the infinitesimal Torelli Theorem*, arXiv:2601.17765v5 (2026), especially Proposition 3.3 and Remark 3.1.
- V. V. Batyrev and D. A. Cox, *On the Hodge Structure of Projective Hypersurfaces in Toric Varieties* (1994), Theorem 4.8.
