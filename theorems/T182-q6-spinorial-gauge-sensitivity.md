# T182 — Gauge sensitivity of the SU(2) relative holonomy on Q6

**Status:** NUMERICALLY VERIFIED. Two distinct phenomena separated as designed: (A) the literal T181 composition is **not** gauge covariant — a genuine finding, not a bug; (B) the stabilizer freedom at degenerate sites produces real, exactly-localized sensitivity.

**Scope:** Same construction as T181 (`scripts/audit_q6_spinor_relative_holonomy.py`): `S_i` = SU(2) lift of coframe eigenframes, `U±_ij = D(±φ_ij)·L_ij`, `W_ij = U+_ij S_j (U-_ij)† S_i†`, `W_f = W_12 W_23 W_34 W_41` on 240 faces. Baseline = T181 canonical gauge, kept immutable. Data: `audits/Q6_SPINORIAL_GAUGE_SENSITIVITY.json`.

## 1. Experiment A — gauge covariance: FAILS for the literal composition

Applied independent Haar `G_i ∈ SU(2)` at all 64 vertices with the standard lattice rule `U_ij → G_i U_ij G_j†`, `S_i → G_i S_i`. Algebraically this gives `W_ij → G_i W_ij G_i†` — `W_ij` is an **endomorphism at the source vertex i**, not an inter-vertex map.

Measured: `dalpha_mean = 0.805`, `dalpha_max = 2.40`, `dtr2_max = 1.84` — `Tr(W_f)`, `theta_f`, and the non-Abelian norm all change. **The face product `W_12 W_23 W_34 W_41` does not telescope** because consecutive factors live in different vertex frames.

Interpretation: this is not an implementation error — it is the expected algebra of the literal formula. The composition needs frame identifications between vertices (e.g. `W_ij` should be a map `j → i`, transforming as `G_i W_ij G_j†`, or the product must insert parallel transports). **T183 obligation: define the gauge-covariant face holonomy.**

A secondary check (`S_only_transform`, links fixed, only `S_i → G_i S_i`) fails similarly — `S_i` alone does not carry the covariance either.

## 2. Experiment B — stabilizer SO(2) sensitivity: real and exactly localized

At the 16 coframe-degenerate vertices (polar caps `{0..7} ∪ {56..63}`), rotated the frame inside the degenerate plane by independent angles and recomputed all `W_f`. This changes the *section* `S_i`, not a gauge transform.

| Config | `dalpha` mean | `dalpha` max | touching faces mean | untouched max |
|---|---|---|---|---|
| all `pi/2` | 0.283 | 2.252 | 0.515 | **0.0** |
| all `pi` | 0.298 | 2.687 | 0.543 | **0.0** |
| alternating `±pi/3` | 0.220 | 1.534 | 0.400 | **0.0** |
| first 4 sites `pi/2` | 0.066 | 1.433 | 0.119 | **0.0** |
| vertex 63 only `pi/2` | 0.028 | 1.340 | 0.051 | **0.0** |
| vertex 0 only `pi/2` | 0.015 | 0.810 | 0.027 | **0.0** |
| random seeds 1–3 | 0.23–0.27 | ~2.2 | ~0.42–0.49 | **0.0** |

Two clean facts:

- **Exact localization:** the 108 faces not touching any degenerate vertex are *bit-identical* under every stabilizer configuration (`dalpha_max_untouched = 0.0` in all 9 configs). The sensitivity lives precisely on the 132 polar-cap faces.
- **Single-site sensitivity:** rotating the frame at vertex 0 *or* 63 alone moves up to ~1.3 rad on some faces — `S_i` is not a passive choice; each polar vertex contributes.

## 3. What this means for T183

The SU(2) relative curvature of T181 is **not an observable of the connection alone**: it depends on the spinor frame section `S_i`, whose polar-cap degeneracy makes that dependence unavoidable with the eigenframe construction. Two paths forward:

1. **Fix the composition first** (gauge-covariant `W_f`), then ask whether a *natural* `S_i` (parallel-transported frame, spin structure) makes `W_f` canonical.
2. **Embrace the ambiguity:** the stabilizer orbit of `W_f` at polar faces may itself carry the PSU/Anti-Twin signal — the relative curvature is then a section-dependent quantity requiring a selection principle.

Until one of these is resolved, T181's angle distribution (mean 1.17 rad) is a property of the *chosen section*, not of Q6.

## References

- `scripts/audit_q6_spinorial_gauge_sensitivity.py`, `audits/Q6_SPINORIAL_GAUGE_SENSITIVITY.json`
- T181 (construction + polar degeneracy), T180 (abelian sector), T179 (`pi_1 = 1`)
