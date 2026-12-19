# 53 — GazeBaseVR × Q6 Dynamic Binocular Sheaf: first real-data run (issue #1434)

**Status:** `NUMERIC` on the seeded 24-subject ensemble. **Not**
physiological validation of Q6 or of the sheaf architecture.
**Date:** 17 Dec 2026. **Code:** `scripts/audit_q6_sheaf_gazebasevr.py`
(reuses the #1432 preprocessing unchanged — same zip, same seeded
subjects, same 17/7 split, same certified encoding). **Output:**
`audits/Q6_SHEAF_GAZEBASEVR.json`.

## Result — change-only next-state prediction (7 held-out subjects)

| Model | Accuracy | Log-loss |
|---|---|---|
| marginal product M1 | 0.287 | 1.608 |
| gated Markov M3 (states only) | 0.517 | 0.905 |
| **dynamic sheaf M4** | **0.577** | 3.71 (uncalibrated) |

M4 beats the gated-Markov state-only baseline by ~6 accuracy points
(bootstrap CI 0.516–0.647 vs 0.430–0.615 — overlapping but separated
means, n=7 subjects). Log-loss is not comparable: ridge heads emit
least-squares scores through softmax, not calibrated probabilities —
documented caveat, same as the synthetic run.

## Diagnostics

- **Coherence**: mean JS-divergence between per-eye posteriors
  2.6e-5 on real pairings vs 9.0e-5 on shuffled pairings (~3.5×) —
  the learned restriction maps do separate compatible from
  incompatible observations, but the absolute scale is small.
- **Gate**: MSE vs change indicator 0.158 — the temporal gate carries
  real but modest regime information.
- **Sheaf energy** of the joint posterior: 0.0085.

## The confound that must be stated

M4 sees continuous `(h,v)` deviations per eye, previous-sample
features, and the current-state one-hot; M3 sees states only. The
accuracy gap therefore conflates **feature richness** with
**architecture**. The correct attribution requires the state-only M4
ablation (restriction heads on one-hot state input, no continuous
channels) — queued as the next control. Until then the honest
sentence is: *a learned-restriction ridge model on continuous
binocular features outperforms the state-only gated Markov on
change-gated accuracy on this ensemble* — a NUMERIC finding about
feature information content, not yet evidence that the sheaf
structure itself adds predictive power.

## Controls executed (17 Dec 2026, same split, same data)

Reviewer comment on PR #1436 correctly noted that two restriction
heads + JS divergence is **not** a sheaf Laplacian
(`L_F = δ_F* δ_F` needs stalks, incidence restriction maps and a
sheaf coboundary). Controls 1–3 of the pre-registered sequence are
now done; control 4 (true sheaf transports) remains future work.

### Control 1 — state-only ablation (decisive)

| Model | Change-only acc | log-loss |
|---|---|---|
| M3 gated Markov (states) | 0.517 | 0.905 |
| M4 continuous features | 0.577 | 3.71 |
| **M4s state-only** (one-hot zones, same architecture) | **0.517** | 3.72 |

**M4s ≡ M3 to three decimals.** The entire accuracy gain of M4 comes
from the continuous `(h,v)` features — *not* from the
product-of-experts architecture. The architecture itself adds
nothing over a state-only gated Markov on this ensemble.

### Control 2 — sector breakdown (pooled change transitions)

| Sector | n | M3 | M4 | M4s |
|---|---|---|---|---|
| 1 | 34,388 | 0.513 | 0.534 | 0.513 |
| 7_L | 29,766 | 0.598 | 0.598 | 0.598 |
| 7_R | 32,825 | 0.465 | 0.464 | 0.465 |
| **49** | 30,368 | **0.382** | **0.647** | 0.382 |

The continuous-feature gain is concentrated almost entirely in the
**49 mixed sector** (+26.5 points): within-zone continuous position
is exactly the information the discrete state discards. In the
single-eye sectors M4 ≈ M3.

### Control 3 — calibration

| Head | acc | log-loss |
|---|---|---|
| M4 ridge (raw) | 0.577 | 3.71 |
| M4 + temperature (T=0.087) | 0.577 | 1.07 |
| **M4 softmax-CE** | **0.639** | **0.890** |

The calibrated CE head beats M3 on **both** metrics (0.639 vs 0.517;
0.890 vs 0.905) — the first model here to do so. Honest framing:
this is a *linear* multinomial head on continuous binocular features;
the sheaf-specific contribution is still unproven.

### Control 4 — authentic sheaf vs product-of-experts (same info)

True sheaf machinery (`L_F = δ_F^T δ_F`, 128×128, stalks R² on the 64
Q6 vertices; cochain = disparity transported to per-state frames;
learned diagonal restrictions fit on **fit rows only** — the PR #1430
object; val rows used exclusively for temperature). M5 = base CE
head + 2 sheaf-filtered coords; identical split/features/protocol.

| Model | Change-only acc | log-loss |
|---|---|---|
| base CE (no sheaf terms) | 0.627 | 0.850 |
| + graph Laplacian filter | 0.653 | 0.840 |
| + spherical LC sheaf | 0.653 | 0.840 |
| + learned sheaf (384 gains) | 0.666 | 0.833 |
| **+ direction-shared sheaf (12 params)** | **0.664** | **0.834** |

- **Paired per-subject diffs vs base (n = 7 held-out subjects, NOT
  24 independent observations):** learned **+0.039, CI95
  [+0.024, +0.054]**; direction-shared **+0.037, CI95
  [+0.023, +0.052]** — both exclude zero. The 12-parameter shared
  variant retains ~94% of the gain: the sheaf signal is carried by
  direction-level structure, not per-edge idiosyncrasy.
- graph ≡ spherical to 10 decimals: the spherical LC transports are
  near-identity on this ensemble (state frames too similar) — the
  geometry exists but is degenerate here.
- LOCO sector ablation (learned-sheaf features, accuracy only):
  drop largest when sector **1** removed (0.480), smallest for **49**
  (0.523) — sector 1 carries the most predictable mass; 49 remains
  the hardest, consistent with control 2.

This is still `NUMERIC` on 24 subjects — but it is the first
controlled evidence that sheaf-structured features add predictive
information *beyond* identical raw inputs.

**Correction (audit):** the "24-subject" ensemble contains **22
distinct participants** — `subject_key = round+subject` splits the
85 multi-round participants into separate keys; the seeded draw
happened to place both round-collisions inside the train split, so
no participant leaks into test, but n is 22, not 24. The
full-corpus driver therefore splits by participant id (407 unique,
verified against `participant_details.xlsx`).

### Phase C — sheaf curvature and Bochner–Weitzenböck (in progress)

`src/q6_sheaf_weitzenbock.py` separates two objects that must not
be conflated:

- **Connection curvature (holonomy).** For invertible edge
  restrictions, `T_{u→v} = B_e^{-1} A_e`; the learned diagonal
  gains give positive-diagonal (non-orthogonal) transports — a
  sheaf/gauge transport, not a metric connection. Holonomy around
  each of the 240 Q6 squares is the ordered product; deviation
  from `I` is reported as `NUMERIC`.
- **Operator decomposition.** `block_bochner_weitzenboeck` splits
  `L_F = B + F` *exactly* (reconstruction error ~0 —
  `EXACT_CERTIFICATE` for the identity). Interpreting `B` as the
  connection/Bochner part and `F` as the block-diagonal
  Forman/curvature part is `OPEN` — the algebraic split is proved,
  the geometric reading is not.

Controlled ablations of M5 (identical rows/features/protocol, zero
new parameters — the filters derive from the same `L_F`):

| Variant | Filter | Role |
|---|---|---|
| `learned_bochner` | `I − τB` | M6: connection part only |
| `learned` (= M5) | `I − τ(B+F)` | M7: connection + curvature |
| `learned_forman` | `I − τF` | curvature-block diagnostic |

Numbers pending the full-corpus run; the 24-subject JSON will be
regenerated with the same script.

### Full-corpus results (407 participants, n = 122 held-out)

`audits/Q6_SHEAF_GAZEBASEVR_FULL.json` — participant-level split
(285 train / 122 test), streaming driver, identical model
protocols. ~2.85M pooled change-transition rows in the sector
breakdown.

| Model | Change-only acc | log-loss |
|---|---|---|
| marginal | 0.284 | 1.654 |
| gated Markov M3 | 0.521 | 0.941 |
| M4 ridge | 0.553 | 3.712 |
| M4s state-only | 0.521 | 3.726 |
| M4 softmax-CE | 0.637 | 0.921 |
| base CE (val-cal) | 0.636 | 0.893 |
| + graph sheaf | 0.657 | 0.884 |
| + spherical sheaf | 0.657 | 0.884 |
| + learned sheaf | 0.664 | 0.881 |
| + direction-shared | 0.667 | 0.879 |
| **+ Bochner/connection (M6)** | **0.658** | **0.884** |
| **+ Forman/curvature block** | **0.679** | **0.873** |

**Paired per-subject diffs vs base CE (n = 122, all CIs exclude 0):**
learned **+0.028** [+0.025, +0.031]; shared **+0.031** [+0.028,
+0.034]; Bochner **+0.022** [+0.020, +0.025]; **Forman +0.043**
[+0.039, +0.047] — the block-diagonal "curvature" part alone
outperforms the full `L_F`. Honest caveat: F is *indefinite*
(λ ∈ [−2.96, +6.52], 29 negative eigenvalues), so the filter
`I−τF` is a feature map, not a diffusion; and F being
block-diagonal means this gain may be local per-state information
rather than relational — the sheaf-geometry interpretation stays
`OPEN`.

**Per-task (VRG/PUR/RAN, n = 122 each):** ordering identical on all
three tasks — M5_shared > M5_learned > base CE > M4ce > M3. PUR is
easiest (base 0.686 → M5 0.716), VRG hardest (0.590 → 0.625), RAN
middle (0.603 → 0.633). Sheaf gain replicates across tasks
(+0.028 to +0.034 paired) — no task hides the effect.

**Sector breakdown (full data):** unlike the 24-ensemble, M4 > M3
now in *all four* sectors (sector 1: 0.550 vs 0.494) — the
sector-49 concentration was a small-sample artifact; continuous
features help everywhere, most in 49 (0.647 vs 0.382 at n=24;
0.532 vs 0.482 at full scale — the gap narrows with data).

**Weitzenböck diagnostics (NUMERIC):** `L_F = B + F` reconstruction
error = 0.0 (`EXACT_CERTIFICATE` for the identity). B is PSD
(λ_min ≈ 0). Learned transports are far from isometric
(scale 2.06 ± 0.71); mean square-holonomy deviation 0.97, max 8.4 —
substantial gauge curvature, consistent with F carrying signal.
Spherical transports remain near-degenerate (graph ≡ spherical).

**Status:** `NUMERIC` on the full corpus — sheaf-structured
features add +2.8 to +4.3 accuracy points over identical-input
baselines (paired per-subject means, CIs exclude zero), robust
across tasks. Still not physiological validation; the Forman-block
result in particular needs the geometric interpretation settled
before any curvature claim.

## What this does and does not show

- Does: the scaffold pipeline runs end-to-end on real GazeBaseVR
  data with the #1432 split; learned restrictions produce a usable
  joint posterior; coherence and gate diagnostics behave as
  designed.
- Does not: validate Q6 physiologically; establish that sheaf
  structure (vs plain continuous features) drives the gain; calibrate
  probabilities; cover all 407 participants or VID/TEX tasks.

## Next controls (pre-registered order)

1. ~~State-only M4 ablation~~ — **done**: architecture adds nothing
   beyond state-only; continuous features carry the gain.
2. ~~49-sector breakdown~~ — **done**: gain concentrated in sector 49.
3. ~~Calibration~~ — **done**: softmax-CE head beats M3 on acc AND
   log-loss; temperature scaling partial.
4. ~~Authentic sheaf~~ — **done** (control 4, PR #1438): learned
   sheaf `L_F = δ_F^Tδ_F` beats base CE by +0.039 paired (CI
   excludes 0) on identical inputs; direction-shared (12-param)
   variant retains the gain (+0.037); graph ≡ spherical (degenerate
   transports); LOCO shows sector 1 dominates predictable mass,
   49 hardest. Restrictions and CE weights fit on fit rows only;
   temperature on validation only; paired unit = 7 held-out subjects.
5. Full-corpus run (407 participants) — **next**, with the same
   protocol; then per-subject paired stats at scale.
5. ~~Full-corpus run~~ — **done**: 407 participants, participant-level
   split, per-task metrics, paired diffs, M6/M7 ablations, Weitzenböck
   diagnostics. Open: geometric interpretation of the Forman block;
   non-orthogonal transports; presentation material update.
