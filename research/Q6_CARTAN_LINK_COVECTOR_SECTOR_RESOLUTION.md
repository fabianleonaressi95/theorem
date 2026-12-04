# Q6 Cartan link covector: sector resolution (issue #401 follow-up)

**Baseline:** `main` @ `1d8c185a`; builds on merged PRs #691/#693/#695/
#717/#718/#722/#734 and draft PR #752.
**Status tags:** NUMERICALLY VERIFIED / DERIVED (algebraic identity) /
OPEN (descent to face-local cochains).

## Result

The implemented Palatini link covector `K_e` splits into two sectors
(`av.action_directional_derivative_split`):

- **Curvature sector** `K_e^(F)`: reproduced *exactly* (residuals
  ~1e-15–1e-16 on all 144 link-generator cases, CI run 47162638980) by
  the matched-corner cell pairing
  `P(B_cell, δF)` = AW placement, four-face sampling, cell-averaged
  bivector, full transport differentiation
  (`rgs_q6_cubical_cartan_2_2_factorial_ablation.py`).
- **Coframe/transport sector** `K_e^(e)`: reproduced *exactly* (residual
  ~7e-19 on the representative cell, this check) by the companion
  variation `P(δB_cell, F)` — the same cell pairing with the
  cell-averaged bivector `B_{pr} = ½(e_p ∧ e_r)` differentiated through
  the link transports instead of the curvature.

Together:

```
K_e = δ_links S_cell ,   S_cell = Σ_cells Σ_{p<r} orientation · B_{pr} · F_{kl}
```

is the gradient of the *cell-level* 2+2 pairing. Both sectors are the
two terms of one exterior derivative — the identity is algebraic (the
implemented action **is** this pairing), so it is DERIVED, not a new
empirical coincidence.

## What this does and does not establish

- The factor that matters is the **cell-averaged** objects
  (`e_cell`, four-face curvature average, full transport differentiation).
  The factorial ablation shows the Whitney face-bivector / single-face /
  frozen-transport variants leave O(1) residuals — no face-local cochain
  pairing reproduces `K_e` on the sampled cases.
- Therefore `K_e^{pair} = K_e^{Palatini}` holds **only at cell level**.
  Whether a genuine face/edge cochain pairing (discrete Stokes) can
  reproduce it remains OPEN — that is the continuum/descent question,
  not a normalization issue.
- This does not establish discrete Stokes, a general identity, or
  continuum equivalence; it identifies precisely which discretization
  the implemented action gradient equals.

## Reproduction

```
python3 -m audits.rgs_q6_cubical_cartan_2_2_factorial_ablation   # matched corner (heavy, CI-verified)
# coframe-sector check: inline computation in session; see PR #757 notes
```

Focused tests: `tests/test_rgs_q6_cubical_cartan_2_2_pullback_comparison.py`,
`tests/test_rgs_q6_cubical_cartan_2_2_factorial_ablation.py` (5 passed).
