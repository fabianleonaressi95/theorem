# Jitterbug self-quadrature and receiver refinement — 2026-12-04

## CI and scope

**PASS:** GitHub Actions run [47405881551](https://github.com/fabianleonaressi95/theorem/actions/runs/47405881551). The workflow passed:
- paired source/self refinement audit;
- original nine-loop regression tests;
- receiver-refinement audit regression test;
- near-diagonal kernel and segment-distance tests;
- both full numerical audits and JSON artifact upload.

Artifact: [jitterbug-self-quadrature-refinement](https://github.com/fabianleonaressi95/theorem/actions/runs/47405881551/artifacts/15878987817).

The experimental self-block path now corrects coincident segment terms analytically, cyclically adjacent pairs adaptively, and geometrically near non-neighbour pairs using segment-to-segment centreline distance.

For non-neighbour pairs the current heuristic threshold is:
distance <= max(1.5 * max(segment_length_i, segment_length_j), 2 * core_radius).
Pairs outside that threshold remain midpoint. This is a declared numerical classification cutoff, not a proven optimal boundary or error estimator. Only self blocks are affected; inter-winding mutual blocks and interactions between distinct turn layers remain midpoint. Default option remains disabled.

## A. Independent receiver refinement

Protocol: source segments fixed at 64; receiver polygon subdivisions per triangle edge = 3, 4, 6, 8, 10 (9, 12, 18, 24, 30 segments per loop); 20 source turns, 5 receiver turns per panel; core 0.20 mm; same geometry path and circuit parameters. Baseline and corrected modes are paired at each subdivision. The finest level is a comparison reference, not exact truth.

| Receiver subdivisions | Baseline receiver self (µH) | Corrected receiver self (µH) | Baseline matrix error vs finest | Corrected matrix error vs finest | Corrected runtime ratio |
|---:|---:|---:|---:|---:|---:|
| 3 | 97.2142 | 73.7275 | 8.226% | 6.777% | 4.84× |
| 4 | 73.1868 | 55.8772 | 5.264% | 4.336% | 4.76× |
| 6 | 49.3340 | 38.1661 | 2.321% | 1.911% | 4.89× |
| 8 | 37.5341 | 29.4116 | 0.864% | 0.711% | 5.31× |
| 10 | 30.5296 | 24.2192 | 0% | 0% | 4.84× |

The corrected matrix sequence error is consistently lower (roughly 17–18% relative reduction at the first four levels), but not zero. Both modes show strong diagonal drift with receiver refinement. The correction does not eliminate the receiver self-term refinement dependence.

At 10 subdivisions, minimum eigenvalue is 21.303 µH baseline and 14.993 µH corrected; both are positive in this finite reduced case. The corrected value is about 29.6% lower. Relative discrete energy-balance residuals remain below 4e-16. This is not a continuum passivity proof.

## B. Source-segment refinement with geometric near-pair correction

Protocol: source segments = 64, 128, 192, 256; receiver subdivisions fixed at 3; 20/5 turns; same 4-frame reduced setup.

| Source segments | Baseline source self (mH) | Corrected source self (mH) | Baseline matrix error vs own 256 ref | Corrected matrix error vs own 256 ref | Runtime ratio |
|---:|---:|---:|---:|---:|---:|
| 64 | 2.295848 | 2.072744 | 152.40% | 142.65% | 5.00× |
| 128 | 1.332655 | 1.229279 | 48.41% | 45.12% | 5.53× |
| 192 | 1.028371 | 0.964067 | 15.56% | 14.45% | 5.88× |
| 256 | 0.884275 | 0.839085 | 0% | 0% | 5.98× |

The geometric near-pair extension changes the corrected source self value only slightly relative to the prior diagonal-plus-cyclic-only experiment, but it raises runtime overhead to about 5–6×. The matrix error improvement remains modest. The source self-inductance still drifts strongly under refinement; no convergence is demonstrated.

At 256 segments, minimum eigenvalue is 73.335 µH baseline and 49.848 µH corrected. Source electrical work is 123.889 J baseline and 123.896 J corrected; magnetic-energy change is 0.130546 J and 0.123907 J respectively. Mechanical port work remains about 1.59e-12 J. Relative energy residual remains below 5e-16. The identity validates the discrete time update, not the inductance quadrature.

## C. Interpretation and next work

Established numerically:
- exact segment-to-segment distance can classify non-neighbour near pairs in tested crossing, parallel and skew cases;
- adaptive integration executes for the selected near pairs in both full reduced audits;
- the corrected matrix sequence error is modestly lower in both source and receiver refinement sweeps;
- finite-case matrices remain positive definite in these runs;
- discrete energy balance remains at floating-point roundoff.

Not established:
- full matrix convergence or a continuum limit;
- rigorous error bounds for adaptive quadrature or for the distance cutoff;
- accurate mutual blocks between different windings or turn layers;
- physical conductor cross-section, leads, insulation, return paths, crossovers, thermal constraints or experimental validation;
- continuum passivity.

**Decision:** keep the accurate mode opt-in and disabled by default. It is an improved experimental quadrature path, not a validated production replacement. The 5–6× runtime cost and residual source/receiver self-term drift motivate the next step: derive a better near-pair integral strategy (including mutual blocks), benchmark it against independent high-accuracy references, and separate quadrature error from the regularization/core model.
