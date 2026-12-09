# Jitterbug inter-winding mutual near-pair audit — 2026-12-04

## Result

**PASS:** dedicated workflow [47408374794](https://github.com/fabianleonaressi95/theorem/actions/runs/47408374794), including all self/receiver regression tests, the new mutual-block regression, the source and receiver refinement audits, the mutual near-pair audit and artifact upload.

Artifact: [jitterbug-self-quadrature-refinement](https://github.com/fabianleonaressi95/theorem/actions/runs/47408374794/artifacts/15880766201).

## Method

The solver now exposes a separate opt-in flag, accurate_near_mutual_quadrature, independent of accurate_self_quadrature. It acts only on off-diagonal winding blocks. Candidate segment pairs are first screened by a midpoint-distance upper bound, then checked by exact segment-to-segment centreline distance. A pair is adaptively integrated when:

- its centreline distance is at most max(1.5 times the longer segment length, 2 times the core radius); and
- its centreline distance is strictly greater than 4 times the core radius.

The lower exclusion is deliberate. The first experiment found a near-coincident pair at distance 8.05e-5 m for a 2e-4 m core. The uniform composite Gauss kernel did not meet its 1e-5 relative tolerance even after 32 panels. Such near-intersections are a distinct singular-quadrature problem; they remain midpoint rather than being falsely reported as converged. The adaptive call uses Gauss order 12, rtol 1e-5, atol 1e-14 and max_panels 32.

## Paired reduced result

Both runs use source_segments=64, receiver subdivisions=3, 20 primary turns, 5 receiver turns per panel, source/receiver pitch 0.10 mm, core radius 0.20 mm and ds=0.24. Self blocks remain midpoint in both runs, isolating the inter-winding correction.

| Quantity | Midpoint | Adaptive safe mutual near-pairs |
|---|---:|---:|
| Runtime | 0.2795 s | 6.9872 s |
| Minimum matrix eigenvalue | 73.3348 µH | 76.0576 µH |
| Peak primary current | 17.114001 A | 17.114001 A |
| Peak receiver current | 2.213558 µA | 2.213559 µA |
| Relative energy residual | 3.499e-16 | 3.498e-16 |

Additional comparisons:
- full 9x9 matrix relative change: 0.1463%;
- source-to-receiver mutual block relative change: 0.0000%;
- receiver-to-receiver mutual block relative change: 1.2273%;
- maximum absolute self-diagonal change: exactly zero.

Thus this reduced geometry has no accepted safe near-pair corrections in the source-to-receiver block; the measurable correction is in receiver-to-receiver mutual terms. The finite-case minimum eigenvalue remains positive and rises slightly, but this is not a passivity theorem. The 25x runtime ratio is substantial and is a single-run CI timing, not a statistically characterized benchmark.

## Interpretation

Established:
1. the mutual-block flag is independent of the self-block flag;
2. the correction changes off-diagonal mutual terms while leaving self diagonals unchanged;
3. the reduced audit completes at the declared adaptive tolerance for the selected safe near pairs;
4. discrete energy-balance residual remains at floating-point roundoff.

Still open:
- near-coincident/intersecting mutual segments with distance <= 4 core radii remain midpoint;
- source-to-receiver mutual terms did not change in this particular reduced setup;
- no complete mutual-matrix convergence, continuum limit, rigorous adaptive error bound, continuum passivity, physical conductor or experimental validation;
- runtime overhead is high.

**Decision:** retain the mutual correction as a separate opt-in experimental switch. Do not enable it by default. A Duffy/local-coordinate or analytic near-intersection treatment is needed before claiming comprehensive mutual near-diagonal accuracy.
