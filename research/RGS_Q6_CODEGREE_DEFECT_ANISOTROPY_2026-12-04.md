# RGS-Q6 codifferential-defect rank, spectrum and anisotropy

## Scope

This audit studies the refinement defect
`R = delta_f I1 - I0 delta_c` only on the six archived triplet directions
`Y6 = [Q_tangent J_A | Q_tangent J_B]`. It does not claim the rank of the
full codifferential operator on the entire coarse 1-cochain space.

The natural domain Gram is `G = Y6.T M1c Y6`; the codomain metric is
`M0f`. The squared singular values of the restricted map are the eigenvalues
of

`G^{-1/2} (R Y6).T M0f (R Y6) G^{-1/2}`.

For each triplet, the audit uses its own 3x3 coarse Gram block to whiten the
defect quadratic form. Its traceless part is
`D_s = H_s - tr(H_s) I/3`; anisotropy is reported as
`||D_s||_F / tr(H_s)`. The A/B cross block is reported separately after
sector whitening.

## Archive-backed finite-level results

The two inputs and their SHA-256 hashes are recorded in
`reports/RGS_Q6_CODEGREE_DEFECT_ANISOTROPY_2026-12-04.json`.
The archived edge ordering matches the FEEC Q6 edge ordering.

| n | restricted rank | six singular values, descending |
|---:|---:|---|
| 1 | 0 | all zero |
| 2 | 6 | 1.19594, 1.06748, 0.97062, 0.84251, 0.81643, 0.74335 |
| 3 | 6 | 1.91160, 1.69734, 1.59912, 1.39074, 1.35536, 1.24087 |
| 4 | 6 | 2.35391, 2.09217, 1.97372, 1.72018, 1.67598, 1.53643 |

The restricted map is therefore injective on the six-dimensional triplet
span for n=2,3,4, while it vanishes at n=1.

### Sector anisotropy

| n | A relative anisotropy | B relative anisotropy | normalized A/B cross block |
|---:|---:|---:|---:|
| 2 | 0.11228 | 0.13949 | 0.14108 |
| 3 | 0.08979 | 0.12420 | 0.13039 |
| 4 | 0.08809 | 0.12281 | 0.12866 |

Both defect blocks remain anisotropic. Their relative anisotropy decreases
from n=2 to n=4 but does not vanish. The absolute A/B cross-block Frobenius
norm grows (0.3830, 0.9373, 1.4090), whereas its normalization by the
geometric mean of sector traces decreases modestly.

### Principal axes

The defect vanishes at n=1, so its axes are undefined there. Comparing
eigenvectors in the fixed archived coefficient frame, with axes matched by
maximum absolute overlap:

- A, n=2 to n=3: matched rotations 5.83°, 6.37°, 4.74°.
- A, n=3 to n=4: 0.22°, 0.45°, 0.41°.
- B, n=2 to n=3: 0.82°, 5.62°, 5.62°.
- B, n=3 to n=4: 0.13°, 0.29°, 0.26°.

Thus the principal axes are already comparatively stable at n=3 to n=4.
This is finite-level stability, not proof of convergence.


### Alignment with the archived K0 anisotropy

As a separate comparison, the K0-restricted form and defect form were both
whitened by the same coarse FEEC sector Gram before comparing their principal
axes. The matched angular offsets are not small:

- A: approximately 24.0°–45.4° over n=2,3,4.
- B: approximately 34.3°–52.9° over n=2,3,4.

They are nevertheless stable from n=3 to n=4. This means the defect has its
own anisotropy orientation: it is not simply a scalar amplification of the
archived K0 anisotropy. The detailed matched overlaps and angles are in the
JSON report. This comparison is made in the common sector-whitened FEEC
frame, not by comparing raw-coordinate eigenvectors.

## Reproduction

```bash
python -m scripts.audit_rgs_q6_exact_defect_anisotropy \
  --rgs-bundle 188D_FINAL_BUNDLE.zip \
  --a13-bundle A13_RGS_PSU_QLG_KAGGLE_BUNDLE.zip \
  --n 1 2 3 4 \
  --output reports/RGS_Q6_CODEGREE_DEFECT_ANISOTROPY_2026-12-04.json
```

## Epistemic status

**NUMERICALLY_REPLAYED** on the two hash-identified archives and four finite
levels. The rank is restricted to the six-dimensional archived triplet span.
The FEEC metric is the intrinsic stratified square-cell metric used by the
repository. No smooth-manifold limit, continuum convergence, physical
renormalization, or interpretation of the defect as a new force is claimed.
