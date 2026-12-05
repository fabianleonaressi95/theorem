# RGS-Q6 defect-channel scaling audit: n=2..8

**Status:** descriptive finite-level regression; no asymptotic or continuum claim.

## Scope and fixed coordinates

This audit consumes the archive-backed report
`reports/RGS_Q6_DEFECT_CROSS_CHANNEL_TRANSPORT_N8_2026-12-05.json`.
It uses the three singular values of the cross-channel block
\[
C_n=W_A(H_n)_{AB}W_B
\]
in the fixed sector-whitened A/B coordinates already specified by that report.
No level-dependent principal-axis rotation is introduced.

The rank-zero level n=1 is excluded. The analyzed levels are n=2,...,8.

## Regression diagnostics

For each ordered singular channel j=1,2,3, two descriptive fits are computed:

\[
\sigma_j(n)=a_jn+b_j,
\qquad
\log\sigma_j(n)=\log A_j+p_j\log n.
\]

The power fit is repeated on windows n_min,...,8 for n_min=2,3,4,5.
The implementation is in `scripts/audit_rgs_q6_defect_scaling.py`; the machine-readable output is
`reports/RGS_Q6_DEFECT_SCALING_N2_N8_2026-12-05.json`.

| Channel | Affine slope | Affine intercept | Affine R² | Global power p (2–8) | p (5–8) |
|---:|---:|---:|---:|---:|---:|
| 1 | 0.417796 | −0.467469 | 0.999830 | 1.483758 | 1.208896 |
| 2 | 0.241092 | −0.311050 | 0.999438 | 1.642283 | 1.244984 |
| 3 | 0.122106 | −0.174559 | 0.998748 | 1.838087 | 1.268690 |

The affine fits are close over the observed interval. However, the fitted power exponents decrease substantially as the lower endpoint is moved from n=2 to n=5. This window sensitivity prevents interpreting the global exponents as stable scaling dimensions.

## Normalized singular values and relative coupling

For all three channels, \(\sigma_j(n)/n\) increases at every observed level. In particular:

| Channel | σ/n at n=2 | σ/n at n=8 | Increase factor |
|---:|---:|---:|---:|
| 1 | 0.173983 | 0.358718 | 2.062 |
| 2 | 0.075360 | 0.201640 | 2.676 |
| 3 | 0.026830 | 0.099764 | 3.718 |

Thus the tested normalization by n does not show a plateau.

The relative cross-coupling decreases from 0.1410804322 at n=2 to 0.1268396211 at n=8, a decrease of approximately 10.1% over this finite window. This is a finite-window trend, not evidence for a limiting constant.

## Directional transport

The minimum mean left/right singular-vector overlap under the Hungarian channel assignment is:

| Transition | Minimum mean overlap |
|---|---:|
| 2→3 | 0.980499 |
| 3→4 | 0.999916 |
| 4→5 | 0.999812 |
| 5→6 | 0.999969 |
| 6→7 | 0.999981 |
| 7→8 | 0.999992 |

This supports stable matching of the three ordered directions between adjacent tested levels. It does not prove convergence of those directions in a continuum space.

## Conclusions and non-conclusions

**Supported by the archived finite-level data:**
- all three cross-channel singular values increase from n=2 through n=8;
- affine fits in sigma versus n are descriptively close on this window;
- global power exponents are fit-window sensitive;
- sigma/n has no observed plateau;
- relative A/B cross-coupling decreases over the observed window;
- adjacent-level channel directions remain strongly matched.

**Not established:**
- an asymptotic power law or exponent;
- an affine law valid beyond n=8;
- a continuum limit or convergence rate;
- a physical interpretation, conserved mode, or new interaction.

The next discriminating computation should extend the same fixed-coordinate replay to additional nested levels and report uncertainty/conditioning diagnostics, rather than promote any current fit to a theorem.
