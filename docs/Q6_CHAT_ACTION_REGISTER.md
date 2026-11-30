# Q6 monitoring implementation and regression register

**Parent:** PR #631, branch `research/q6-da-gk-koopman-monitoring-v01`.
**Specification dependencies:** #627 (Levels 1+2), #628 (logical sectors), #629 (physical Green–Kubo protocol), #630 (dynamic monitoring), #625 (independent geometry certificate).
**Status:** implementation and tests are research tooling. No detector-performance, physical-viscosity, cryptographic-security, or block-validity claim follows from unit tests.

## 1. Newly executable validation layer

`scripts/q6_monitoring_validation.py` and `tests/test_q6_monitoring_validation.py` implement:

1. Moving-block bootstrap quantile and 95% percentile interval for `tau_res`.
2. Explicit separation of spectral excess threshold `tau_res` (numerator/sparsity) from `sigma_min` (robust scale floor).
3. Joint `(tau_res, sigma_min)` validation sweep with tau quantiles derived from training-normal residuals; no final-test argument exists in the calibration API.
4. Koopman aggregation with nonnegative weights summing to one, per-channel contributions, attribution shares, and optional bounded transform.
5. Latched confirmation semantics, FPR by stat/load/shift, FAR per 1000 normal windows, event TTD, missed detections and lead time.
6. Matched Hodge/GK/Koopman comparison and relative alert-time deltas.
7. Candidate GK plateau windows using range and normalized-slope diagnostics.

### Leakage contract

- Split chronological trajectories into train-normal, validation-normal/benign, validation perturbation, and final unseen test, with purge gap at least the maximum feature memory plus model window.
- Fit normalizers, load bins, feature transforms, EDMD dictionaries/scales and any shrinkage only on train-normal.
- Select `tau_res` by block bootstrap on held-out attack-free calibration blocks, not on unseen test. The threshold is frozen before test.
- Use validation benign and validation perturbations to choose the `(tau_res, sigma_min)` plateau/operating point and alarm thresholds. Freeze all choices.
- Report unseen-test FPR, FAR, detection rate, TTD and lead only once. Never feed these results back into calibration.
- The API deliberately has no test argument in `sweep_tau_sigma`; caller must keep final test data outside this stage.

### Interpretation

The block-bootstrap interval quantifies sampling uncertainty under the chosen block-resampling scheme; it is not a guarantee under arbitrary nonstationarity. The plateau helper is a candidate-window detector, not a proof of equilibrium or a physical GK plateau. For ledger event streams, GK remains a correlation/memory descriptor. Physical viscosity still requires the microscopic stress tensor, thermodynamic state, equilibrium/linear-response assumptions, and independent checks in #629.

## 2. Q6 regression contract

The existing #631 tests retain exact checks:
- 64 vertices, 192 edges, 240 square faces;
- `B1 @ B2 == 0`, ranks 63 and 129;
- full-face harmonic 1-space zero;
- masked-face complex may have nonzero harmonic residual;
- snapshot dimension 500;
- causal six-channel memory matrix;
- De Aquino response algebra and PSD pentagonal Gram validation;
- EDMD prediction residual and distinct Koopman channels.

The new validation tests add deterministic bootstrap, tau/floor separation, grid shape, channel attribution, alarm latch, FPR/FAR/TTD/misses/lead, three-sensor comparison, plateau and invalid-input regressions.

## 3. Historical action register recovered from prior conversations

This register prevents earlier user instructions from disappearing when work moves between PRs. It records status only where backed by repository or conversation evidence; open work is not silently marked complete.

| Work item | Recorded action / constraint | Status to preserve |
|---|---|---|
| #625 | Independent geometry certificate before PREPARE; no statistical-monitor bypass; deterministic geometry and consensus remain separate | Separate prerequisite; do not infer crypto/security from geometry |
| #626 | Code-based decoding/PQC research; raw Q6 edge CSS has k=0; no security claim | Docs/spec; keep distinct from monitor implementation |
| #627 | Normative Q6 Levels 1+2, ranks/Betti, PQC envelope and verification ordering | Dependency/spec |
| #628 | Distinguish edge CSS k=0, truncated-complex beta2=111, complete 3-cell filling and periodic/relative/Mobius candidates | Reconstruction of nonzero logical representatives remains open |
| #629 | GK physical protocol, six symmetric stress channels and cross-correlations, causal memory, plateau/uncertainty, Einstein–Helfand/NEMD, GK-01..GK-12 | Specification; implementation and physical validation remain separate |
| #630 | Hodge/GK/Koopman dynamic monitoring, no isotropic averaging, unseen holdout, anomaly ≠ attribution ≠ proof | Specification; implementation now added as research scaffold |
| #631 | De Aquino response hypothesis, pentagonal Gram feature, Q6/Hodge, GK-style memory and EDMD/Koopman | Existing PR; extend and test, do not duplicate |
| #619–#620 | Anisotropic 3+3 log-scale, Cartan torsion distinct from B2, stochastic metallic/supergolden ensemble | Preserve anisotropy; do not isotropically average or conflate Cartan torsion with homological boundary |
| #431 | Walsh filtration audit: resolve Pi_AT discrepancy; previously reported commutator norms at levels j=2..5 as 0, 2.828427, 4, 0, 0; reported all-zero result was inconsistent | **Do not merge until independently recomputed and corrected** |
| #398–#400 | Geometric raccordo work accepted to proceed in parallel with #431 | Recover exact branches/files before changing; do not claim completed from summary |
| #401 | Dynamic Jitterbug: 51 internal vertices/64 cells, cellwise deformation, compatibility on 240 edges, rank/continuation along trajectory | Open implementation/verification task |
| #585 | Discrete Cartan/SE(3): exact link inversion, nonabelian Bianchi on 3-cubes, affine-link convention, polariton hopping/Wilson-loop, Noether/Q-ball coupling | Pending items include covariant derivative, Bianchi verification, refinement limit, Lorentzian 4D lift and RGS/PSU dynamics |
| #213–#214 | Möbius–Q6 and SU(2) transport; 2I–Q6–Clifford distinction | Pin lift/intertwiner and cocycle verification remain separate open work |

## 4. Explicit non-goals

- Hodge decomposition is not itself a fraud proof.
- Green–Kubo memory on transaction flows is not physical viscosity.
- EDMD held-out residuals are empirical proxies, not automatically formal ResDMD certificates.
- De Aquino's formula is treated as a sourced theoretical proposal, not an established physical law.
- No anomaly score changes transaction, block, signature, geometry or consensus validity.
- A clean statistical profile cannot override deterministic rejection; a dynamic anomaly cannot by itself prove a cryptographic violation.


## 5. CI finding and numerical correction

The first integrated Actions run (run 33, commit `83c7854`) reported 22 passing tests and one failure: the full-Q6 Hodge harmonic residual was approximately 0.289 under the runner's NumPy/LAPACK stack. This was a numerical projector issue, not a change to the combinatorial Betti result.

The branch now constructs the exact/coexact orthogonal projectors from SVD bases with an explicit relative singular-value cutoff, rather than relying on default `numpy.linalg.pinv` rank heuristics. The chronological train-only EDMD scaling correction is retained. The corrected branch must be rerun in Actions before this regression is marked passed.
