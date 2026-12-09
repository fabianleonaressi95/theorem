# Q6-D5: rank-124 lattice-volume tail majorant

**Status:** exact rank-124 lattice reduction passes in CI. The first volume estimate was too weak to improve the ambient bound; the implementation now also uses an exact Gram-matrix spectral/Gershgorin radius bound. The new CI report must be inspected before deciding whether this improves the numerical tail. This still does not evaluate the complete fibre sum.

## Exact lattice

The edge-flux lattice is L = K_Z C, a rank-124 sublattice of Z^192. An exact LLL row reduction gives B_red = U B with U in GL(124,Z). The workflow verifies det(U)=+/-1, the transformation identity, rank 124, and the exact Gram determinant G = B_red B_red^T.

The covolume is sqrt(det G), and the code uses D=floor(sqrt(det G)) as a positive integer lower bound.

## Fundamental-cell radius: two bounds

For the centred fundamental parallelotope P = {B_red^T t : |t_i|<=1/2}, the triangle inequality gives 2R <= sum_i ceil(||b_i||_2).

A second bound uses the Gram matrix. Since ||B_red^T t||_2^2 = t^T G t <= ||G||_infinity ||t||_2^2 and ||t||_2^2 <= 124/4, the Gershgorin bound gives
2R <= ceil(sqrt(124 max_i sum_j |G_ij|)).
Both bounds are integer-certified; the implementation uses their minimum. This is a valid spectral-norm upper bound because G is symmetric positive semidefinite.

## Shell count and Bessel tail

If ||n||_1=s, then ||n||_2<=s. The translated parallelotope n+P lies in the 124-ball of radius s+R. Disjoint translates therefore imply
N_s <= V_124 (s+R)^124 / covol(L) <= ((22/7)^62/(62! D)) (s+R)^124.

Combining this with the existing normalized Bessel majorant w_beta(n) <= (96 beta)^s/s! gives the analytic remainder
sum_{||n||_1>=S} w_beta(n) <= ((22/7)^62/(62!D)) sum_{s>=S}(s+R)^124 (96 beta)^s/s!.

The shell ratio is r_s = (96 beta/(s+1)) ((s+1+R)/(s+R))^124, which tends to zero; after r_s<1, the remaining series is geometrically bounded.

## Reproducibility and interpretation

Run: python scripts/run_q6_d5_rank124_lattice_tail.py --beta-time 2 --edge-l1-cutoff 500

The workflow reports both the actual rank-124 bound and the old ambient-Z^192 bound, as well as cutoffs 0,1,2,10,100,500. The first report (before the spectral radius improvement) was worse than the ambient bound: log upper bounds 647.69 versus 555.24 at beta=2, cutoff=500. The updated report is the decision point.

The log arithmetic is float64, not directed-rounding interval arithmetic. The bound controls omitted mass only. A complete fibre certificate still requires an explicitly enumerated finite partial sum and a two-sided enclosure. No complete fibre-sum claim is made.
**Status:** exact lattice reduction and a rigorous analytic counting formula implemented; actual report/CI runtime and numerical usefulness must be checked before promotion. This does not yet evaluate the complete fibre sum.

## 1. Why the ambient bound is wasteful

The existing tail bound counts every vector in Z^192, although the fibre edge-fluxes lie in one fixed rank-124 sublattice L = K_Z C contained in Z^192. The saturated kernel basis has 124 rows and the integer cycle map is injective on Z^129, so L has rank 124.

## 2. Exact LLL basis and covolume

Let B be an integer row basis of L. Apply exact row LLL:
B_red = U B, where U belongs to GL(124,Z).
The implementation verifies det(U)=+/-1, the exact transformation identity, and rank 124. Put G=B_red B_red^T and covol(L)=sqrt(det G). The report uses the exact integer det(G) and the safe lower bound D=floor(sqrt(det G)) <= covol(L).

## 3. Count lattice points in an edge-flux shell

The centred fundamental parallelotope
P = { sum_i t_i b_i : -1/2 <= t_i < 1/2 }
tiles the 124-dimensional span of L, has volume covol(L), and is contained in the Euclidean ball of radius R <= (1/2) sum_i ||b_i||_2. The code uses the exact rational upper bound obtained by replacing each ||b_i||_2 by its integer ceiling.

If ||n||_1=s, then ||n||_2<=s. The parallelotope centred at n is therefore contained in the 124-ball of radius s+R. Since these cells have disjoint interiors,
N_s := #{n in L: ||n||_1=s} <= V_124 (s+R)^124 / covol(L)
<= ((22/7)^62/(62! D)) (s+R)^124,
using pi < 22/7.

For the normalized Bessel Wilson weight, the existing termwise bound gives
w_beta(n) <= (96 beta)^s/s!.
Consequently the omitted fibre mass satisfies the rigorous analytic inequality
sum_{n in L, ||n||_1 >= S} w_beta(n)
<= ((22/7)^62/(62! D)) sum_{s=S}^infinity (s+R)^124 (96 beta)^s/s!.

The shell ratio is
r_s = (96 beta/(s+1)) ((s+1+R)/(s+R))^124,
which tends to zero. Once r_s<1, the remaining series is bounded geometrically.

## 4. What is new and what remains

- New: the count uses the actual rank-124 edge-flux lattice rather than all of Z^192.
- New: LLL makes the fundamental-parallelotope radius smaller without changing the lattice.
- Exact checks: integer cycle-map injectivity, rank 124, unimodular LLL transform, Gram determinant.
- Analytic: the volume/factorial tail inequality above.
- Numerical caveat: the logarithm is currently evaluated in float64, not directed-rounding interval arithmetic.
- Still open: the useful finite partial sum over all lattice points below the cutoff; a two-sided enclosure of the full fibre weight; finite-beta uniform Bessel/Gaussian comparison.

## 5. Reproduction

Run: python scripts/run_q6_d5_rank124_lattice_tail.py --beta-time 2 --edge-l1-cutoff 500
Test: pytest -q tests/test_rgs_q6_d5_rank124_lattice_tail.py

The workflow stores the resulting report as an Actions artifact. Do not call this a complete rank-124 fibre certificate unless the finite partial sum and directed-rounding enclosure are also supplied.


The follow-up PR adds the exact Gram-row-sum radius estimate and must pass the same CI job. The previous report's numeric comparison is retained here deliberately so a weaker bound cannot be mistaken for progress.


## Stronger rank-124 count by a unimodular coordinate projection

The report now selects 124 independent edge coordinates J from the exact LLL-reduced basis B. The corresponding square minor B_J has exact determinant -1 in the current Q6-D5 data. Thus
\[
\pi_J:L\longrightarrow\mathbb Z^{124},\qquad n\mapsto n_J
\]
is a lattice isomorphism, not merely an injection. For every edge-flux vector n,
\[
\|n_J\|_1\leq\|n\|_1.
\]
Therefore the number N_s of fibre vectors with full edge-l1 norm exactly s is bounded by the number of integer vectors in the 124-dimensional l1 ball of radius s:
\[
N_s\leq \#\{y\in\mathbb Z^{124}:\|y\|_1\leq s\}
\leq 2^{124}\binom{s+124}{124}.
\]
Combining this with the existing per-vector Wilson/Bessel bound
\[
w_\beta(n)\leq\frac{(96\beta)^s}{s!}
\]
gives the shell majorant
\[
b_s=2^{124}\binom{s+124}{124}\frac{(96\beta)^s}{s!},
\]
with ratio
\[
\frac{b_{s+1}}{b_s}=\frac{96\beta(s+125)}{(s+1)^2}.
\]
After this ratio falls below one, the omitted tail is bounded by a geometric series.

This coordinate-projection count is the current best bound. At beta=2 and cutoff 500 its log upper bound is 411.938, compared with 555.238 for the ambient-Z^192 count. The first and second volume-packing bounds are weaker (647.688 and 624.738 respectively) and remain in the report only as negative controls.

The report now evaluates cutoffs 0,1,2,10,100,500,1000,2000,5000. Even a small tail at a large cutoff is not a full certificate unless the finite contribution below that cutoff is also enclosed. Log arithmetic remains float64, not directed rounding.


## Closed-form upper bound for the complete fibre sum

The unimodular pivot projection gives a second bound that applies to the **entire** positive fibre sum, not only to a tail. Write the 124 pivot edge fluxes as y in Z^124. The remaining 68 edge Bessel ratios satisfy 0 < I_|m|(beta)/I_0(beta) <= 1, so dropping them gives
\[
Z_{\rm fibre}(\beta)
=\sum_{n\in L}\prod_{e=1}^{192}\frac{I_{|n_e|}(\beta)}{I_0(\beta)}
\leq
\sum_{y\in\mathbb Z^{124}}\prod_{j=1}^{124}\frac{I_{|y_j|}(\beta)}{I_0(\beta)}.
\]
The generating-function identity \(\sum_{k\in\mathbb Z} I_{|k|}(\beta)=e^\beta\) factorizes the right side:
\[
\boxed{1\leq Z_{\rm fibre}(\beta)\leq
\left(\frac{e^\beta}{I_0(\beta)}\right)^{124}
=\operatorname{ive}(0,\beta)^{-124}.}
\]
The lower bound is the vacuum term. The inequality \(I_m(\beta)\leq I_0(\beta)\) follows from the integer-order integral representation and \(|\cos(m\theta)|\leq1\). This is a genuine two-sided enclosure of the full positive sum, but it is intentionally conservative because it discards all 68 non-pivot factors. The report evaluates it alongside the tail bounds. No claim of a narrow numerical certificate is made.
