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

## What this does and does not show

- Does: the scaffold pipeline runs end-to-end on real GazeBaseVR
  data with the #1432 split; learned restrictions produce a usable
  joint posterior; coherence and gate diagnostics behave as
  designed.
- Does not: validate Q6 physiologically; establish that sheaf
  structure (vs plain continuous features) drives the gain; calibrate
  probabilities; cover all 407 participants or VID/TEX tasks.

## Next controls (pre-registered order)

1. State-only M4 ablation (isolate architecture vs features).
2. Factored vs joint restriction heads (49-sector ablation analogue).
3. Calibrated heads (softmax-CE or Platt) to make log-loss comparable.
4. Learned edge transports — explicitly gated on beating #1430's
   negative result honestly.
5. Full-corpus run (407 participants) once the ensemble result is
   understood.
