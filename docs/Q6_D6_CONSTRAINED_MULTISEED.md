# Q6–D6: five-seed benchmark with direction-shared binocular restrictions

**Status:** numeric synthetic benchmark. No physiological or human-subject validation.

## Question

The previous edgewise fit used up to 384 scalar gains (two stalk coordinates on each of 192 edges) and performed worse than the orthogonal spherical sheaf on one synthetic split. This experiment asks whether a lower-capacity, structured fit is more stable.

## Constrained parameterization

Q6 has six coordinate directions, with 32 edges per direction. All edges in direction (k) share the same two-coordinate diagonal restriction pair:

\[
A_e=\operatorname{diag}(1+t_{k,1},1+t_{k,2}),\qquad
B_e=\operatorname{diag}(1-t_{k,1},1-t_{k,2}).
\]

This reduces the free parameters from 384 to 12. Gains are constrained by (|t_{k,j}|\le0.20), hence remain positive. The fit minimizes the aggregate training-only edge inconsistency with ridge shrinkage. Regularization is selected from `[0.05, 0.2, 0.5, 1.0, 2.0]` using validation log-RMSE only.

The Laplacian is assembled as (L=\delta^\mathsf T\delta), so positive semidefiniteness follows from the construction.

## Multi-seed protocol

Five independent synthetic-noise seeds are evaluated: 20261215–20261219. Each uses 2,025 stimuli, 100 noisy binocular observations per stimulus, and an independently permuted 70/15/15 stimulus split. For every seed, training-only state frames and restrictions are fitted; validation chooses regularization and ridge readout; test data are held out until final scoring.

Comparators:
1. ordinary graph diffusion;
2. orthogonal spherical sheaf diffusion;
3. previous edgewise learned sheaf (384 gains);
4. direction-shared constrained sheaf (12 gains).

Paired differences in mean absolute relative depth error are summarized with a hierarchical bootstrap: resample the five seeds, then held-out stimuli within each selected seed.

## Interpretation

Positive (Delta=E_{shared}-E_{reference}) means the constrained model has higher test error; negative means lower error. The report includes per-seed metrics, validation-selected regularization, PSD and Bochner–Forman checks, and aggregate bootstrap intervals.

The bootstrap quantifies variability across these synthetic datasets and stimuli; it does not substitute for independent human participants. No claim about eye physiology, neural mechanisms, or the biological meaning of the 49 mixed Q6 states is made.

## Epistemic status

| Claim | Status |
|---|---|
| 12-parameter restriction model and positive gains | PROVED by parameterization |
| Training-only fitting and validation-only selection | EXACT_PROTOCOL_CHECK |
| (L=\delta^\mathsf T\delta\succeq0) | PROVED by construction |
| Five-seed predictive comparison | NUMERIC |
| Generalization to human binocular vision | OPEN |

## CI result: five independent synthetic seeds

**Verdict:** `NUMERIC`. The 12-parameter direction-shared model reduces error relative to the 384-parameter edgewise model, but it does not beat either fixed reference.

Mean test errors across five seeds:

| Model | Mean relative depth error | Median relative depth error | Test log-RMSE |
|---|---:|---:|---:|
| Ordinary graph | 11.9240% | 8.3363% | 0.169057 |
| Orthogonal spherical sheaf | 11.9246% | 8.3381% | 0.169053 |
| Edgewise learned (384 parameters) | 12.1803% | 8.7142% | 0.170564 |
| Direction-shared learned (12 parameters) | 11.9788% | 8.3860% | 0.169368 |

Hierarchical paired bootstrap (4,000 replicates; resample seeds, then held-out stimuli):

| Difference: shared minus reference | Mean difference | 95% interval |
|---|---:|---:|
| vs. edgewise learned | −0.2014 percentage points | [−0.3312, −0.0978] pp |
| vs. ordinary graph | +0.0548 percentage points | [+0.0319, +0.0802] pp |
| vs. spherical sheaf | +0.0543 percentage points | [+0.0307, +0.0801] pp |

Thus the constrained parameterization is a reproducible improvement over the over-flexible edgewise fit, but the small difference still favours the ordinary graph and orthogonal spherical sheaf. It is not evidence that learning non-orthogonal maps improves binocular reconstruction.

Validation selected regularization values `[2.0, 0.05, 0.05, 2.0, 0.05]` across the five seeds. The variation itself is worth monitoring; it suggests that the best shrinkage is not stable across these synthetic noise realizations.

The Q6 decomposition remains `64=1+7+7+49`. All 64 Forman blocks are nonzero in the constrained operator; this remains an algebraic operator profile, not a measure of ocular curvature. Human eye-tracking, neural data, and physiological validation were not used.

Full per-seed report: `audits/Q6_D6_CONSTRAINED_MULTISEED.json`.
