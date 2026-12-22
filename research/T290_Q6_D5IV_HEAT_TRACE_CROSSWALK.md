# T290 — Q6–D5-IV normalized partial heat-trace crosswalk

**Status:** NUMERIC comparison of normalized spectral shapes. Draft continuation of T289; no merge.

## Question

Can the exact five-dimensional Q6 Fourier blocks already isolated in T279-bis/T284 be compared responsibly with the first five numerical radial modes of the compact (D_5^{IV}) problem?

The comparison must preserve the fact that the period-5 Davenport–Heilbronn block and the T280 face-energy block do not commute. They are therefore kept as four distinct Q6 spectra: DH (C_2=+), DH (C_2=-), face (C_2=+), face (C_2=-).

## Basis metric — essential correction

The degree-five representation is expressed in the augmentation basis (e_i-e_6), (1\le i\le5). This basis is not orthonormal for the ambient Euclidean dot product. Its exact Gram matrix is
[
G_{ij}=\langle e_i-e_6,e_j-e_6\rangle=\delta_{ij}+1,
\qquad G=I_5+\mathbf1\mathbf1^T.
]
A Fourier block (B) is self-adjoint in this representation precisely when (GB) is symmetric. The audit checks this condition and solves the generalized eigenproblem
[
(GB)v=\lambda Gv
]
using a symmetric generalized eigensolver. It does **not** apply ordinary Euclidean diagonalization to the raw coordinate matrix. This correction is necessary to obtain the representation-invariant spectrum.

## Definition of the shape comparison

For each five-value spectrum ((\lambda_1,\ldots,\lambda_5)), define
[
  \widehat\lambda_i=
  \frac{\lambda_i-\lambda_{\min}}{\lambda_{\max}-\lambda_{\min}}.
]
At fixed dimensionless times (\tau\in\{0.25,0.5,1,2,4\}), compute the normalized five-mode heat trace
[
  \widehat\Theta_5(\tau)
  =\frac15\sum_{i=1}^{5}e^{-\tau\widehat\lambda_i}.
]
The same normalization is applied independently to each Q6 block and to the first five D5 radial FEM eigenvalues on each of the three T289 meshes.

This removes arbitrary additive offsets and positive scale factors. It deliberately compares **spectral shape only**; it cannot test an absolute eigenvalue scale or a physical coupling.

## Provenance and method

- Q6 DH matrices: exact integer (5\times5) Fourier blocks from T279-bis, with the original class-average denominator 90 recorded.
- Q6 face matrices: exact integer (5\times5) Fourier blocks from T284/T280.
- Q6 metric: exact augmentation Gram matrix (G=I_5+\mathbf1\mathbf1^T); generalized self-adjoint eigenproblem checked block by block.
- D5-IV: first five numerical eigenvalues at (T=1) from T289 meshes (36\times24), (48\times32), and (72\times48).
- The script reports all five normalized eigenvalues, all five heat-trace samples, and the maximum absolute heat-trace gap for every Q6-block/D5-mesh pair.

## Interpretation limits

The D5 values are finite-mesh approximations and only five radial modes are included. Thus (\widehat\Theta_5) is a **partial** heat trace, not the full heat trace of the differential operator. Since each spectrum is independently shifted and rescaled, a small curve gap would be a shape resemblance, not an operator identity; a large gap would only refute this particular five-mode affine-shape comparison.

No fitting of a mode index, no chosen subsequence, and no common physical scale are introduced. The two Q6 operators remain separate because the T279-bis commutators with T280 are nonzero in both (C_2) sectors.

## Epistemic ledger

| Claim | Status |
|---|---|
| Q6 five-dimensional matrices | EXACT_CERTIFICATE inherited from T279-bis/T284 |
| Q6 self-adjoint spectra in augmentation metric | NUMERIC generalized eigensolve; metric and matrices exact |
| D5-IV radial eigenvalues | NUMERIC, inherited from T289 |
| Affinely normalized five-mode heat traces | NUMERIC |
| D5–Q6 spectral equivalence or intertwiner | OPEN |
| Full heat-trace identity / continuum limit | OPEN |
| PSU–Anti-Twin or \(\alpha_{em}\) interpretation | OPEN |

## Reproduction

```bash
python -m pip install numpy scipy
python -m audits.t290_q6_d5iv_heat_trace_crosswalk
python -m unittest tests.test_t290_q6_d5iv_heat_trace_crosswalk -v
```


## Numerical outcome (CI artifact, 2026-12-20)

The T290 GitHub Actions run generated the machine-readable report artifact `t290-heat-trace-report`. At the finest T289 mesh (72x48), the maximum absolute difference over the five sampled values of \(\tau\) is:

| Q6 block | Maximum normalized partial-trace gap |
|---|---:|
| Davenport–Heilbronn, \(C_2=+\) | **0.032131** |
| Davenport–Heilbronn, \(C_2=-\) | 0.139589 |
| T280 face energy, \(C_2=+\) | 0.074133 |
| T280 face energy, \(C_2=-\) | 0.191086 |

The finest-mesh normalized traces, in the order \(\tau=(0.25,0.5,1,2,4)\), are:

- D5-IV: \((0.884322,0.787824,0.639019,0.456004,0.299977)\).
- DH \(C_2=+\): \((0.893660,0.804229,0.664564,0.488135,0.329145)\).
- Face energy \(C_2=+\): \((0.894223,0.806796,0.673632,0.512685,0.374111)\).

The DH-positive block is the closest of these four affine-normalized five-mode comparisons. The gap is stable across the three D5 meshes (0.032526, 0.032296, 0.032131), but it is not zero. This is a **NUMERIC shape resemblance only**, not a spectral identity or an operator intertwiner. The other three sectors remain visibly farther away under this fixed comparison.
