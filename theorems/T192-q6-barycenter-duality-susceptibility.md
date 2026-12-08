# T192 — Barycenter susceptibility and polar duality: the response sector breaks where curvature does not

**Status:** NUMERICALLY VERIFIED. The exact law `dc/dτ = Σ(τ)g` (T170/T171) holds on the Q6 carrier to ~3e-11. The polar caps are perfectly isotropic (`Σ = λI`), with `Σ₇/Σ₀ = (co/ci)²` exactly. The T191 curvature duality ψ is **not** compatible with the barycenter response (rel. diff ~0.7): the same radial scale factor that breaks torsion also breaks susceptibility. No distinguished √3 signature found.

Script `scripts/audit_q6_barycenter_duality.py`; data `audits/Q6_BARYCENTER_DUALITY.json`.

## 1. Law verification

`dc/dτ = Σ(τ)g` confirmed numerically (central difference vs analytic `Σg`) on cap0, cap7, and the full 64-vertex carrier: relative errors 6e-11, 3e-11, 2e-11.

## 2. Covariance structure

| Landmark set | Σ eigenvalues | √-ratio | Comment |
|---|---|---|---|
| cap0 (8 vertices, ci³) | 0.229·I | 1.0 | isotropic (cube symmetry) |
| cap7 (8 vertices, co³) | 0.906·I | 1.0 | isotropic |
| **full carrier (64)** | **1.25·I** | **1.0** | **exactly isotropic** |
| shells 1,2,3 | {0.231, 2.272, 2.272} | 3.137 | prolate, degenerate plane |
| shells 4,5,6 | {0.233, 0.233, 3.625} | 3.948 | oblate |

- Full-carrier isotropy is **forced by sign symmetry** (`E[s_a s_b] = δ_ab` kills off-diagonal covariance) — not a deep accident.
- `Σ₇/Σ₀ = 3.9547 = (co/ci)²` exactly, with `co/ci = 1.988`.
- Rep centroids all sit at the origin (sign symmetry) — the radial structure is invisible to the mean.

## 3. ψ-compatibility — the duality breaks in the response sector

The curvature duality ψ: shell0 vertex s ↔ shell7 vertex s acts as `Dψ = (co/ci)·I` on the cap subspace. Compatibility `Dψ Σ₀ g = Σ₇ Dψ g` requires `Σ₇ = (co/ci)·Σ₀`; the actual `Σ₇ = (co/ci)²·Σ₀` → **broken by factor (co/ci) ≈ 1.99**. Measured relative difference: mean 0.69, max 0.74 over 32 (g,τ) tests.

This completes a coherent pattern across three independent observables:

| Observable | PSU↔AT duality |
|---|---|
| Curvature holonomy (T191) | **exact** (same axis, same 2π/3) |
| Torsion energy (T190) | broken (10.3 vs 32.5, ratio ~1.78) |
| Barycenter susceptibility (T192) | broken (by (co/ci)² ≈ 3.95) |

**Selective duality**: the rotational sector is dual; the translational/response sector is not.

## 4. √3 hunt — negative

- Per-shell √-eigenvalue ratios: 1.0 (caps), 3.137 (shells 1–3), 3.948 (shells 4–6) — no √3.
- τ-sweep on the full carrier (6 random gradients, τ ∈ [−3,3]): `√(λmax/λmin)` starts at exactly 1.0 (isotropy at τ=0) and crosses √3 ≈ 1.732 at |τ| ≈ 2 for every gradient — but these are **generic continuous crossings** on the way to max ratios 1.85–2.39, not distinguished values. The √3 of the Vesica/PCA example does not appear as a signature of the Q6 landmark susceptibility.

## 5. Interpretation

The three-level picture requested by the program now has quantitative content:

- **Cartan (R,T)**: curvature dual, torsion not;
- **Susceptibility Σ**: isotropic everywhere at τ=0, but cap responses differ by (co/ci)² — the radial scale enters the response sector exactly where it broke torsion;
- The middle shells carry all the anisotropy (prolate family {1,2,3} ratio 3.14, oblate {4,5,6} ratio 3.95) — the "transition region" is where the carrier's shape lives.

The √3 signature would require either a different landmark weighting (non-uniform a_i), a different carrier projection, or a genuinely different observable — not found at the level tested.

## 6. Caveats

- The ψ map is defined on cap vertices only; "compatibility" was tested as a linear-map condition, not a full diffeomorphism statement.
- τ-sweep crossings of √3 are reported as generic; no statistical significance claimed.
- dc/dτ law assumed uniform initial weights a_i = 1; non-uniform weights change Σ(0) (could restore anisotropy — untested).

## References

- `scripts/audit_q6_barycenter_duality.py`, `audits/Q6_BARYCENTER_DUALITY.json`
- T191 (cap duality, cubic holonomy), T190 (torsion asymmetry), T170/T171 (gradient–barycenter law)
