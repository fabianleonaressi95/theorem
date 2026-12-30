# Q6 A/B endpoint inertia: literature-based replacement strategy

Date: 2026-12-30

## Current failure diagnosis

The endpoint matrices are exact rational symmetric matrices M(epsilon,mu)=K1(epsilon)-mu G1(epsilon) in QQ^(1720x1720). The attempted fraction-free implementation failed at its Bareiss exact-division assertion on the first A endpoint. Therefore it produced no inertia certificate. The assertion is not evidence that the matrix is singular or that the crossing claim is false; it shows that this implementation's pivot/update invariant is not valid for the chosen dynamic sparse pivot sequence. Do not weaken or remove the assertion.

## Literature-supported method

Use a sparse symmetric-indefinite block LDL^T factorization P M P^T = L D L^T, where D has 1-by-1 and 2-by-2 diagonal blocks. By Sylvester's law of inertia, inertia(M)=inertia(D). This is the standard remedy for symmetric indefinite matrices: 1-by-1-only pivots are not generally sufficient; 2-by-2 pivots are required.

References:
1. J. R. Bunch and L. Kaufman, “Some Stable Methods for Calculating Inertia and Solving Symmetric Linear Systems,” Mathematics of Computation 31 (1977), 163–179, DOI: 10.1090/S0025-5718-1977-0428694-0.
2. N. J. Higham, Accuracy and Stability of Numerical Algorithms, Chapter 11, “Symmetric Indefinite and Skew-Symmetric Systems”: block LDL^T with 1-by-1 and 2-by-2 pivots; inertia read from D.
3. J. Scott and M. Tůma, Algorithms for Sparse Linear Systems, Chapter 7: sparse symmetric-indefinite factorization, fill-reducing orderings and threshold 1-by-1/2-by-2 pivoting.

## Exact rational implementation requirements

1. Preserve the matrix as exact QQ; never infer signs from floating-point pivots.
2. Apply a symmetric fill-reducing ordering to the sparsity graph before numeric elimination (AMD if available; otherwise a documented minimum-degree ordering).
3. Use sparse symmetric pivoted block LDL^T: 1-by-1 pivot when a nonzero diagonal pivot is selected; 2-by-2 pivot when required (at minimum, if the active diagonal is zero but an off-diagonal entry is nonzero; preferably use a Bunch–Kaufman-style threshold rule to avoid poor pivots); update the trailing Schur complement by exact rational arithmetic; record the permutation, pivot blocks, and exact block entries.
4. Count inertia blockwise. For a 1-by-1 block [d], use sign(d). For a symmetric 2-by-2 block [[a,b],[b,c]], use exact determinant and trace/sign tests: det<0 contributes one positive and one negative; det>0 gives both signs equal to sign(trace); det=0 requires exact rank-one/zero handling.
5. Independently verify the returned factorization identity exactly (or verify every elimination congruence step and retain a reproducible transcript). A final PASS requires both exact factorization verification and expected inertia counts.
6. Apply a timeout and log active dimension, nonzeros, rational numerator/denominator bit lengths, and pivot type every fixed number of pivots. A timeout is a resource failure, never a mathematical result.

## Expected endpoint signs to test

The numerical endpoint ordering previously observed suggests the following exact counts, assuming the six-dimensional harmonic nullspace is handled as expected and the shift is not an eigenvalue. These are targets, not certified results.

| Case | Expected negative count of M=K-mu G |
|---|---:|
| A, epsilon=27579/40000, mu=7047/100000 | 7 |
| B, epsilon=27579/40000, mu=7047/100000 | 6 |
| A, epsilon=13791/20000, mu=704601/10000000 | 6 |
| B, epsilon=13791/20000, mu=704601/10000000 | 7 |

The exact run must also report the zero count; it must be zero for each shifted pencil if the selected rational shift is not an eigenvalue.

## Proof scope

Exact endpoint inertia with the expected sign pattern, together with continuity of the symmetric pencil and positive-definiteness of the metric, certifies at least one crossing between the endpoints. It does not certify uniqueness. Uniqueness needs a separate interval bound on the derivative/gap or a certified eigenvalue-count argument over the whole interval.

## Stop conditions

- Never label the current Bareiss attempt as a certificate.
- Never suppress failed exact divisions or fall back silently to floating point.
- Never claim uniqueness from endpoint signs.
- Keep PR #2001 open and unmerged pending a reproducible exact certificate.
