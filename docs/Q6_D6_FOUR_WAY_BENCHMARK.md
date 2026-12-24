# Four-way D6/Q6 benchmark: feature geometry × connection

**Status: NUMERIC_SYNTHETIC_MULTI_SEED_BENCHMARK.** This experiment is synthetic and is not a psychophysical or physiological validation.

The factorial design separates two effects that were confounded in the initial comparison:

| Feature geometry | Flat graph | Levi-Civita connection |
|---|---|---|
| First-order chart disparity | Model A | Model B |
| Exact spherical-log disparity | Model C | Model D |

For the exact feature, noisy retinal unit rays are mapped to their geodesic midpoint \(c\), and the tangent vector is
\[
\Delta_c=\operatorname{Log}_c(r_R)-\operatorname{Log}_c(r_L).
\]
It is expressed in the azimuth/elevation frame at \(c\), then transported to the training-only frame of each Q6 state. The first-order arm retains the prior chart-coordinate difference. The connection arms differ only in the Q6 diffusion operator.

The benchmark repeats the four arms over three seeds and three angular noise levels (0.02, 0.05, 0.08 rad), using the same stimulus grid, stimulus-level 70/15/15 split, training-only state frames, validation-selected ridge regularization, and paired bootstrap contrasts. The full machine-readable output is emitted to `audits/Q6_D6_FOUR_WAY_MULTISEED.json`.

Primary contrasts:
- Levi-Civita versus flat, separately for each feature geometry;
- exact spherical-log versus first-order feature, separately for each connection.

No claim of a sheaf advantage is justified unless the paired uncertainty intervals and cross-seed/noise behavior support it. Even then, the conclusion is restricted to this synthetic protocol. The 1+7+7+49 state partition is retained; the 49 mixed states are not assigned a physiological interpretation.
