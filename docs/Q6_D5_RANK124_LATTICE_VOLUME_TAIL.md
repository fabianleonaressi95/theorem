# Q6-D5: rank-124 lattice-volume tail majorant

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
