# Q6 singular FEEC: exact commuting prolongation

## Scope

This increment extends the cubical-grid refinement of the **2-skeleton** of the six-cube. It does not replace the 2-complex by a smooth six-manifold and does not claim a continuum limit. The coarse complex is the original 64-vertex, 192-edge, 240-square Q6 complex; the fine complex subdivides each original square into an n-by-n grid, identifying shared cells globally.

## Interpolation maps

For each refinement factor n, construct the lowest-order tensor-product cubical FEEC prolongations:

- degree 0: bilinear Q1 interpolation on every original square;
- degree 1: integrated lowest-order tensor-product Nedelec interpolation on every fine edge;
- degree 2: constant 2-form flux, split equally over the n² fine squares of its parent face.

The implementation stores the integer matrices P_k = n² I_k, where I_k are the actual prolongations. This common scaling permits exact integer checks without floating-point tolerances.

The commuting identities are

    d0_fine P0 = P1 d0_coarse,
    d1_fine P1 = P2 d1_coarse.

They are tested as exact sparse integer matrix equalities for n=2,3,4. The first identity says the interpolation preserves exact/gauge cochains; the second says it preserves curvature/plaquette flux. In particular, if A -> A + d0 lambda, the refined field changes by the refined gauge transform and its refined curvature is unchanged.

## What this establishes

- A concrete commuting interpolation from the coarse Q6 2-skeleton to its standard square-grid refinements.
- Exact preservation of the de Rham sequence at degrees 0, 1, 2 under these maps.
- Compatibility of gauge transformations and curvature with this specific refinement.

## What it does not establish

- No metric-dependent FEEC mass matrices or geometric Hodge stars are introduced here.
- No uniform boundedness of the prolongations in L² or graph norms is proved.
- No reconstruction into a common Hilbert space, discrete compactness, liminf inequality, recovery sequence, Mosco convergence, norm-resolvent convergence, or spectral convergence is proved.
- The underlying Q6 2-skeleton is singular/non-manifold (each original edge belongs to five square faces); standard smooth-manifold FEEC theorems do not apply without a stratified-domain and transmission analysis.
- The finite Q6 Maxwell spectrum 4,6,8,10,12 and the quotient factor 12 are not asserted to persist under refinement.

## Reproduction

Run: python scripts/audit_q6_feec_commuting_prolongation.py

Run: python -m pytest -q tests/test_q6_feec_commuting_prolongation.py

**Epistemic status:** exact finite-dimensional commuting identities (pending CI); continuum Maxwell limit OPEN.

## Intrinsic mass matrices and a finite-level isometry test

A follow-up audit assembles metric-dependent local Gram matrices on each square stratum with mesh size h=1/n:

- Q1 vertex mass: h²/36 times the standard bilinear-square matrix;
- lowest-order tensor-product Nedelec edge mass: the two 2×2 directional blocks with diagonal 1/3 and off-diagonal 1/6;
- constant face-flux mass: 1/h² per fine face cochain.

The local matrices are assembled globally using shared vertex and edge trace DOFs. For the actual prolongations I_k=P_k/n², the audit checks

    I_k.T @ M_k(fine) @ I_k = M_k(coarse),  k=0,1,2.

This is the FEEC-subspace norm-preservation identity expected when a coarse lowest-order field is represented on its subdivision. The implementation evaluates the sparse matrix defect in floating point with a 1e-10 tolerance; it is therefore a numerical mass-assembly check, not an exact-rational proof. It establishes isometry of the coarse image for the specified intrinsic square-stratum metric. It does not bound arbitrary fine-scale modes, prove uniform discrete compactness, or imply spectral/Mosco convergence.

Reproduce with: python -m pytest -q tests/test_q6_feec_mass_isometry.py and python scripts/audit_q6_feec_mass_isometry.py.
