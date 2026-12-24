# Q6–AHK–D5 Bergman-spherical Gram matrix: exact reduction and numerical audit

**Status: EXACT_REDUCTION + NUMERIC.** The Bergman tangent metric, the 126 gap-monomial basis, and an exact five-dimensional Gaussian-cone integral for every Gram entry are fixed. A scrambled-Sobol implementation supplies numerical estimates. The entries are not yet certified to rigorous intervals, and the Riesz coefficient vector is **not** claimed computed.

## 1. Metric is fixed by the D5 geometry

Use the type-IV domain
\[
N(z)=1-2z^\dagger z+|z^Tz|^2,\qquad
g_{i\bar j}=-5\,\partial_i\partial_{\bar j}\log N(z).
\]
At the origin, \(N(0)=1\), \(N_i(0)=0\), and \(N_{i\bar j}(0)=-2\delta_{ij}\). Hence
\[
\boxed{g_{i\bar j}(0)=10\delta_{ij}.}
\]
With the real Riemannian convention \(ds^2=2\operatorname{Re}(g_{i\bar j}dz_i\,d\bar z_j)\) and \(z=(q+ip)/\sqrt2\), this is ten times the standard Euclidean metric on the real tangent space. Transport through the fixed orthogonal A5 intertwiner therefore gives
\[
\langle x,y\rangle_B=10\sum_{i=1}^6x_iy_i
\quad\text{on }V=\{x\in\mathbb R^6:\sum_i x_i=0\}.
\]
Thus the unit sphere \(S_B(V)\) is the Euclidean sphere of radius \(10^{-1/2}\), with normalized surface measure. There is no remaining free metric parameter in the Riesz system once the D5 tangent convention in the signed-current theorem is adopted.

For homogeneous degree-five splines, replacing the Euclidean unit sphere by this sphere multiplies every Gram entry by
\[
(10^{-1/2})^{10}=\boxed{10^{-5}}.
\]

## 2. The 126 orbit sums become all degree-five gap monomials

Fix a Weyl chamber
\[
x_{\pi_1}>x_{\pi_2}>\cdots>x_{\pi_6}
\]
and define its positive gaps
\[
d_j=x_{\pi_j}-x_{\pi_{j+1}},\qquad 1\le j\le5.
\]
The maximal cone rays are the prefix flats
\(F_j=\{\pi_1,\ldots,\pi_j\}\). Since
\(u_{F_j}=\mathbf1_{F_j}-(j/6)\mathbf1\), the conical coordinate of \(u_{F_j}\) is exactly \(d_j\); equivalently, the piecewise-linear generator \(y_{F_j}\) restricts to \(d_j\) on this chamber.

For a basis orbit sum \(B_{a,b}\), with \(a=(a_1,\ldots,a_k)\) a positive composition of 5 and \(b=(b_1,\ldots,b_{k+1})\) a positive composition of 6, put
\[
s_r=b_1+\cdots+b_r.
\]
Exactly one chain in the orbit sum is supported in the chosen maximal cone. Therefore
\[
B_{a,b}|_{C_\pi}=\prod_{r=1}^k d_{s_r}^{a_r}
=\prod_{j=1}^5d_j^{\alpha_j},
\qquad
\alpha_{s_r}=a_r,\quad \alpha_j=0\text{ otherwise}.
\]
This gives a bijection from the 126 orbit labels to all exponent vectors
\[
\alpha\in\mathbb Z_{\ge0}^5,\qquad |\alpha|=5,
\]
because \(\binom{5+5-1}{5-1}=126\). The invariant spline basis is thus the complete monomial basis of homogeneous degree five in the five chamber gaps.

For two basis labels \(p,q\), write \(\gamma(p,q)=\alpha(p)+\alpha(q)\). It has total degree ten. Weyl invariance means the normalized sphere integral over all 720 chambers equals the conditional integral over any one chamber.

## 3. Exact Gaussian-cone integral for every Gram entry

Let \(X\) be a standard isotropic Gaussian in the five-dimensional Euclidean space \(V\), write \(X=RU\) with \(U\) uniform on the Euclidean unit sphere, and let \(R=\|X\|\). The radial variable is independent of \(U\), and
\[
\mathbb E[R^{10}]
=2^5\frac{\Gamma(15/2)}{\Gamma(5/2)}
=\boxed{45045}.
\]
If \(Z_1,\ldots,Z_6\) are independent standard real Gaussians, then
\(X_i=Z_i-\bar Z\) is standard isotropic Gaussian on \(V\), and subtracting the common mean does not change the ordered gaps. Let
\[
D_j=Z_{(j)}-Z_{(j+1)}>0
\]
for the descending order statistics. The joint density of \(D=(D_1,\ldots,D_5)\) is
\[
f_D(d)=\frac{30\sqrt3}{\pi^{5/2}}
\exp\!\left(-\frac12d^TCd\right)
\mathbf1_{\{d_j>0\}},
\qquad
C_{ij}=\min(i,j)-\frac{ij}{6}.
\]
The matrix \(C\) is the inverse of the type-A5 Cartan matrix and \(\det C=1/6\). The density constant follows equivalently by conditioning the centered Gaussian on one of its 720 equiprobable order chambers.

Consequently, for the normalized Bergman-spherical Gram matrix
\[
G_{pq}=\int_{S_B(V)}B_p(u)B_q(u)\,d\omega_B(u),
\]
we have the exact formula
\[
\boxed{
G_{pq}
=\frac{2\sqrt3}{3003\,10^5\pi^{5/2}}
\int_{\mathbb R_{>0}^5}
d_1^{\gamma_1}\cdots d_5^{\gamma_5}
\exp\!\left(-\frac12d^TCd\right)\,d^5d.
}
\tag{3.1}
\]
This is an exact convergent integral expression for all 15,876 entries. Equivalently, if
\[
F(s)=\int_{\mathbb R_{>0}^5}\exp\!\left(-\tfrac12d^TCd+s^Td\right)\,d^5d,
\]
then the unscaled moment indexed by \(\gamma\) is \(\partial_s^\gamma F(0)\). This generating-function form is the target for a future exact/interval recurrence. Since \(G_{pq}\) depends only on the sum exponent \(\gamma\), the full matrix uses only
\[
\boxed{\binom{10+5-1}{5-1}=1001}
\]
distinct degree-ten moments.

The matrix is mathematically positive definite: a nonzero homogeneous polynomial in the five gaps cannot vanish on the open positive orthant, and the cone density is strictly positive there. Thus the exact Riesz solution \(Gc=t\) exists uniquely.


## 4. Integration-by-parts recurrence on all coordinate faces

The moment problem admits a finite-dimensional boundary recurrence. This is an exact identity, not yet a numerical evaluation of the moments.

For a nonempty coordinate set (J\subseteq\{1,\ldots,5\}), let (C_J) be the principal submatrix of (C), and define
\[
M_J(\alpha)=\int_{\mathbb R_{>0}^{J}}
d^\alpha\exp\!\left(-\tfrac12d_J^TC_Jd_J\right)\,d^{|J|}d,
\qquad \alpha\in\mathbb Z_{\ge0}^{J}.
\]
Set (M_\varnothing=1). Integrating the derivative of
(d^\alpha\exp(-d_J^TC_Jd_J/2)) in coordinate (i\in J), with the lower-face term retained, gives
\[
\boxed{
\sum_{j\in J}(C_J)_{ij}M_J(\alpha+e_j)
=
\alpha_iM_J(\alpha-e_i)
+\mathbf1_{\{\alpha_i=0\}}M_{J\setminus\{i\}}(\alpha|_{J\setminus\{i\}}).
}
\tag{4.1}
\]
The first term on the right is interpreted as zero when \(\alpha_i=0\). Since every principal submatrix (C_J) is positive definite, the (|J|\) equations can be inverted:
\[
M_J(\alpha+e_j)=
\sum_{i\in J}(C_J^{-1})_{ji}
\left[
\alpha_iM_J(\alpha-e_i)
+\mathbf1_{\{\alpha_i=0\}}M_{J\setminus\{i\}}(\alpha|_{J\setminus\{i\}})
\right].
\tag{4.2}
\]
Thus moments of degree (n+1) on a face are reduced to degree (n-1) moments on the same face and degree (n) moments on codimension-one boundary faces. Repeating over the Boolean face lattice gives a triangular recursion in face dimension, once the zero-degree base integrals (M_J(0)) are known.

For the full five-dimensional face, normalization of the ordered-gap density fixes
\[
M_{\{1,\ldots,5\}}(0)=\frac{\pi^{5/2}}{30\sqrt3}.
\]
The remaining (M_J(0)), for proper nonempty (J), are orthant Gaussian integrals for the principal submatrices (C_J). They are the explicit base-data bottleneck; they must be evaluated or enclosed rigorously before (4.1) yields certified degree-ten moments. Different choices of \(\alpha\) leading to the same target moment provide exact recurrence-consistency checks.

This recurrence identifies the next rigorous route: certify the 30 proper nonempty-face base integrals, propagate (4.1) to all 1,001 degree-ten moments on the full face, assemble (G), and only then solve (Gc=t) with interval error propagation. No coefficients are inferred from the current QMC matrix.

## 5. Numerical implementation and observed conditioning

The script \`scripts/q6_ahk_degree5_bergman_gram.py\` implements the normalized-sphere expectation using independently scrambled Sobol points. Each point is generated by projecting six independent standard Gaussians to \(V\), normalizing to the Euclidean unit sphere, sorting the coordinates, and evaluating the 126 gap monomials. The result is multiplied by \(10^{-5}\) for the Bergman radius. Independent scrambles provide an empirical standard-error estimate.

Reproduce the default run:
\[
\texttt{python scripts/q6\_ahk\_degree5\_bergman\_gram.py --m 17 --scrambles 4 --output /tmp/q6\_ahk\_bergman\_gram.csv}.
\]
Here each scramble uses \(2^{17}\) points. A local exploratory run with four scrambles gave:
- estimated condition number \(\kappa_2(G)\approx6.11\times10^6\);
- smallest and largest estimated eigenvalues approximately \(1.78\times10^{-14}\) and \(1.09\times10^{-7}\);
- maximum entrywise relative scramble standard error below one percent for that run.

These are **NUMERIC diagnostics**, not rigorous bounds. More importantly, solving \(Gc=t\) from these approximate entries amplifies the quadrature uncertainty: independent runs at different sample counts produced materially different coefficient vectors. Therefore the script deliberately does **not** publish a Riesz coefficient vector. Reporting one at this stage would be false precision.

## 6. Exact and open parts

**Exact**
1. The metric at the D5 origin is \(10I\), fixing the sphere radius and the factor \(10^{-5}\).
2. The 126 invariant orbit sums restrict chamberwise to all degree-five monomials in five positive gaps.
3. Every Gram entry is the explicit integral (3.1), with a specified positive-definite quadratic form and exact prefactor.
4. Only 1,001 distinct moments are required.
5. The exact Gram matrix is positive definite, so the Riesz vector exists uniquely.

**Numerical**
1. Scrambled-Sobol estimates of the Gram matrix and its condition number.
2. Empirical entrywise scramble standard errors.

**Still open**
1. Certified values/intervals for the 30 proper nonempty-face base integrals \\(M_J(0)\\), then propagation of recurrence (4.1) to the 1,001 full-face degree-ten moments.
2. A validated solve of \(Gc=t\) with propagated interval errors.
3. Explicit certified coefficients \(c_1,\ldots,c_{126}\).

The exact AHK degree vector \(t\) remains the integer vector in \`data/q6_ahk_degree5_chow_vector.csv\`; it is not replaced by a numerical fit.

## 7. Reproducibility

Run:
\[
\texttt{python -m unittest tests.test\_q6\_ahk\_degree5\_bergman\_gram}
\]
The tests check the 126-monomial bijection, the inverse-Cartan gap form, its determinant, the radial tenth moment, and symmetry/positive-semidefiniteness of a small independently scrambled numerical Gram estimate.

## References and internal dependencies

- \`theorems/Q6_AHK_D5_SIGNED_CURRENT_FORMAL_THEOREM.md\`, especially the fixed D5 Bergman tangent metric and the canonical Riesz theorem.
- \`theorems/T002-d5-bergman-volume-density.md\`, which computes the type-IV Bergman metric and volume density.
- \`theorems/Q6_AHK_D5_RIESZ_EXPLICIT_BASIS.md\`, the canonical 126-element orbit-sum basis.
- \`theorems/Q6_AHK_DEGREE5_EXACT_CHOW_VECTOR.md\`, the exact integer degree vector.
- \`scripts/q6_ahk_degree5_bergman_gram.py\` and \`tests/test_q6_ahk_degree5_bergman_gram.py\`.


## 8. Exact rational audit of the 30 face bases (follow-up)

The face-base problem has now been reduced further, without promoting an unevaluated
integral to a certified number. The new module
`scripts/q6_ahk_degree5_face_base_integrals.py` enumerates all 30 nonempty proper
coordinate subsets (J\subsetneq\{1,\ldots,5\}), computes each principal
matrix (C_J), its determinant and inverse **exactly over \\(\\mathbb Q\\)**,
and records the corresponding Gaussian correlation matrix.

The identity used is
\[
M_J(0)=\frac{(2\pi)^{|J|/2}}{\sqrt{\det C_J}}\,
\Pr(Y_J>0),\qquad Y_J\sim N(0,C_J^{-1}).
\]
For dimensions 1, 2 and 3, the centered Gaussian orthant probabilities are
given by the exact formulas
\[
P_1=\tfrac12,\quad
P_2=\tfrac14+\frac{\arcsin\rho_{12}}{2\pi},\quad
P_3=\tfrac18+\frac{\arcsin\rho_{12}+\arcsin\rho_{13}
+\arcsin\rho_{23}}{4\pi}.
\]
Thus 25 of the 30 face bases have explicit arcsine expressions once their
exact rational correlation data are substituted. The five dimension-four
faces still require their four-variate centered Gaussian orthant probabilities;
these are **not** replaced by unvalidated floating-point values.

The reflection (i\mapsto6-i) preserves (C) and identifies face integrals.
It reduces the 30 bases to 18 distinct symmetry representatives, distributed
as 3, 6, 6, 3 in dimensions 1 through 4. In particular, only three inequivalent
four-dimensional orthant bases remain. This is a genuine reduction of the
certification workload, not a completion of it.

A separate reproducible evaluator, `scripts/q6_ahk_d5_face_base_integrals.py`,
writes a complete 31-row table (30 proper faces plus the full face) to CSV
and JSON. It evaluates dimensions 1, 2 and 3 from their closed arcsine formulas,
and uses the normalization value for the full five-dimensional face. This
accounts for 26 exact-formula rows in the complete table (25 proper faces plus
the full face). The five dimension-four faces are estimated by independently
scrambled-Sobol evaluations of their four-variate orthant probabilities and
are explicitly marked `NUMERIC_QMC`; the summary sets
`interval_certified=false`. The CI artifact contains both face tables and the
126-by-126 Gram estimate. These QMC rows are diagnostics only and do not close
the interval-certification gap.

Run the exact rational audit and its tests:
\[
\texttt{python -m unittest tests.test\_q6\_ahk\_degree5\_face\_base\_integrals}
\]
\[
\texttt{python -m scripts.q6\_ahk\_degree5\_face\_base\_integrals}
\]
The status remains **OPEN** for the three inequivalent 4D orthant probabilities,
the interval propagation to the 1,001 moments, and the 126-coordinate Riesz
solve. No numerical Riesz coefficients are introduced by this change.


## 8. Face-base integral inventory (reproducible, mixed status)

The 31 nonempty coordinate faces of the five-dimensional positive orthant are now
enumerated explicitly. The full five-face base integral is fixed by the ordered-gap
density normalization. For each proper nonempty face (J), the zero-degree base
integral is
[
M_J(0)=\int_{\mathbb R_{>0}^{J}}
\exp\!\left(-\tfrac12 d_J^T C_Jd_J\right)\,d^{|J|}d
=\frac{(2\pi)^{|J|/2}}{\sqrt{\det C_J}}\,
\Pr(Y_J>0),
\quad Y_J\sim N(0,C_J^{-1}).
]
This reduces each base value to a centered Gaussian orthant probability.

The new script `scripts/q6_ahk_d5_face_base_integrals.py` enumerates all 31 faces
and writes a complete CSV/JSON table. It has closed forms for:
- all five one-dimensional faces, using
  (M_{\{i\}}(0)=\sqrt{\pi/(2C_{ii})});
- all ten two-dimensional faces, using
  (\Pr(Y_1>0,Y_2>0)=1/4+\arcsin(\rho)/(2\pi));
- the full five-dimensional face, using
  (M_{[5]}(0)=\pi^{5/2}/(30\sqrt3)).

The remaining ten three-dimensional and five four-dimensional proper faces are
estimated by independent scrambled-Sobol evaluations of the corresponding
Gaussian orthant probabilities. Their standard errors are empirical scramble
errors, **not rigorous enclosures**. The resulting inventory therefore contains
16 `EXACT_FORMULA` rows (including the full face) and 15 `NUMERIC_QMC` rows.
It does not yet certify all 30 proper-face base integrals, and it does not authorize
a Riesz coefficient vector.

Reproduce and persist the full table from the repository root:
```bash
python scripts/q6_ahk_d5_face_base_integrals.py --m 18 --scrambles 8 \
  --csv data/q6_ahk_d5_face_base_integrals.csv \
  --json data/q6_ahk_d5_face_base_integrals.json
python -m unittest tests.test_q6_ahk_d5_face_base_integrals
```
The CSV and JSON outputs are deterministic for the specified seed and settings,
but the 15 QMC values remain `NUMERIC`. The recurrence in Section 4 has not yet
been propagated to certified degree-ten moments; the Riesz solve remains `OPEN`.


## 9. Corrected face-base inventory (2026-12-10)

The face-base evaluator includes the centered trivariate Gaussian orthant identity
\[\Pr(Y_1,Y_2,Y_3>0)=\frac18+\frac{1}{4\pi}(\arcsin\rho_{12}+\arcsin\rho_{13}+\arcsin\rho_{23}).\]

Accordingly, all five one-dimensional, all ten two-dimensional, and all ten three-dimensional proper-face bases have closed formulas. Together with the normalized full five-dimensional face, the generated 31-row inventory contains **26 EXACT_FORMULA rows and 5 NUMERIC_QMC rows**. The five remaining numerical rows are exactly the five four-dimensional proper faces.

The committed CSV and JSON are regenerated from scripts/q6_ahk_d5_face_base_integrals.py. The regression test checks the 26/5 status split, all 31 faces, and that interval certification and the Riesz coefficient computation remain false. The QMC standard errors for the five four-dimensional rows are empirical scramble errors, not rigorous intervals.

This corrects the earlier inventory paragraph in this document that described the ten three-dimensional faces as QMC-only. No certified 4D orthant probability, degree-ten moment interval, or Riesz coefficient is claimed.



## 10. Plackett one-dimensional reduction for the five 4D face bases

The remaining five 4D face-base integrals have an exact reduction to one-dimensional quadrature. This improves the earlier four-variate orthant representation but does **not** by itself certify a numerical value.

For a 4D centered Gaussian with correlation matrix R, set R(t)=I+t(R-I), 0<=t<=1. Plackett's differentiation identity gives
\[
\frac{d}{dt}\Pr_{R(t)}(X_1,\ldots,X_4>0)
=\sum_{i<j}R_{ij}\,\phi_2(0,0;tR_{ij})\,\Pr(X_k,X_ell>0\mid X_i=X_j=0),
\]
where {k,ell} is the complementary pair, and the conditional law is the centered bivariate Gaussian with covariance equal to the Schur complement of the (i,j) block in R(t). Its orthant probability is elementary:
\[
\Pr(X_k,X_ell>0\mid X_i=X_j=0)=\frac14+\frac{1}{2\pi}\arcsin(\rho_{k\ell\mid ij}(t)),
\]
and
\[
\phi_2(0,0;tR_{ij})=\frac{1}{2\pi\sqrt{1-t^2R_{ij}^2}}.
\]
Since R(0)=I has orthant probability 1/16, integration from 0 to 1 gives an exact one-dimensional integral for the required 4D probability. The interpolation remains positive definite because it is a convex combination of I and R.

The implementation is scripts/q6_ahk_d5_face_base_integrals_plackett.py. It uses scipy.integrate.quad to evaluate the one-dimensional representation, and commits both CSV and JSON outputs in data/q6_ahk_d5_face_base_integrals_plackett.{csv,json}. The five computed face-base values are approximately:
- (1,2,3,4): 0.42661895129813215;
- (1,2,3,5) and (1,3,4,5): 0.642672839715298;
- (1,2,4,5): 0.710525796855168;
- (2,3,4,5): 0.42661895129813265.

The earlier QMC estimates do **not** agree with these values to the displayed precision. In the face order above, the absolute differences from the committed QMC estimates are approximately 1.25e-3, 8.4e-5, 6.6e-4, 1.32e-3, and 8.2e-4. These discrepancies are larger than some of the empirical scramble errors and must be treated as an unresolved numerical cross-check, not hidden as agreement. The deterministic one-dimensional Plackett reduction is a better-controlled numerical route, but the quadrature error estimates reported by SciPy are diagnostic estimates, **not rigorous interval bounds**. All five rows therefore retain status NUMERIC_1D_PLACKETT; interval_certified=false remains explicit. The Riesz solve remains OPEN.

Regression tests in tests/test_q6_ahk_d5_face_base_integrals_plackett.py check the independent case, a block-diagonal case against the product of the two-dimensional arcsine formulae, and positivity of all five face integrals. Run:

```bash
python -m unittest tests.test_q6_ahk_d5_face_base_integrals_plackett
python scripts/q6_ahk_d5_face_base_integrals_plackett.py
```

This reduces the remaining analytic task from five 4D orthant integrations to three symmetry-inequivalent 1D integrals. It does not yet supply interval enclosures for the three integrals, does not propagate certified values through the 1,001-moment recurrence, and does not compute the 126 Riesz coefficients. Those statuses remain OPEN.


## 11. Full 126-coordinate exploratory Riesz vector (not certified)

The face recurrence and the Plackett one-dimensional formula now support a high-precision exploratory solve. The implementation is `scripts/q6_ahk_degree5_riesz_numeric.py`; it evaluates the five dimension-four face bases with `mpmath.quad`, evaluates the other face bases by their closed arcsine formulas, propagates moments using (4.1), assembles all 1,001 degree-ten moments, forms the full 126 by 126 Gram matrix, and solves `G c = t` at 50 decimal working digits.

The complete coefficient vector in the canonical 126-orbit order is committed in:
- `data/q6_ahk_degree5_riesz_numeric.csv` (all 126 coefficients, with exponent and block-composition labels);
- `data/q6_ahk_degree5_riesz_numeric.json` (method, precision, residual, and epistemic status).

The current high-precision run gives a linear-system residual of approximately `8.38e-48`. This checks that the computed vector solves the numerically assembled system; it is **not** an enclosure of the error in the entries of the Gram matrix or in the coefficients. The numerical 2-norm condition estimate from a double-precision diagnostic is approximately `6.13e6`. Coefficients range from approximately `-1.36e16` to `4.29e16`, making it especially important not to confuse working precision or a tiny algebraic residual with a rigorous forward-error bound.

**Status: `NUMERIC_UNCERTIFIED`, not `EXACT_CERTIFICATE`.** The five Plackett integrals are evaluated by high-precision quadrature, not interval arithmetic with directed rounding and a proven remainder. Consequently the 126 coefficients are useful reproducible numerical data, but no certified digits are claimed. The exact Chow vector remains separately recorded as `EXACT_CERTIFICATE`; it is not replaced by this Riesz approximation.

Reproduce the numeric vector with:

```bash
python -m pip install -r requirements.txt
python scripts/q6_ahk_degree5_riesz_numeric.py --dps 50
python -m unittest tests.test_q6_ahk_degree5_riesz_numeric
```

The test checks the 126-element gap basis, the committed vector ordering, the full-face normalization, and the high-precision linear-system residual. CI also recomputes the CSV and JSON outputs as workflow artifacts. A future `EXACT_CERTIFICATE` promotion requires validated interval enclosures for the three symmetry-distinct Plackett integrals, propagation through the moment recurrence, and a verified interval linear solve.


## 12. Preliminary interval range enclosures for the three 4D representatives

The first interval-arithmetic implementation is reproducible in
scripts/q6_ahk_d5_face_base_integrals_interval.py. It starts from the exact
rational entries of each principal matrix \(C_J\), computes \(C_J^{-1}\) and
\(\det C_J\) over \(\mathbb Q\), and only then converts the rational data to
mpmath.iv intervals. For each of 4,096 equal subintervals \(I_k\subset[0,1]\),
the implementation evaluates an interval enclosure of the full Plackett
integrand range and sums
\[
  P_4(R)=\frac1{16}+\sum_k |I_k|\,f_R(I_k).
\]
This is a range enclosure, not a Gaussian-quadrature error estimate or a
scrambled-QMC confidence interval. Decimal serialization expands the displayed
endpoints outwards.

At 35 decimal interval digits and 4,096 subdivisions, the resulting enclosures
(rounding the displayed endpoints outwards to 12 decimal places) are:

| Face | \(P_4\) enclosure | \(M_J(0)\) enclosure |
|---|---:|---:|
| 1234 | [0.006234828189, 0.006243309666] | [0.426328979259, 0.426908930988] |
| 1235 | [0.009395859366, 0.009401618348] | [0.642475945034, 0.642869736240] |
| 1245 | [0.010387207881, 0.010394894401] | [0.710262993486, 0.710788587110] |
| 1345 | same as 1235 | same as 1235 |
| 2345 | same as 1234 | same as 1234 |

Reflection \(i\mapsto6-i\) is used only to reuse the corresponding interval
objects for the two reflected faces. The test
tests/test_q6_ahk_d5_face_base_integrals_interval.py checks containment of
independently computed high-precision reference values and the exact reflection
reuse. Reproduce with:

~~~bash
python scripts/q6_ahk_d5_face_base_integrals_interval.py
python -m unittest tests.test_q6_ahk_d5_face_base_integrals_interval
~~~

These are **preliminary interval range enclosures for the three 4D base
representatives**, not yet a full certified Riesz result. The current test
checks representative containment at a coarser subdivision count; CI also
runs the default 4,096-subdivision generator. The interval propagation through the 1,001 degree-ten moments and assembly of
the 126x126 interval Gram matrix are now implemented in Section 13, but have
not yet been CI-verified. The validated interval solve \(Gc=t\) remains
**OPEN**; no Riesz coefficient is promoted to a certified value.


## 13. Interval propagation through the moment recurrence and Gram assembly

The next stage is implemented in
scripts/q6_ahk_degree5_moments_interval.py. It imports the interval
Plackett enclosures for the three inequivalent 4D faces, evaluates the
1D/2D/3D face bases from their arcsine formulae with interval arithmetic, and
uses the normalized full-face integral in dimension five. Every principal
matrix C_J and inverse is formed over Q before conversion to intervals.

The script evaluates the exact integration-by-parts recurrence (4.1) with
memoization. It enumerates the 1,001 distinct degree-ten exponent vectors
arising as sums of pairs of the 126 degree-five gap monomials, and then emits
all 15,876 entries of the interval Gram matrix. Outputs are:
- data/q6_ahk_degree5_moments_interval.csv and .json;
- data/q6_ahk_degree5_gram_interval.csv.

A regression test checks the 1,001/126x126 dimensions and that the emitted
objects remain explicitly marked as not yet solved/certified. The workflow
runs both the 4D interval base evaluator and the moment/Gram propagation.

**Important status distinction:** the recurrence and interval assembly are
now implemented, but this step has not yet been executed successfully in
GitHub Actions or independently run in this environment. Therefore no
numerical widths for the propagated moments or Gram entries are reported
here. The validated interval nonsingularity test and interval solution of
Gc=t are still **OPEN**. The 126 coefficients remain
NUMERIC_UNCERTIFIED.


## 14. Validated contraction test for the Riesz system

A final-stage validation attempt is implemented in
scripts/q6_ahk_degree5_riesz_interval_solve.py. It reads the outward-decimal
interval Gram matrix and exact integer Chow target, chooses a fixed decimal
midpoint inverse B as preconditioner, and evaluates with interval arithmetic
both q = ||I-BG||_infinity and the preconditioned residual
r = B(t-G x_0). If q<1, the contraction map x -> x+B(t-Gx) gives a uniform
box of radius ||r||_infinity/(1-q) containing the unique solution for every
Gram matrix represented by the interval input. The test does not assume that
the approximate preconditioner is an exact inverse: q<1 itself implies BG,
B, and G are nonsingular.

If q>=1, the program records OPEN_CONTRACTION_NOT_ESTABLISHED and emits no
coefficient enclosure. If q<1, it records a VALIDATED_UNIFORM_CONTRACTION_ENCLOSURE
and all 126 outward coefficient intervals. CI runs this test after moment and
Gram assembly and stores its JSON output.

At the time of this documentation update, the workflow has been queued but
has not completed. Thus neither branch of the contraction test has yet been
observed, and no coefficient enclosure is claimed. The status of the Riesz
vector remains NUMERIC_UNCERTIFIED until a successful validated result is
actually produced.
