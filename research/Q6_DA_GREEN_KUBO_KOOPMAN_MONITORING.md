# Q6–DA–GK–Koopman: nonlinear-response observables and dynamical integrity monitoring

**Classification:** research specification plus reference implementation. Experimental scaffold; not a validated attack detector, physical law, viscosity estimator for ledger data, or block-validity gate.

**Parents:** docs/Q6_LATTICE_LEVEL1_LEVEL2_SPEC.md (merged PR #627) and research/Q6_GREEN_KUBO_VISCOUS_PROTOCOL_LEVEL3.md (open PR #629).

## 1. Scope and epistemic separation

This work tests whether a pentagonal nonlinear-response feature motivated by the De Aquino formula adds out-of-sample information to Q6/Hodge, Green–Kubo-style memory and Koopman monitoring.

Keep three outcomes distinct:
1. **Anomaly detection:** deviation from a time-blocked normal baseline.
2. **Attack attribution:** evidence matching a specified adversarial mechanism, tested against legitimate nonstationary load.
3. **Violation proof:** deterministic failure of signature, commitment, state-transition or protocol invariants.

Only item 3 establishes a protocol violation. A statistical alert never changes block acceptance and never substitutes for ML-DSA verification, state validation or consensus safety.

## 2. De Aquino feature: explicit hypothesis, not established physics

The proposed response in De Aquino's formulation is

\[
\chi=\frac{m_g}{m_{i0}}=
1-2\left[\sqrt{1+\left(\frac{\Delta p}{m_{i0}c}\right)^2}-1\right]
=3-2\sqrt{1+\xi_{\rm DA}^2},\qquad
\xi_{\rm DA}=\frac{\Delta p}{m_{i0}c}.
\]

Here \(m_{i0}\) is the rest inertial mass in the source formulation. This is De Aquino's theoretical proposal, not an established gravitational law.

Its algebraic zero is at \(|\xi|=\sqrt5/2\). This is a property of the proposed expression, not an experimentally established threshold or a blockchain attack threshold.

For Q6/pentagonal experiments, supply an independently audited positive-semidefinite Gram matrix G5 and state/projection vector q_t:

\[
\xi_{5,t}=\sqrt{q_t^TG_5q_t},\qquad F_{5,t}=F_{\rm DA}(\xi_{5,t}).
\]

Do not identify xi_5 with Delta-p/(m_i0 c) until the embedding, units, normalization and measurement map are derived and independently validated. The code accepts G5 and q explicitly; it does not invent the pentagonal embedding or infer it from 192 transaction flows. Stochastic model noise is denoted epsilon_t, not xi_t.

The key test is incremental predictive value: compare held-out models with and without (xi_5,F_5,Delta F_5,dot xi_5), controlling for base Q6 features. If the De Aquino-derived block does not improve calibrated prediction/detection, its added value is unsupported.

## 3. Q6 state and corrected Hodge semantics

The canonical 2-skeleton has 64 vertices, 192 edges and 240 square faces; rank(B1)=63, rank(B2)=129 and Betti=(1,0,111).

For all 240 faces, the degree-one harmonic space is zero:

\[
192=63\;(\mathrm{exact})+129\;(\mathrm{coexact})+0\;(\mathrm{harmonic}).
\]

Therefore a harmonic 1-cochain residual cannot flag an anomaly on the full Q6 2-skeleton: it vanishes for every input flow (up to numerical tolerance). A nonzero harmonic component can arise only after changing the admitted 2-cell complex, e.g. a declared semantic face mask or punctured/relative complex. The mask and provenance must be recorded.

The decomposition itself reconstructs any input, including manipulated flows. Anomaly semantics must instead compare declared invariants, component energies, divergences, face circulation or temporal behavior against a baseline. No decomposition residual is intrinsically a fraud proof.

The compact snapshot has f_t in R^192, five Hodge scalars, c_t=B2^T f_t in R^240, 27 anisotropic summaries (six directional net flows, six directional energies, 15 plane circulation energies), and g_t=vec(K_t) in R^36 from a strictly causal history. Total: 500 coordinates. Some blocks are linearly dependent on f_t; they are interpretable redundant observables, not new independent information. EDMD uses a compact selected nonlinear dictionary and regularization. Performance claims require VAR, PCA, CUSUM and robust-threshold baselines.

The reference builder fixes a deterministic vertex-lexicographic, then axis ordering. Encoders must use it or explicitly permute the cochain.

## 4. Green–Kubo-style memory for ledger streams

For six directional flow channels S_t, estimate a causal rolling cross-covariance and trapezoidal cumulative integral:

\[
\widehat C_{AB}(\ell)=\frac{1}{n-\ell}\sum_{j=\ell}^{n-1}
(S_{j,A}-\bar S_A)(S_{j-\ell,B}-\bar S_B),
\]

\[
K_{AB}(T)=\Delta t\left[\frac12\widehat C(0)+
\sum_{\ell=1}^{L-1}\widehat C(\ell)+\frac12\widehat C(L)\right].
\]

For ledger streams this is a memory/correlation descriptor, **not viscosity**. Physical equilibrium Green–Kubo requires the appropriate microscopic stress flux and justified thermodynamic, stationarity, conservation, detailed-balance and linear-response assumptions (see PR #629). Use only history ending at the current time. Quantify uncertainty with independent runs/block bootstrap, predeclare a plateau rule and test cutoff sensitivity. Do not impose symmetry without a justified reversibility/Onsager argument.

## 5. Controlled Koopman/EDMD and spectral residual limits

For driven observations z_{t+1}=F(z_t,a_t)+epsilon_t, fit

\[
\Phi(z_{t+1})\approx K\Phi(z_t)+B\psi(a_t).
\]

The causal arrival residual is

\[
e_t^{\rm pred}=\Phi(\tilde z_t)-K\Phi(\tilde z_{t-1})-B\psi(a_{t-1}).
\]

Inputs must be aligned and fitted jointly; otherwise legitimate congestion may appear anomalous.

The code supplies a compact dictionary (bias, linear channels, selected squares and signed log features), baseline-only scaling, ridge EDMD and a chronological held-out split. Its held-out modal residual is an **empirical finite-data spectral residual proxy**, not a full operator-theoretic ResDMD quadrature certificate. Formal ResDMD needs a specified sampling measure/quadrature and residual norm; EDMD eigenvectors alone do not certify true Koopman eigenfunctions.

Calibrate tau_res only on held-out attack-free baseline blocks, never training residuals. Use an upper empirical quantile and report block-bootstrap confidence intervals across independent baseline runs and operating regimes. The code exposes the quantile threshold; bootstrap confidence intervals and multi-regime calibration remain experiment-harness work. The minimum sample guard is not a statistical sufficiency claim.

## 6. Separate alarm channels

Log each channel and provenance separately:
- A_Hodge: baseline-normalized deviation of declared Hodge/component energies and conservation diagnostics. On full Q6, harmonic energy is not discriminating.
- A_GK: deviation of causal memory/correlation features with uncertainty and plateau diagnostics.
- A_Koopman: prediction residual, weighted excess empirical spectral residual above tau_res, and drift of validated modes.

Do not compress these into a normative scalar until weights are calibrated on held-out attack scenarios. Always retain component alarms. A statistical alert never accepts or rejects a block.

## 7. Required experiments and falsification gates

**E0 — algebra:** verify B1B2=0, ranks 63/129, full-face zero harmonic sector, masked-face nonzero harmonic fixture, feature dimension 500, causal memory, and De Aquino map (F(0)=1, monotone for xi>=0, zero at sqrt(5)/2).

**E1 — incremental De Aquino value:** compare A) Q6/Hodge, B) A plus xi_5/F_5, C) B plus memory, D) C plus Koopman. Use chronological train/validation/test splits and matched model capacity. Report calibration, AUROC/AUPRC, false alerts/day, detection delay and confidence intervals. Include random pentagonal relabellings and matched non-DA nonlinear controls.

**E2 — baseline/adversarial:** normal traffic, legitimate bursts/congestion, upgrades, missing data and clock jitter; simulated replay, attempted double spend, censorship/delay, malformed state, equivocation and adaptive traffic shaping. Record deterministic rejection separately; do not assume each attack has a statistical signature.

**E3 — spurious modes:** compare DMD, EDMD and a formally specified ResDMD; vary dictionary size, SVD rank, ridge and window length; compare VAR/PCA/CUSUM/simple thresholds; test unseen attacks and an adaptive detector-aware adversary.

**E4 — memory plateau:** causal windows, independent baseline trajectories, block bootstrap longer than measured correlation time, cutoff sensitivity and preregistered plateau rule. If no stable plateau is supported, return “memory integral unresolved”.

**E5 — outcome separation:** publish distinct metrics for anomaly detection, attack attribution and deterministic violation proof. Statistical alerts never veto/accept blocks.

## 8. Acceptance and implementation map

- scripts/q6_dynamical_monitor.py: NumPy-only reference functions.
- tests/test_q6_dynamical_monitor.py: deterministic algebra and estimator tests.
- This document: scientific contract and falsification plan.

No cryptographic key material is consumed. No block is accepted or rejected by these scores. The implementation is a research scaffold; no operational detection performance is claimed.


## 9. Source provenance for the De Aquino map

- F. De Aquino, *Mathematical Foundations of the Relativistic Theory of Quantum Gravity*, arXiv:physics/0212033 (2002; later revisions): https://arxiv.org/abs/physics/0212033. The displayed momentum-dependent gravitational/inertial-mass relation appears as Eq. (41) in the author's manuscript.
- F. De Aquino, *Quantum Controller of Gravity* (2016 manuscript): https://frandeaquino.pro.br/Quantum%20Device.pdf, which restates the dimensionless ratio and defines Delta-p as the change in kinetic momentum.

These are primary-source records for what De Aquino proposed, not independent experimental validation or a consensus result in gravitational physics.
