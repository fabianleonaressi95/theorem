> **CORRECTION — 2026-12-10:** The previous FEEC replay treated the 192 rows of Q_tangent as if they were the 192 Q6 edges. This is false: they are 64 vertex-major Cartesian displacement triples. All FEEC numerical tables and symmetry/spectral conclusions below that were derived from the direct identification Q_tangent J_A/B are **SUPERSEDED / INVALID PENDING REPLAY**. The archive-level J_A/J_B and K0 diagnostics in R^188 remain valid. The corrected edge frame is obtained by integrating the piecewise-linear nodal vector field along each oriented Q6 edge, (B_1 u)_e = 1/2 (u_i+u_j) dot (X_j-X_i); implementation: scripts/audit_rgs_q6_anisotropic_triplets.py. This correction does not yet supply the separate bridge from the 64-point Q6 model to the 538-vertex relative métro.

# RGS anisotropic triplets transported to Q6 FEEC

## Purpose

This audit preserves the three distinct principal directions in each archived RGS
triplet. It does not replace them with isotropic three-dimensional blocks and
does not invoke Schur's lemma.

The archive map Q_tangent sends coefficient vectors to 64 vertex-major
Cartesian displacement triples. The corrected edge cochains require the
separate oriented-edge line-integral map B_1 described in the correction
notice above. Matching the edge ordering is necessary but does not by itself
identify nodal displacement coordinates with edge cochains.

## Archived RGS triplet diagnostics

The archive stores \(J_A,J_B\in\mathbb R^{188\times3}\), with
\(J=[J_A\mid J_B]\). The archived reduced forms are
\[
J_A^TK_0J_A\simeq\operatorname{diag}(0.5,0.6,0.7),\qquad
J_B^TK_0J_B\simeq\operatorname{diag}(0.8,0.9,1.0).
\]
These are anisotropic triplets: their principal values are not degenerate.
Both traceless tensors have eigenvalues \((-0.1,0,0.1)\),
\(\operatorname{tr}(D^2)=0.02\), and \(\det D\simeq0\).
Their isotropic means are 0.6 and 0.9. Relative Frobenius anisotropies
are approximately 0.13484 and 0.09035.

Internal archive checks give \(J_A^TJ_A\simeq I_3\),
\(J_B^TJ_B\simeq I_3\), \(J_A^TJ_B\simeq0\),
\(\|P_GJ_A\|_F\simeq8.1\cdot10^{-16}\),
\(\|P_GJ_B\|_F\simeq9.3\cdot10^{-16}\), and K0-invariance residuals
approximately \(6.9\cdot10^{-15}\) and \(8.0\cdot10^{-15}\).

**Provenance qualification:** arrays are internally cross-checked against the
companion A13 archive, including equality of the two stored K0 matrices and
the isometry of Q_tangent. Their historical producer/provenance is not
certified. Results are conditional on archived inputs; no original derivation
of J_A/J_B is claimed.

## FEEC comparison

For each refinement n, let \(I_1=P_1/n^2\) be the integrated Nedelec
inclusion. The transported triplets are \(I_1Y_A\) and \(I_1Y_B\).
For each triplet the audit forms its FEEC metric Gram G and exact/coexact
Hodge quadratic forms H, then reports
\[
\widehat H=G^{-1/2}HG^{-1/2}.
\]
It reports all three eigenvalues, traceless anisotropy invariants and
principal axes. A/B coupling is measured in the combined six-dimensional
M1-orthonormal frame. K0 axes are compared to FEEC axes only after using
the same FEEC metric whitening; this is an alignment diagnostic, not an
assertion that K0 and the FEEC Hodge operator coincide.

Reproduce with:
```bash
python scripts/audit_rgs_q6_anisotropic_triplets.py \
  --rgs-bundle 188D_FINAL_BUNDLE.zip \
  --a13-bundle A13_RGS_PSU_QLG_KAGGLE_BUNDLE.zip
python -m pytest -q tests/test_rgs_q6_anisotropic_triplets.py
```

The two archives are inputs and are not committed as trusted source data.
Tests cover the anisotropy and metric-whitening primitives; archive-backed
execution reproduces the FEEC transport table.

## Epistemic boundary

This is a finite-dimensional, finite-refinement comparison on the intrinsic
Q6 square-stratum FEEC complex. It does not establish a continuum limit,
physical polarization interpretation, Lorentzian signature, or a symmetry
explanation for the anisotropy.

## Archive-backed finite-level results (n=1,2,3,4)

The two supplied archives were unpacked and their stored matrices cross-checked.
The exact archive SHA-256 values used for this calculation were:

- 188D bundle: `a2660035925a63e04e63ba2ccf15496fb2ef76be75dd3ad9c814977324b76aa2`
- A13 bundle: `7ca0cdfeadbe1d693d4f776a5e22d957630b206b842f4b822f3afb578c488922`

The archived (Q_{\mathrm{tangent}}) has Frobenius column-isometry defect
(1.31\cdot10^{-14}). The archive edge order matches the FEEC Q6 edge order
exactly after accounting for the reversed axis-label convention. The mapped
triplets remain anisotropic after metric whitening.

| n | A Hodge eigenvalues | A relative anisotropy | B Hodge eigenvalues | B relative anisotropy |
|---:|---|---:|---|---:|
| 1 | 4.93625, 5.29321, 5.88441 | 0.07260 | 5.29794, 5.62800, 5.89695 | 0.04364 |
| 2 | 5.62946, 6.32684, 6.71016 | 0.07171 | 6.28733, 6.37971, 7.04284 | 0.05115 |
| 3 | 6.79960, 7.94182, 8.17189 | 0.07833 | 7.64952, 7.74835, 9.02500 | 0.07672 |
| 4 | 7.77389, 9.29276, 9.41226 | 0.08419 | 8.69053, 8.99552, 10.70800 | 0.09341 |

The exact/coexact split is informative. The coexact triplet spectra are
constant over these levels:
- A: (2.79727, 3.13969, 3.72111);
- B: (2.51251, 3.23922, 3.82226).

The exact-energy spectra increase with refinement, while the coexact spectra
are unchanged. This matches the FEEC structure: the integrated Nedelec map
commutes with (d_1) and is an (M_2)-isometry, whereas the exact-energy
pullback contains the positive fine-scale codifferential remainder.

The normalized A/B metric overlap is (0.03387) at all four levels. The
normalized A/B energy-coupling Frobenius norm increases:
| n | A/B energy coupling | relative coupling |
|---:|---:|---:|
| 1 | 0.54123 | 0.04017 |
| 2 | 0.89630 | 0.05708 |
| 3 | 1.44811 | 0.07467 |
| 4 | 1.91606 | 0.08514 |

Thus the two anisotropic triplets are not mutually decoupled under the FEEC
Hodge quadratic form, even though their archived Euclidean tangent bases are
orthogonal and the metric overlap after the Q6 map is small. The cross-energy
is real and must not be erased by block-diagonal assumptions.

The principal axes also do not remain fixed. The mean best-matched absolute
axis overlap between archived (K_0) anisotropy and the FEEC total-Hodge
anisotropy is approximately:
| n | A axes | B axes |
|---:|---:|---:|
| 1 | 0.937 | 0.806 |
| 2 | 0.887 | 0.856 |
| 3 | 0.858 | 0.758 |
| 4 | 0.761 | 0.778 |

These are finite-level diagnostics, not limiting alignment claims. The
relative anisotropy remains nonzero in both sectors; the A/B energy coupling
also grows over the tested refinements. No symmetry argument or isotropic
triplet approximation is used.

## Relation to the six-mode FEEC result in PR #846

The two triplets used here are the archived 188D RGS bases (J_A,J_B),
transported by (Q_{\mathrm{tangent}}). They are **not** the first and second
three-eigenvector clusters of the coarse FEEC eigensystem used in PR #846.
Therefore the near-zero inter-cluster block coupling reported in PR #846
(∼ (10^{-14})) is a statement about those FEEC eigen-clusters only.
It cannot be attributed to, or substituted for, the coupling of the RGS
anisotropic triplets. After the explicit RGS-to-edge map, the latter coupling
is nonzero and increases over n=1,2,3,4 as reported above.
