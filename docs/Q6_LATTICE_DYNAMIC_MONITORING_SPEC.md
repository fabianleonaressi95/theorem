# Q6-LATTICE — Dynamic Integrity Monitoring: Green–Kubo × Koopman × Hodge

**Classification:** design specification for a *soft* anomaly-detection layer. Normative where marked; otherwise a research contract.
**Status:** draft for review. Companion to `docs/Q6_LATTICE_LEVEL1_LEVEL2_SPEC.md` (levels 1–2) and to the Green–Kubo protocol specification in PR #629 (`research/Q6_GREEN_KUBO_VISCOUS_PROTOCOL_LEVEL3.md`).
**Scope:** levels 3–4 of the architecture — dynamical observables, correlation memory, and nonlinear regime detection. This layer **observes**; it never decides validity.

## 0. What this layer is and is not

| Claim allowed | Claim forbidden |
|---|---|
| "The observable stream deviated from its learned dynamics" | "The blockchain was attacked / violated" |
| "A regime change is detected at time t with score s" | "Block b is invalid" |
| "Anomaly score correlates with injected perturbation type X" | "Absence of anomaly proves integrity" |

Three different results must never be conflated:

1. **Anomaly detection** — statistical deviation from baseline dynamics (this document).
2. **Attribution** — assigning the anomaly to a cause (requires separate evidence).
3. **Violation proof** — cryptographic/structural invalidity (levels 1–2 + consensus; out of scope here).

A cryptographically clean attack that produces statistically normal dynamics will — correctly — escape this layer. The layer is a tripwire, not a proof system.

## 1. Observable vector (normative construction)

For each time window t, from the level-1 flow f_t ∈ ℝ¹⁹² and its diagnostics:

```
z_t = ( f_t ; d_t ; c_t ; h_t ; g_t )
```

| Block | Content | Source |
|---|---|---|
| f_t | raw edge-cochain flow on Q6 (192 dims) | level-1 encoder E |
| d_t | Hodge components: exact / coexact / harmonic norms and projections | Δ₁ decomposition |
| c_t | face-channel distribution over the 240 squares | B₂ boundary data |
| h_t | anisotropic base/fibre observables | PRISM/Cartan channel (level 4, optional) |
| g_t | Green–Kubo correlation integrals K_AB(T) | PR #629 protocol |

Rules:

- Components are **never isotropically averaged** before analysis; anisotropy is signal.
- Every observable carries its encoder version and window definition; results are only comparable within the same version.
- z_t is a *measurement stream*, not ground truth about validity.

## 2. Sensor A — Green–Kubo correlation memory

Following the protocol fixed in PR #629:

```
C_AB(τ) = ⟨ δS_A(t+τ) δS_B(t) ⟩
K_AB(T) = ∫_0^T C_AB(τ) dτ
```

For a driven, discrete, non-stationary ledger, K_AB is an **indicator of memory and correlation structure**, not a physical viscosity. Required analysis:

- relaxation-time spectra of each channel block;
- cross-channel correlation breaking (especially base↔fibre);
- plateau/convergence diagnostics for the cumulative integral (the literature is explicit that GK integrals can fail to converge — report uncertainty, do not silently truncate).

## 3. Sensor B — Koopman regime detection

Dynamics model:

```
z_{t+1} = F(z_t, a_t) + ξ_t      a_t = exogenous inputs (volume, fees, congestion)
(K φ)(z_t) = φ(F(z_t, a_t))
```

Procedure (normative minimum):

1. Build observable dictionary Φ (polynomial + delay coordinates over z_t and a_t).
2. Fit approximate Koopman operator K_op on a rolling baseline window.
3. Prediction residual: r_t = Φ(z_{t+1}) − K_op Φ(z_t).
4. Spectral audit: track eigenvalue drift of K_op; flag spurious DMD/EDMD eigenvalues — prefer residual-validated variants (ResDMD) where available.

The signal of interest is **change in the operator**, not change in the state: new modes, shifted relaxation rates, altered cross-channel coupling.

## 4. Sensor C — Hodge residuals (already specified at level 1/3 boundary)

Per-window Hodge decomposition residuals and energy components, reported separately per channel — as anomaly *features*, never as validity bits (consistent with the level 1+2 spec §1.5).

## 5. Alarm composition

Until calibration data exists, the three sensors are reported **separately**:

```
A_t = ( A_t^GK , A_t^Koopman , A_t^Hodge )      # vector, not scalar
```

A scalar fusion A_t = w_G A^GK + w_K A^Koop + w_H A^Hodge is permitted only after weights are fitted on labeled baseline/attack corpora with documented false-positive/false-negative rates. Arbitrary weights are forbidden.

## 6. Evaluation protocol (required before any claim)

| Stage | Content |
|---|---|
| Baseline | regular, congested, and non-stationary traffic |
| Perturbations | burst, replay, simulated double-spend, selective censoring, incoherent state transitions |
| Sensors | GK correlation matrices; DMD/EDMD/ResDMD with spectral residuals; Hodge decomposition without isotropic averaging |
| Ablation | each sensor alone vs. combined vector |
| Metrics | false positives, false negatives, time-to-detection, robustness to load variation |
| Generalization | attacks **not** present in training — regime-change detection vs. memorized signatures |

A sensor that only recognizes injected attack types has not demonstrated anomaly detection; it has demonstrated a lookup table.

## 7. Interface contract

| ID | Interface | Acceptance |
|---|---|---|
| D-1 | `observable_stream(events) -> {z_t}` | deterministic; versioned; per §1 |
| D-2 | `green_kubo(z_stream, T)` -> {C_AB, K_AB, relaxation spectra} | per PR #629 protocol; uncertainty reported |
| D-3 | `koopman_scan(z_stream, window)` -> {eigen drift, residuals r_t, regime flags} | ResDMD or equivalent residual validation |
| D-4 | `monitor_report(t)` -> {A^GK, A^Koop, A^Hodge, provenance} | never emits a validity verdict |
| D-5 | `evaluate(corpus)` -> confusion metrics per §6 | reproducible; includes unseen-attack split |

## 8. Non-goals

- No claim that dynamic anomalies prove attacks, and no claim that clean dynamics prove safety.
- No replacement of levels 1–2 validity checks or of consensus.
- No scalar "security score" before the §6 evaluation exists.
- No physical interpretation of K_AB as viscosity on ledger data.

## 9. Open items

1. Real transaction-window encoder feeding z_t (depends on level-1 spec open item 1).
2. Choice of observable dictionary Φ and baseline window length.
3. Whether h_t (Cartan/PRISM channel) enters v1 or is deferred to level 4.
4. Corpus of labeled perturbations and the unseen-attack holdout protocol.
