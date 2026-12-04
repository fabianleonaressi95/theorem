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


### Results of the spectral-window audit (CI run 47365576423)

The audit passed for n=2,3,4. The maximum principal angle and captured squared-norm fraction were:

| n | max angle, k=6 | max angle, k=12 | max angle, k=24 | captured fraction, k=24 | relative invariance residual |
|---:|---:|---:|---:|---:|---:|
| 2 | 90.00° | 70.16° | 70.07° | 0.7484 | 0.6137 |
| 3 | 90.00° | 73.73° | 64.46° | 0.7127 | 0.6874 |
| 4 | 90.00° | 70.29° | 68.45° | 0.6788 | 0.7512 |

For all three refinements, three principal angles remain small (about 12.1°, 13.4°, and 13.9° respectively), while the other three remain large even in the 24-dimensional fine window. The maximum angle decreases monotonically under the nested windows, as required, but the transported six-space is not close to invariant: the normalized residual rises from 0.614 to 0.751. The fine Rayleigh-Ritz spectra on the transported space also contain a higher triplet (approximately 3.45, 4.62, and 6.10 for n=2,3,4).

**Conclusion:** the 90° angles were partly a cutoff effect, but the full six-dimensional coarse low space is not captured by the first 24 fine modes and is not approximately invariant under the fine operator at these levels. This is evidence against the naive claim that the entire coarse six-space is a stable low-energy cluster. It does not rule out a stable three-dimensional subcluster, nor prove non-convergence of a suitably reformulated operator.

## Hodge-energy pullback consistency audit

The large Rayleigh-Ritz residual motivates splitting the stiffness pullback into its exact and coexact parts. The new audit compares

    I1.T A1_fine I1  with  A1_coarse

and separately reports the relative Frobenius defects for the exact-energy term, the coexact-energy term, and the full Hodge-1 stiffness. It also measures whether the discrete codifferential intertwines with the degree-0 and degree-1 inclusions:

    delta_fine I1  versus  I0 delta_coarse.

The coexact pullback is expected to follow from the commuting identity d1_fine I1 = I2 d1_coarse and the degree-2 mass isometry. The codifferential intertwining is a separate property and is not assumed. Reproduce with:

    python -m pytest -q tests/test_q6_feec_pullback_hodge_energy.py
    python scripts/audit_q6_feec_pullback_hodge_energy.py

This is a finite-level variational-consistency diagnostic. Its purpose is to locate the source of the spectral mismatch before making any continuum-convergence claim.


### Numerical results: Hodge-energy pullback (CI, HEAD 1e80e60)

The audit was run at n=2,3,4. The relative Frobenius defects are:

| n | coexact energy | exact energy | full Hodge-1 energy | codifferential intertwining |
|---:|---:|---:|---:|---:|
| 2 | 0.0000 | 0.371592 | 0.286715 | 1.105378 |
| 3 | 0.0000 | 0.919834 | 0.709731 | 1.703685 |
| 4 | 0.0000 | 1.395214 | 1.076527 | 1.890604 |

The coexact identity is satisfied to the reported floating-point precision at all three levels. This is the expected consequence of
`d1_f I1 = I2 d1_c` and `I2.T M2_f I2 = M2_c`.

The exact term is not pullback-consistent for the present inclusion. With
`delta = M0^{-1} d0.T M1` and
`A1_exact = M1 d0 delta`, exact-energy pullback would follow from the
degree-0/1 commuting identity, the degree-1 mass isometry, and the additional
codifferential intertwining identity
`delta_f I1 = I0 delta_c`. The latter is not satisfied: its relative defect
is greater than one at all three tested refinements and increases over
n=2,3,4. Consequently the full Hodge-1 energy pullback also fails and its
relative defect increases over these levels.

**Interpretation:** this is a concrete obstruction for the current
prolongation-plus-mass choice, not evidence that every possible FEEC
identification fails. Do not repair it by changing a mass matrix solely to
force the defect to zero. The next mathematical task is to determine whether
the codifferential defect comes from (i) the chosen degree-0/1 Hilbert
identification, (ii) the induced adjoint of the prolongation, or (iii) the
stratified square-stratum mass assembly. A candidate alternative must be
derived variationally and then tested against all three commuting identities
and all mass pullbacks. No Mosco, norm-resolvent, spectral, or continuum
convergence is claimed.


### Refinement of the exact-energy interpretation: projected codifferential

The strong comparison `delta_f I1 = I0 delta_c` is stronger than the variational identity required by the nested FEEC spaces. Define the mass adjoint (orthogonal projection) of the 0-form inclusion by

    I0* = M0_c^{-1} I0.T M0_f.

Using `d0_f I0 = I1 d0_c` and `I1.T M1_f I1 = M1_c`, the correct projected identity is

    I0* delta_f I1 = delta_c.

The fine codifferential can also contain a component orthogonal to the coarse 0-form image:

    R = delta_f I1 - I0 delta_c,     I0.T M0_f R = 0.

The exact-energy pullback therefore has the orthogonal decomposition

    I1.T A1_exact,f I1
      = delta_c.T M0_c delta_c + R.T M0_f R
      = A1_exact,c + R.T M0_f R.

Thus the observed exact-energy defect is not a failure of the projected adjoint identity. It is the positive-semidefinite fine-scale excess `R.T M0_f R` carried by the fine 0-form complement. The revised audit tests both the projected identity and this factorization directly; it retains the strong-defect diagnostic but no longer treats strong intertwining as the acceptance condition.

**Updated acceptance:** coexact pullback defect < 1e-9; projected codifferential defect < 1e-8; exact-energy excess factorization defect < 1e-8. A nonzero fine-scale excess is expected and is not forced to vanish. These identities establish a finite-level variational decomposition only; they do not prove convergence as n tends to infinity.


## Correction: the compressed commutant is not a representation certificate

The follow-up excess-symmetry script initially described a two-dimensional
commutant as certifying two inequivalent irreducible triplets. That inference
is not justified by the computed data. For the 11 signed coordinate generators,
the six-dimensional low spectral space has large leakage (approximately
0.60–0.78 in the reported relative metric), and the compressed matrices are
not an orthogonal representation on that space. The reported commutant
dimension 2 is therefore only an algebraic property of a set of compressed
matrices. It does not establish irreducibility, inequivalence, Schur-lemma
scalarity, or symmetry-forced degeneracy.

The new full-complex audit checks the prerequisite identities on vertices,
oriented edges, and oriented faces: chain-map compatibility, invariance of
all three assembled masses, and equivariance of the Hodge-1 stiffness.
Only after those checks pass can the full finite-dimensional operator be
called B6-equivariant. A separate invariant-subspace check is still required
before interpreting any compressed action as a representation.

Reproduce with:

```bash
python -m pytest -q tests/test_q6_feec_full_symmetry.py
python scripts/audit_q6_feec_full_symmetry.py
```

**Epistemic status:** full-complex B6 symmetry is a finite-dimensional
structural question under audit; representation-theoretic conclusions for
the six-mode compression remain OPEN until subspace invariance is established.
## Symmetry audit of the exact-energy excess

The audit in `scripts/audit_q6_feec_excess_symmetry.py` now checks the
hypotheses needed before interpreting the compressed coordinate actions as a
group representation. It measures the full six-space leakage, leakage of
each coarse triplet, the assembled (M_1)-metric invariance, compressed
orthogonality, and equivariance of the excess Gramian. The commutant dimension
is reported as a representation commutant only if the metric, invariance, and
orthogonality checks all pass.

CI run 47374771503 passed on head
`33a0da81bcb00ad1e55c50afbff8a63025a4f728`. For (n=2,3,4), the maximum
generator equivariance defects of the excess are respectively
(0.576907), (0.576787), and (0.576999). The relative coupling between
the two compressed triplet blocks is at roundoff level
((1.06\times10^{-14}), (9.89\times10^{-15}), and
(1.06\times10^{-14})). However, the full six-dimensional coarse space
has substantial leakage under the generators (for example, up to
(0.78) for the (n=2) list), and the compressed actions are not orthogonal.
Thus the compressed commutant is only an algebraic diagnostic: **Schur's
lemma does not explain the scalar-looking blocks**. The first triplet carries
a much larger excess than the second; the latter is numerically zero at
(n=2), then nonzero at (n=3,4).

Reproduce with:

    python -m pytest -q tests/test_q6_feec_excess_symmetry.py
    python scripts/audit_q6_feec_excess_symmetry.py

This is a finite-dimensional diagnostic. It does not establish a continuum
symmetry, a stable representation under refinement, or spectral convergence.
