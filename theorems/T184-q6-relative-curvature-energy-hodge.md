# T184 — Relative-curvature energy and Hodge decomposition on Q6

**Status:** NUMERICALLY VERIFIED (uniform weights, unweighted Euclidean Hodge). Energy functionals and cochain projections are computed exactly from the T183 covariant holonomies; no coupling constant g is fixed and no physical energy identification is claimed.

**Scope:** Two questions in one audit: (1) does the T183 relative curvature `Q_f = W_f^+ (W_f^R)† ∈ SU(2)` define a positive gauge-invariant discrete energy; (2) is the curvature 2-cochain exact (gauge-like) or does it have harmonic content.

Script `scripts/audit_q6_relative_curvature_energy.py`; data `audits/Q6_RELATIVE_CURVATURE_ENERGY.json`.

## 1. Relative plaquette energy

For `Q_f = cos(a_f) I + i sin(a_f) n·σ`, `||Log Q_f||_F² = 2a_f²`. Declared conventions: uniform weights, `E_rel = Σ a_f²`, `E_wilson = Σ (1 − cos a_f)`.

| Quantity | Value |
|---|---|
| `E_rel = Σ a_f²` | **138.88** |
| `E_wilson = Σ(1−cos a_f)` | **54.66** |
| mean / max `a_f` | 0.565 / 2.859 rad |
| `E_rel` on 132 polar-touching faces | 52.43 |
| `E_rel` on 108 untouched faces | **86.45** |

The relative curvature energy is **larger on non-polar faces** — confirming the T183 finding that the covariant relative curvature is diffuse, not polar-concentrated. (`a_f` here is the angle of `Q_f` itself, not the sheet-angle difference of T183; the two are different observables.)

## 2. Hodge decomposition of the curvature 2-cochain

The face curvature fields (`alpha_rel`, `wilson`) are elements of `C²` of the cubical complex. With no 3-cells, `C² = im(d1) ⊕ ker(d1ᵀ)`:

- `rank(d1) = 129` — **exactly the number of non-tree edges / the π1 presentation rank** (consistency check with the GAP certificate);
- `dim ker(d1ᵀ) = 240 − 129 = 111` harmonic 2-cochains.

| Field | exact fraction `im(d1)` | harmonic fraction `ker(d1ᵀ)` |
|---|---|---|
| `alpha_rel` | 0.892 | **0.108** |
| `wilson` | 0.830 | **0.170** |

The relative curvature is **~83–89% exact** (locally gauge-generated) with a **nonzero harmonic component of 11–17%**. Harmonic norm is slightly larger on untouched faces (3.00 vs 2.44 for `alpha_rel`), and the harmonic residuals have opposite signs on the two face classes (+0.022 touching, −0.026 untouched) — a dipole-like polar/non-polar structure in the harmonic sector.

## 3. Interpretation boundary

- `Q_f` is gauge-covariant by conjugation at the base vertex; `Tr`, `spec`, `a_f` are invariants — the energy sums are well-defined.
- The harmonic component is measured in the **unweighted combinatorial** Hodge structure; mass-weighted (T174 lumped masses) decomposition is OPEN and could change the fractions.
- Whether the harmonic 2-cochain component couples to the Hodge–Dirac eigenspaces of T173/T174 (exact/coexact/harmonic split of `D_HD`, the 49-state sector) is **OPEN** — this audit did the cochain-level decomposition, not the Dirac spectral projection.
- `E_rel` is a geometric sum, not yet an energy of a defined dynamics; `g` and `w_f` are unfixed.

## 4. Status of the three hypotheses

| Hypothesis | Status after T184 |
|---|---|
| Accoppiamento Hodge–Dirac | OPEN — harmonic component exists (11–17%) but Dirac spectral coupling untested |
| Energia a due fogli | PARTIAL — positive gauge-invariant functional defined; no dynamics, g unfixed |
| Settore 49 | OPEN — not yet probed |

## References

- `scripts/audit_q6_relative_curvature_energy.py`, `audits/Q6_RELATIVE_CURVATURE_ENERGY.json`
- T183 (covariant holonomies, telescoping), T182 (obstruction resolved), T174 (Hodge–Dirac conventions)
