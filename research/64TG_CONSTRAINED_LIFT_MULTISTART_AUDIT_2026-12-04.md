# 64-TG constrained-lift: independent multi-start audit

**Purpose.** Revisit the first infeasible returned iterate of the merged nonlinear constrained-lift experiment (PR #802) at Gray-path sample 20, without treating SLSQP termination as a geometric theorem.

The existing experiment uses 12 prescribed cuboctahedral anchors, 51 interior variables, the FCC graph Dirichlet objective, and 168 signed-volume inequalities. The previous run reported feasible returned iterates through frame 19 and a first infeasible returned iterate at frame 20. This new audit reaches frame 20 from the last feasible continuation point and tests six deterministic initializations:

1. last feasible continuation point;
2. unconstrained graph-harmonic minimizer;
3. their midpoint;
4. three reproducible perturbations of the last feasible point.

For every start it records the initial and final minimum constraint margin, SLSQP status/message, iteration count, objective, and minimum oriented-volume ratio. A feasible returned point at frame 20 would show that the previous failure was initialization/optimizer dependent at that sample. If no start is feasible, the conclusion is only that this finite search did not find one.

**Explicit limits:** this is not a global feasibility certificate, not a proof of nonexistence, not a full-path immersion, and not a test of global injectivity or collision freedom. The prescribed 12-anchor Gray path is a numerical sample. A subsequent continuation study would still be needed even if frame 20 is feasible.

Reproduce with:

```bash
python -m unittest tests.test_64tg_constrained_lift_multistart -v
python audits/audit_64tg_constrained_lift_multistart.py --ds 0.06 --eps 1e-5 --target-frame 20
```


## Path-step audit correction

The first fallback run at `ds=0.06` reached frame 30, but the subsequent half-step comparison exposed a path-sampling defect: the coarse `ds=0.06` pseudo-arclength samples jump across the first octahedral collapse and continue on the post-collapse branch. Its representative radius falls below the octahedral value (1/\sqrt{2}) (minimum approximately 0.57735), and the sampled radius is not monotone. Therefore the frame-20/frame-31 continuation results at `ds=0.06` are useful optimizer diagnostics on that coarse continued branch, but **must not be interpreted as the standard cuboctahedron-to-octahedron Jitterbug segment**.

At `ds=0.03`, the path generator stops at its first sampled collapse-threshold event after 26 frames. The representative radius ends at approximately 0.708323 (octahedral endpoint radius (1/\sqrt{2}\approx0.707107)); the terminal minimum anchor separation is approximately 0.004862, below the configured 0.03 collapse threshold. All 26 sampled frames returned feasible 63-vertex extensions satisfying the 168 signed-volume inequalities to the declared tolerance. Frame 24 had an SLSQP warning, but its returned iterate remained feasible; the minimum sampled oriented-volume ratio was approximately (9.97821\times10^{-6}).

A default-scale `ds=0.01` run is now included to audit the canonical path more finely. The report records representative-radius monotonicity, first sample below the octahedral radius, and anchor-separation/collapse diagnostics so that a coarse step cannot silently skip the singular endpoint again. The ds=0.01 result is pending CI.

**Interpretation:** the ds=0.03 finite sampled path is numerically orientation-feasible under this constrained graph-Dirichlet rule. This is not a proof of a continuous-time immersion between samples, global injectivity, absence of nonlocal collisions, or physical elasticity.


## Default-step result

The `ds=0.01` run (workflow run `47379820904`) generated 75 samples and returned a feasible constrained extension at all 75 samples:

- No multi-start fallback was required.
- The representative radius is monotone nonincreasing from 1 to 0.71298178 and does not cross below the octahedral radius (1/\sqrt{2}\approx0.70710678).
- The terminal minimum anchor separation is 0.02340633, below the configured collapse cutoff 0.03; the singular collapse itself is not sampled.
- The minimum oriented-volume ratio is (9.98468\times10^{-6}) at frame 73.
- SLSQP reports warnings at frames 60 and 73, but the returned iterates satisfy the 168 inequalities within the declared (2\times10^{-7}) tolerance.

The `ds=0.03` path is consistent: 26/26 samples feasible, monotone radius, and terminal anchor separation 0.00486180. The `ds=0.06` path is too coarse: it misses the first collapse, its radius becomes non-monotone, and it continues onto a post-collapse branch. The ds=0.06 frame-20/frame-31 obstruction is therefore withdrawn as a statement about the canonical Jitterbug segment.

**Supported conclusion:** the constrained graph-Dirichlet rule yields a numerically orientation-feasible 63-vertex extension on every one of the 75 default-step samples from the cuboctahedron to the pre-collapse cutoff near the octahedron. It does not prove a continuous-time immersion between samples, global injectivity, absence of nonlocal collisions, or physical elasticity.
