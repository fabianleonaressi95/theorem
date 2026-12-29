# Q6 A/B — controlled ambient-metric perturbation experiment

**Status: NUMERIC.** This is a finite reproducible stress test, not a proof of a uniform stability radius.

## Setup

Use the Freudenthal-triangulated Q6 3-skeleton, the rational subspace stalks and inclusion maps of dossier 32, and the induced-metric Hodge Laplacians of dossier 33.

Perturb the common ambient metric by
\[
H(\varepsilon)=I+\varepsilon S,
\]
where S is symmetric with operator norm one. The same H is applied to A and B. Each stalk Gram matrix is rebuilt as
\[
G_\sigma(\varepsilon)=B_\sigma^T H(\varepsilon)B_\sigma.
\]
The script checks positive definiteness of H and each stalk Gram block, then recomputes the first positive eigenvalues of Delta_1 and Delta_2. Near-zero multiplicities are checked against the independently certified Betti numbers.

## Directions and grid

Three explicit symmetric directions of operator norm one are tested:
1. diagonal anisotropy diag(1,-1,0,0);
2. off-diagonal coupling between ambient coordinates 0 and 1;
3. off-diagonal coupling between ambient coordinates 0 and 3.

For each direction, both signs are tested at |epsilon| in {0.10, 0.25, 0.50, 0.75}. All tested ambient metrics are positive definite.

## Output and interpretation

The complete baseline and perturbed spectra, signed gaps g_k(epsilon)=lambda_1,k(B,epsilon)-lambda_1,k(A,epsilon), harmonic residuals, and any sampled sign-change brackets are stored in audits/Q6_FREUDENTHAL_AB_METRIC_PERTURBATIONS.json.

A detected sign change is a numerical bracket requiring refinement by bisection. If none is detected, the only justified conclusion is persistence on this finite grid and in these three directions. It is not a direction-uniform radius.

- **EXACT_CERTIFICATE:** Betti numbers A=(1,6,3,214), B=(1,6,4,207), independent of metric.
- **NUMERIC:** finite perturbation results for the specified directions and grid.
- **OPEN:** a certified quantitative radius for every symmetric perturbation direction; independently perturbed stalk metrics; canonical BBGN/Fano interpretation; any neural-network advantage.

Reproduction is automated by .github/workflows/q6-freudenthal-ab-metric-perturbations.yml.
