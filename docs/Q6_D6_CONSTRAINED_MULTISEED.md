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
