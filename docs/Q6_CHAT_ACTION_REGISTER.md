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
| #619–#620 | Anisotropic 3+3 log-scale, Cartan torsion distinct from B2, stochastic metallic/supergolden ensemble | **Both merged**; preserve anisotropy; do not isotropically average or conflate Cartan torsion with homological boundary |
| #431 / #435 | The original review concern was resolved by #435: `Pi_AT` is the bit-flip of the last three coordinates, so it commutes with every prefix conditional expectation; the nonzero (2.828427, 4.0) values belong to the separate synthetic coordinate-swap control | **#435 merged**; do not reopen the obsolete swap hypothesis as a property of stored `Pi_AT` |
| #398–#400 | **Open GitHub issues**: Vesica phase ↔ eight-panel Jitterbug frame map (#398); complete mixed-frame/Ehresmann law for `A_a{}^m` (#399); full Cartan torsion and proposed `T B_perp` variational term (#400) | Original issue requirements recovered and linked in #632; panel-frame subtask now merged in #635; phase map, constitutive `A`, and action/variation remain open |
| #401 / #411 | **Open GitHub issue #401**: construct and certify a dynamic 64-TG/FCC-D3 immersion into the standard Jitterbug; #411 is the separate eight-coil inductive coupling model | #411 merged; #635 supplies the eight-panel target frame field; the 64-TG incidence map, finite constrained continuation and rank/degeneracy audit remain open |
| #585 | Discrete Cartan/SE(3), ten-family bridge, spacetime tetrads, Tesla fields, QHD, Maxwell and quaternionic transport | **Merged**; follow-up audit still needed for discrete covariant derivative, nonabelian Bianchi on 3-cubes, refinement limit, Lorentzian 4D lift and RGS/PSU dynamics |
| #213–#214 | Möbius–Q6 and SU(2) transport; 2I–Q6–Clifford distinction | Pin lift/intertwiner and cocycle verification remain separate open work |

## 4. Explicit non-goals

- Hodge decomposition is not itself a fraud proof.
- Green–Kubo memory on transaction flows is not physical viscosity.
- EDMD held-out residuals are empirical proxies, not automatically formal ResDMD certificates.
- De Aquino's formula is treated as a sourced theoretical proposal, not an established physical law.
- No anomaly score changes transaction, block, signature, geometry or consensus validity.
- A clean statistical profile cannot override deterministic rejection; a dynamic anomaly cannot by itself prove a cryptographic violation.


## 6. Verified GitHub status refresh (30 November 2026)

- PR #631 is **merged**; merge commit `79c1a8dddeacd67e4ddb9cee2d5df2b4b5084991`. Its latest head `bf4783fedacc0a729108a179766218be3623e33e` passed GitHub Actions run `46443329877`: **23 tests passed in 0.41 s**.
- The preceding Actions run `46443217502` exposed the default-pseudoinverse Hodge residual; the merged branch uses explicit-rank SVD projectors and the subsequent run passed.
- PR #435 (Pi_AT decode correction), #411 (eight-coil Jitterbug coupling), #585 (Anti-Twin spacetime bridge), #619, #620 and #635 (eight-panel Jitterbug frame field) are all **merged**.
- PR #629 remains a research specification, not a physical GK implementation. The #631 ledger-memory feature is explicitly not a viscosity estimator.
- #398, #399, #400 and #401 are actual **open GitHub issues**, not PRs. Their full acceptance criteria are recorded in those issue bodies and cross-linked from #632. PR #635 closes only the panel-frame extraction subtask; it does not close #398 or #401.


## 7. GitHub follow-up tracker

Open issue [#632 — Recovered actions: Q6 geometric raccordo, Jitterbug deformation and spacetime bridge follow-ups](https://github.com/fabianleonaressi95/theorem/issues/632) now tracks the unresolved work from prior conversations. It explicitly separates completed PRs (#435, #411, #585, #619, #620, #631) from unfinished reconstruction/implementation tasks (#398–#401 conversation work items, #585 follow-up mathematics, #628 logical representatives, #214 Clifford/Pin lift, and physical GK implementation under #629).


## 8. Jitterbug frame-field follow-up (30 November 2026)

- PR #635 is **merged** (merge commit `5e0456262dc512738d20c27b5299b2070fe8e226`).
- Added `audits/jitterbug_panel_frames.py`, `tests/test_jitterbug_panel_frames.py`, `research/JITTERBUG_EIGHT_PANEL_FRAME_FIELD_2026-11-30.md`, and `.github/workflows/jitterbug-panel-frames.yml`.
- GitHub Actions run [#46446618497](https://github.com/fabianleonaressi95/theorem/actions/runs/46446618497) passed all 4 tests under NumPy 2.5.5.
- Audited counts: 12 joints, 24 struts, 8 panels, 24 panel-vertex incidences; each of the 12 vertices is incident to two panels.
- Maximum residuals on the sampled pseudo-arclength path: frame orthogonality (5.39\times10^{-16}), determinant error (4.44\times10^{-16}), panel edge-length error (1.11\times10^{-16}).
- This is a finite panel-frame reconstruction. The Vesica phase-to-panel map (#398), mixed-frame constitutive law (#399), full Cartan action (#400), and 64-TG immersion (#401) remain open.
