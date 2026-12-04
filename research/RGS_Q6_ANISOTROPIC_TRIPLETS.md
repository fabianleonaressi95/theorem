# RGS anisotropic triplets transported to Q6 FEEC

## Purpose

This audit preserves the three distinct principal directions in each archived RGS
triplet. It does not replace them with isotropic three-dimensional blocks and
does not invoke Schur's lemma.

The explicit bridge is the archived isometric map
\[
Q_{\mathrm{tangent}}:\mathbb R^{188}\to C^1(Q_6),\qquad
Y_A=Q_{\mathrm{tangent}}J_A,\quad Y_B=Q_{\mathrm{tangent}}J_B.
\]
The archived FEEC edge order is checked before any comparison.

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
