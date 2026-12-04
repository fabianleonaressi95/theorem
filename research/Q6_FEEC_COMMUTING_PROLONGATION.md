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

## Low-lying generalized Hodge spectrum (numerical diagnostic)

The follow-up spectral audit forms the symmetric stiffness

    A1 = M1 d0 M0^{-1} d0.T M1 + d1.T M2 d1

and solves A1 x = lambda M1 x. This is the degree-1 Hodge Laplacian for the assembled intrinsic masses. The six lowest generalized eigenvalues are:

| refinement n | first six eigenvalues |
|---:|---|
| 1 | 1.7142857143 (×3), 1.8461538462 (×3) |
| 2 | 1.6415192067 (×2), 1.6613340158 (×2), 2.7648076535 (×2) |
| 3 | 1.6247807524 (×2), 1.6322956702 (×2), 2.6849412862 (×2) |

The maximum relative generalized eigen-residuals reported by CI are approximately 1.13e-15, 1.10e-11, and 6.19e-11 for n=1,2,3 respectively. The lowest eigenvalues move downward as the mesh is refined and the multiplicity pattern changes. This is evidence that the weighted spectrum is not simply the unweighted integer spectrum of the coarse combinatorial kernel. Three levels do not establish convergence or identify a limiting constant; the multiplicity changes also require eigenspace tracking rather than scalar eigenvalue matching.

The spectral audit is explicitly diagnostic. It does not identify these eigenmodes as photons, does not imply a Lorentzian/4D limit, and does not establish Mosco, norm-resolvent, or spectral convergence.


## Low-eigenspace transport by principal angles

A further audit transports the six-dimensional coarse low eigenspace (the six lowest generalized eigenvectors at n=1) to each refined complex with the integrated lowest-order Nedelec map. It then compares this transported subspace with the six lowest fine generalized eigenvectors using the fine assembled M1 inner product.

For M1-orthonormal bases U_coarse->fine and U_fine, the singular values of

    U_fine.T @ M1_fine @ U_coarse->fine

are the cosines of the six M1-principal angles. The audit records all angles, the transported rank, and generalized-eigenproblem residuals. This avoids treating individual eigenvectors as identifiable when eigenvalues are repeated: the object compared is the whole six-dimensional subspace.

Reproduce with:

    python -m pytest -q tests/test_q6_feec_eigenspace_transport.py
    python scripts/audit_q6_feec_eigenspace_transport.py

Interpretation is deliberately limited. A small principal angle would indicate that a coarse low mode is well captured by the fine low spectral subspace; a large angle would indicate mixing with higher fine modes or a change of the low subspace. Neither outcome alone proves convergence. The comparison uses one fixed coarse reference level, a fixed six-mode cutoff, and the specified stratified square-stratum metric. A convergence result still requires uniform stability/control of fine-scale complements, a consistent Hilbert-space identification, and refinement-independent spectral cluster separation. No photon, continuum, Lorentzian, or 4D interpretation is inferred.


## Spectral-window capture and Rayleigh-Ritz audit

The fixed six-dimensional coarse eigenspace can appear poorly aligned with the first six fine eigenvectors for two distinct reasons: a genuine change in the low spectral subspace, or simply a too-small fine spectral cutoff. The follow-up audit separates these cases by comparing the transported coarse space with nested fine windows of dimensions 6, 12, and 24.

For each window it reports the six principal angles and the captured squared-norm fraction

    (1/6) * || U_fine(k).T M1_fine U_coarse->fine ||_F^2.

Because the fine windows are nested, the maximum principal angle should be non-increasing as k grows (up to numerical tolerance). The audit also forms the fine Rayleigh-Ritz matrix on the transported space,

    H_RR = U_coarse->fine.T A1_fine U_coarse->fine,

and reports its six Ritz values and the normalized invariance residual

    || A1_fine U - M1_fine U H_RR ||_F
    ------------------------------------------------.
    || A1_fine U ||_F + || M1_fine U H_RR ||_F

This provides a direct diagnostic of whether the transported coarse space is approximately invariant under the fine operator, independently of how the fine eigenvalue cutoff is chosen.

Reproduce with:

    python -m pytest -q tests/test_q6_feec_spectral_window_capture.py
    python scripts/audit_q6_feec_spectral_window_capture.py

This remains a finite-level numerical diagnostic. Increasing the spectral window can reveal where the transported coarse modes sit in the fine spectrum, but does not prove spectral convergence, compactness, or a continuum limit.
