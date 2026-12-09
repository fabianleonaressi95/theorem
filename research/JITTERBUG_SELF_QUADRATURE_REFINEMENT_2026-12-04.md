# Jitterbug paired self-quadrature refinement audit — 2026-12-04

## Result and classification

**CI PASS** — GitHub Actions run [47404362551](https://github.com/fabianleonaressi95/theorem/actions/runs/47404362551), including the regression test, full four-level paired audit and JSON artifact upload.

**Scientific conclusion: partial improvement, not convergence.** The analytic diagonal plus adaptive cyclic-neighbour correction modestly reduces the full matrix sequence error against the 256-segment reference, but the improvement is only about 6–7% at the first three levels. Source self-inductance still drifts strongly with source refinement. The minimum eigenvalue remains positive in this finite reduced experiment, but decreases materially under the correction. The result does not validate continuum passivity.

## Protocol

Paired baseline and corrected runs use identical geometry, drive, path, resistance, pitch, core radius and discretization level:
- source polygon segments: 64, 128, 192, 256;
- receiver triangle subdivisions: 3 per edge, fixed to isolate the source-segment sweep;
- 20 primary turns and 5 receiver turns per panel;
- source and receiver pitch: 0.10 mm;
- regularization radius: 0.20 mm;
- ds = 0.24; 4 frames; 9×9 inductance matrices.

Corrected mode replaces only (i) each segment's coincident self contribution by the closed-form regularized integral and (ii) both ordered contributions for cyclically adjacent segment pairs by adaptive composite Gauss-Legendre integration. All other terms remain midpoint. Gauss order was increased from 6 to 12 after the first full audit failed to meet tolerance by 16 panels. The relative tolerance remains 1e-5; it was not relaxed.

## Main measurements

| Source segments | Baseline source self (mH) | Corrected source self (mH) | Baseline receiver self (µH) | Corrected receiver self (µH) | Minimum eigenvalue baseline (µH) | Corrected (µH) | Runtime ratio corrected/baseline |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 64 | 2.295848 | 2.072741 | 97.2142 | 73.7257 | 73.3348 | 49.8463 | 4.21 |
| 128 | 1.332655 | 1.229277 | 97.2142 | 73.7257 | 73.3348 | 49.8463 | 3.35 |
| 192 | 1.028371 | 0.964065 | 97.2142 | 73.7257 | 73.3348 | 49.8463 | 2.66 |
| 256 | 0.884275 | 0.839084 | 97.2142 | 73.7257 | 73.3348 | 49.8463 | 2.08 |

The corrected source self term is lower than the midpoint value by 9.72%, 7.76%, 6.25% and 5.11%, respectively. The corrected receiver self term is lower by about 24.16% at every level. Because receiver subdivision is held fixed, the receiver diagonal's invariance across this table is not a receiver-refinement result.

## Matrix refinement against each mode's own 256-segment reference

| Source segments | Midpoint baseline error | Corrected error |
|---:|---:|---:|
| 64 | 152.40% | 142.65% |
| 128 | 48.41% | 45.12% |
| 192 | 15.56% | 14.45% |
| 256 | 0% (reference) | 0% (reference) |

The corrected error is lower by only about 6.4–7.1% relative to the baseline error at 64–192 segments. This is a modest improvement, not stabilization: at 192 segments the corrected sequence still differs from its 256-segment reference by 14.45%.

The minimum eigenvalue remains positive in all tested frames, but drops from 73.335 µH to 49.846 µH (about 32.0%). Since the matrix is finite, regularized and assembled symmetrically, this is only a numerical finite-case check—not a proof of continuum passivity.

## Circuit and energy outputs

At 256 source segments:
- peak primary current: 17.18318 A baseline; 17.18540 A corrected;
- peak receiver current: 2.22073 µA baseline; 2.22097 µA corrected;
- source electrical work: 123.88902 J baseline; 123.89570 J corrected;
- Joule heat: 123.75848 J baseline; 123.77180 J corrected;
- magnetic-energy change: 0.130546 J baseline; 0.123907 J corrected;
- mechanical port work: about 1.59×10⁻¹² J in both cases;
- relative discrete energy-balance residual: 1.69×10⁻¹⁶ baseline; 1.77×10⁻¹⁶ corrected.

The energy identity remains at floating-point roundoff, as expected from the implicit-midpoint scheme. It does not validate the inductance quadrature or demonstrate useful mechanical-to-electrical conversion.

## Runtime

Corrected runtime is 4.21×, 3.35×, 2.66× and 2.08× the baseline runtime across the four levels. Absolute times in this GitHub runner were 1.097 s versus 0.261 s at 64 segments and 1.843 s versus 0.888 s at 256 segments. These are single-run wall times, not a statistically characterized performance benchmark.

## What this establishes—and what it does not

Established numerically:
1. the integrated correction executes at all four source-segment levels with the declared adaptive tolerance;
2. it systematically lowers the self diagonal contributions relative to midpoint;
3. it modestly reduces the matrix-sequence error relative to the 256-segment reference;
4. finite-case eigenvalues remain positive in this reduced 20/5-turn setup;
5. the discrete energy identity remains satisfied to roundoff.

Still open:
1. source self-inductance remains strongly refinement-dependent in both modes;
2. receiver refinement has not been tested here because receiver subdivision is fixed at 3;
3. non-neighbouring near interactions, distinct winding-layer interactions and all mutual blocks remain midpoint;
4. the 256-segment level is a comparison reference, not exact truth;
5. no continuum convergence, rigorous adaptive error bound, physical wire cross-section, lead/return/crossover model, or experimental validation is established.

**Decision:** retain `accurate_self_quadrature` as an opt-in experimental path. Do not treat this correction as a replacement for the full quadrature-convergence problem. The next audit must refine receiver subdivisions independently and test non-neighbouring near pairs and inter-layer interactions.
