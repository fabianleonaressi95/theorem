# Q6 A/B dense spectral scan: verified GitHub Actions result

**Status:** NUMERIC  
**Date:** 2026-12-29  
**Repository:** `fabianleonaressi95/theorem`  
**Pull request:** [#1998 — Q6: dense A/B spectral scan and perturbation audit](https://github.com/fabianleonaressi95/theorem/pull/1998)  
**Workflow run:** [#9 — Q6 A-B ambient metric perturbation audit](https://github.com/fabianleonaressi95/theorem/actions/runs/52530235414)  
**Run ID:** `52530235414`  
**Artifact:** `q6-ab-metric-perturbation-results` (artifact ID `18147394632`; SHA-256 `b1df3ddfbce027176ee1dfc3a16ee75317cc8f9671850f86936f0274a1ef94a7`)

## 1. Execution and artifact validation

The GitHub Actions run completed with conclusion **success**. All job steps completed, including the controlled metric perturbation calculation and artifact upload.

The downloaded artifact contains `Q6_FREUDENTHAL_AB_METRIC_PERTURBATIONS.json`. Its `dense_diagonal_scan` object contains exactly **41 records**, over
`[0.6885, 0.6915]`, with four lowest positive eigenvalues for each of A and B in degrees 1 and 2.

This validates execution of the dense scan; it does not turn its floating-point spectral data into exact certificates.

## 2. Degree-one crossing

For the first sorted positive eigenvalue of the degree-one Laplacian, the gap is defined as
`lambda_1(B) - lambda_1(A)`.

The 41-point scan detects a sign change in the adjacent-sample bracket

`epsilon in [0.689475, 0.68955]`,

with endpoint gap values

- at `epsilon = 0.689475`: `+8.335762504182997e-06`;
- at `epsilon = 0.68955`: `-6.82585519662382e-07`.

Thus the first ordered positive eigenvalue changes relative ordering between A and B inside this narrow interval. This is a **NUMERIC sign-change bracket**, not an exact root certificate and not a proof of uniqueness.

For the other three tracked *ordered indices* in degree 1, no sign change occurs on the 41-point grid. Their sampled gap ranges are:

| Ordered mode | Minimum gap B-A | Maximum gap B-A |
|---|---:|---:|
| 2 | 0.009562152666 | 0.010001183298 |
| 3 | 0.105167260513 | 0.105746418096 |
| 4 | 0.126352061731 | 0.126823726666 |

## 3. Degree-two comparison

No sign change is detected for any of the four lowest positive ordered eigenvalue indices in degree 2. The sampled gap ranges are:

| Ordered mode | Minimum gap B-A | Maximum gap B-A |
|---|---:|---:|
| 1 | 0.020568483116 | 0.020653698507 |
| 2 | 0.021646096502 | 0.021801265602 |
| 3 | 0.018354160863 | 0.018447250125 |
| 4 | 0.017106387369 | 0.017277579755 |

## 4. Metric admissibility and harmonic checks

Across the dense scan, the smallest eigenvalue of the ambient metric matrix is `0.3085`; all sampled metrics are therefore positive definite.

The artifact reports harmonic residuals at numerical roundoff scale in the baseline and in the perturbation samples. The exact cohomology certificates are separate and are not changed by a positive-definite metric perturbation.

## 5. Interpretation and limitations

The computation supports the following restricted statement:

> Along the tested one-parameter ambient metric family `H(epsilon)=I+epsilon*diag(1,-1,0,0)`, the first *ordered* positive eigenvalue of the degree-one Laplacian exhibits a numerical A/B relative-ordering crossing near `epsilon ≈ 0.6895`; the next three ordered degree-one modes and the first four ordered degree-two modes show no crossing on the sampled interval.

Important limitations:

1. Eigenvalues are floating-point numerical approximations.
2. The scan follows sorted eigenvalue indices, **not eigenvectors or continuously tracked eigenspaces**. It therefore does not establish spectral-branch identity through possible degeneracies or avoided crossings.
3. A finite 41-point grid does not exclude additional crossings between samples.
4. The one-dimensional test does not establish a direction-uniform perturbation radius.
5. Only the stated ambient metric direction and interval were tested.
6. This is a spectral effect, not a change of Betti numbers or cohomology.

## 6. Epistemic classification

- **PASS:** GitHub Actions execution and artifact upload.
- **NUMERIC:** the 41-point spectral scan and the degree-one sign-change bracket.
- **EXACT_CERTIFICATE (separate audits):** the previously established rational cochain identities, ranks and Betti numbers.
- **OPEN:** eigenvector/eigenspace continuation, exact certification of the crossing, uniqueness of the crossing, and robustness over a multidimensional class of metric perturbations.

No merge is performed by this dossier update.
