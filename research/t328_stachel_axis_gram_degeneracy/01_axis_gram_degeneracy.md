# T328 — Stachel axis Gram degeneracy: same spectrum, different hinge pairing

**Status:** EXACT_COMBINATORIAL_CERTIFICATE; GLOBAL_KINEMATIC_RECONNECTION_OPEN.

## Question

Can the unlabelled Gram matrix of the 24 revolute-axis directions distinguish the octahedral branch M_O from the tetrahedral branch M_T?

No. The two branches have exactly the same unlabelled signed-axis direction multiset and therefore exactly the same 24 by 24 Gram matrix.

This is a useful negative result: the Gram spectrum alone is too coarse to decide whether the two full linkages are the same assembly or lie in the same connected component.

## The common direction multiset

Write S = { (s1,s2,s3)/sqrt(3) : si in {-1,+1} }. There are eight signed directions.

- In M_O, these are the eight outward normals of the eight octahedral face planes.
- In M_T at its octahedral endpoint, four tetrahedral face planes occur with two coincident panels of opposite orientation. Their four oriented normals and their four opposites again give all eight elements of S.

Each triangular panel carries three parallel revolute-axis incidences. Thus in either branch the 24-entry axis list consists of three copies of each element of S.

The ordering of the 24 entries is immaterial for the spectrum; after a suitable permutation the two Gram matrices are identical.

## Exact Gram calculation

Let X in Z^(24x3) contain the eight sign triples, each repeated three times. The signed-axis Gram matrix is G = XX^T/3.

For the eight sign triples, sum_s ss^T = 8 I_3. Repeating each triple three times gives X^T X = 24 I_3.

The nonzero eigenvalues of XX^T/3 equal those of X^T X/3. Therefore

**rank(G) = 3, and Spec(G) = {8,8,8,0,...,0} with 21 zeros.**

This is exact, not a floating-point rank estimate.

For each fixed row, the signed dot products with the 24 entries occur with multiplicities:
- 1: 3
- -1: 3
- 1/3: 9
- -1/3: 9

The projective (absolute-dot-product) distribution is 1:6 and 1/3:18.

## What the Gram matrix forgets

The equality is only for the unlabelled list of axis directions. A Gram matrix of directions does not encode:

1. which two axes intersect at each of the 12 DAP centres;
2. which three hinge axes are attached to a given rigid triangular panel;
3. the incidence labels and body-local hinge points;
4. the way the DAP centres are attached to the 20-body assembly.

Those labels are exactly where the endpoint obstruction already found in T315 lives: M_O has eight distinct panel support planes and distinct local DAP pairings, whereas M_T doubles four support planes and repeats a DAP axis pair at the corresponding vertices.

So the equality of global Gram matrices does not contradict the exact incidence/multiplicity obstruction. It explains why a spectral calculation on the unlabelled 24 directions cannot settle the reconnection problem.

## Next mathematically meaningful object

The next refinement is a labelled incidence Gram package: retain the 24 direction vectors together with (i) the involution pairing the two axes in each DAP, (ii) the partition into eight triples belonging to panels, and (iii) the 24 hinge-point coordinates in body-local frames. The stabilizer of this enriched object, not the spectrum of G alone, is the candidate invariant for comparing the two assemblies.

A global M_O-to-M_T finite path still requires solving the full frozen nonlinear constraints and crossing any singular stratum. T328 does not claim that path.

## Reproducible exact audit

scripts/audits/t328_stachel_axis_gram_audit.py constructs the rational 24 by 24 Gram matrix, checks equality of the two unlabelled matrices, verifies X^T X = 24 I_3, and checks the exact dot-product multiplicities using only the Python standard library.
