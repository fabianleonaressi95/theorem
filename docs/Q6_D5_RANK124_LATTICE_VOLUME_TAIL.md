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
