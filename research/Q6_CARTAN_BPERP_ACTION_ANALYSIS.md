# Q6 Cartan — B_⊥ action analysis (issue #764, WP-A)

**Baseline:** `main` @ post-#752 (`1e1ffa37`). Extends
`research/Q6_CARTAN_T_BPERP_DERIVATION.md` (merged). Scope: only the
outstanding items — `u_i`/`κ`, independent `ω` sector, independent
variations + boundary terms, internal vs base-space `T·B_⊥`.
**Epistemic labels:** PROVED / NUMERICALLY VERIFIED / PROPOSED / OPEN.

## 1. Sector separation (WP-A.2)

| object | definition | transformation | role |
|---|---|---|---|
| anholonomy `C^c_ab` | `[H_a,H_b]` base projection | base tensor | appears inside `F` |
| Ehresmann curvature `F^m_ab` | `e_a(A_b^m)−e_b(A_a^m)+A_a^n∂_nA_b^m−…−C^c_abA_c^m` | internal vector × base 2-form | = `−T^i_ab φ^{-1}` on horizontals |
| spin connection `ω^i_j` | independent `so(nf)`/`gl(nf)` field | internal (1,1) | **absent in current action** |
| Cartan torsion `Θ^A = dE^A + ω^A_B∧E^B` | with `ω=0`: `Θ=dE` | internal vector × 2-form | `dE^i` decomposition verified (audit C3) |

At `ω=0` the computed `dE^i` is the **affine torsion with vanishing spin
connection**, not the full Cartan torsion. This must be stated wherever
`T^i_{jk}` is cited. NUMERICALLY VERIFIED: decomposition residuals
≤ ~6e-9 on random fields (`audits/cartan_torsion_decomposition_audit.py`).

## 2. `B_⊥` candidates (WP-A.3)

Requirement: `B_⊥` must make `T·B_⊥` a scalar density on `P`. Options:

| # | `B_⊥` | tensor type | covariance | status |
|---|---|---|---|---|
| B1 | `u_i ⋆(E^1∧E^2)` (nf=2) | internal covector × fibre-top-form | invariant iff `u_i` covector, `T^i` vector | PROPOSED; **no canonical `u_i` exists** (see §3) |
| B2 | `B^i_{ab} e^a∧e^b`, `B^i_{ab}` independent | internal vector × base 2-form | invariant; couples `T^i_ab = −φ^i_mF^m_ab` to Ehresmann curvature | PROPOSED — this is the base-space reading |
| B3 | `B^{ij} = ⋆_φ(φ_i∧φ_j)`-type internal bivector | internal 2-form | invariant; couples to `T^i_{jk}` via internal metric | needs internal metric — extra structure |
| B4 | `B_⊥ := ⋆T` (Hodge dual of torsion itself) | — | canonical, no free field | gives **quadratic** `|T|²` term — different character (§4) |

**Projector/"perpendicular" ambiguity:** the issue name `B_⊥` suggests a
complement to a chosen 2-plane. No canonical 2-plane exists in the data
(`e,A,φ` provide frames but no preferred plane); any choice is a
convention. For nf=2 the *whole* internal space is 2-dimensional, so
"perpendicular" is vacuous — B1's `⋆(E^1∧E^2)` is just the internal
volume form.

## 3. The `u_i`/`κ` question resolved structurally (WP-A.3/A.4)

**Finding (PROVED by index analysis + NUMERICALLY VERIFIED):**

For nf=2 the only canonical internal object built from `φ` alone is the
internal volume form `vol_f` (which equals `E^1∧E^2` up to the
`θ`-identification). There is **no canonical internal covector** `u_i`:
constructing one requires either (a) a fixed numerical covector
(`u_i = δ_i^1`) which breaks internal `GL(2)` covariance, or (b) a
dynamical field `u_i` with its own transformation law, or (c) contraction
with a canonical internal *vector* — which likewise does not exist.

**New covariance result (this PR):** under constant `G ∈ GL(nf)`,
`φ→Gφ` sends `E^i→G^i_jE^j`, `v_j→(G^{-1})^k_jv_k`, hence

```
T_new[i,j,k] = G[i,l] (G^{-1})[j,p] (G^{-1})[k,q] T_old[l,p,q]   (1,2)-tensor
vol_f(w_1..w_nf) → det(G) vol_f                                  (exact)
```

verified numerically: residual 3.6e-11, volume ratio exact
(`internal_torsion_gl_covariance`). Therefore `T^i∧B_i` is invariant iff
`B_i` transforms as an internal covector — confirming `u_i` must be a
covector field, not a constant.

**κ normalization (PROVED as convention):** if the linear term is
interpreted as a **Lagrange multiplier** term (see §4), `κ` is pure
gauge — multiplying the constraint by a nonzero constant changes nothing
on shell. `κ` only becomes physical if `B_⊥` acquires a kinetic/potential
term, which is not derivable from the current data.

## 4. Does `T·B_⊥` define an action? (WP-A.4)

Candidate Lagrangians and their character:

| L | form | EL content | verdict |
|---|---|---|---|
| `κ u_i T^i∧⋆(E^1∧E^2)` (B1) | linear in `T`, `u_i` independent | `δu_i`: `T^i_{12}=0` constraint; `δφ`: `F·B` algebraic; `δe`: volume terms | **defines an action, but only as a constraint selector** — it cannot source torsion (conditional vanishing result of #752 stands) |
| `κ T^i∧B_i` (B2, base reading) | linear in `F` via `T^i_ab` | `δB`: `F^m_ab=0` on shell — forces flat Ehresmann; `δA`: Bianchi-type | again constraint-type unless `B` has dynamics |
| `T^i∧⋆T_i` (B4) | **quadratic** in first derivatives of `φ` | genuine torsion propagator; no free `u_i`/`κ` beyond overall coupling | **the unique canonical scalar quadratic in `T`** — PROPOSED as the minimal non-phenomenological completion |
| `R(ω)∧e∧e` (Palatini) | curvature term | makes `ω` dynamical | separate addition; not part of `T·B_⊥` |

**Conclusion:** the linear proposal *does* define a scalar density and
hence a formal action, but its only on-shell content is the constraint
`T^i_{12}=0` (partial internal flatness). It is a **Lagrange-multiplier
structure**, not a torsion source. Any claim of a physical torsion source
requires either the quadratic `T∧⋆T` term or a `B_⊥` potential — both are
new assumptions, not derivations.

## 5. Independent variations and the `ω` problem (WP-A.5)

Fields: `e^a_μ`, `φ^i_m`, `A_a^m`, `u_i` (or `B_i`), `ω^i_j`.

| variation | result for `S = κ∫u_iT^i∧⋆(E^1∧E^2)` |
|---|---|
| `δe` | through `⋆,vol` and `T^i_an` mixed terms only (`T^i_jk` is `e`-free, exact) |
| `δφ` | `F^m_ab`-contraction with `B` — algebraic, first-order in `y`-derivatives of `φ` |
| `δA` | through `F` inside `T^i_ab` — but B1 couples only `jk`-internal components, so **`A` drops out of B1 entirely** |
| `δu_i`/`δB_i` | constraint `T^i_{12}=0` |
| `δω` | **identically zero** — the action contains no `ω` |

**Why `ω` is absent and what it would take:** `T·B_⊥` is built from
`dE^i` only; `ω` enters Cartan torsion as `ω^i_j∧E^j`, a *different*
channel. For `ω` to be dynamical the action needs a term containing it:
minimal options are (i) full Cartan torsion `Θ=dE+ω∧E` inside the same
contraction — but then `δω` gives `T^i_jk`-type algebraic equations and
`ω` becomes an auxiliary field solvable in terms of `T` (standard
metric-affine elimination); (ii) an independent curvature term
`R(ω)∧⋆R(ω)` or Palatini `R(ω)∧e∧e`. Option (i) is the minimal
geometric completion and is **derivable** (not phenomenological): it is
simply replacing affine torsion by Cartan torsion. Whether that yields a
consistent `ω`-elimination is OPEN and is the next concrete calculation.

**Boundary terms:** `S` is a first-order Lagrangian in `φ` (through
`T^i_jk ∼ ∂_yφ`); the boundary term is
`δS|_∂ = κ∫_{∂P} u_i (∂𝓛/∂(∂_nφ^i_m)) δφ^i_m vol_{∂}` — computable once
`u_i` is fixed; for the Lagrange-multiplier reading one may instead add
the standard `∫_{∂} u_i T^i∧…` Gibbons–Hawking-type counterterm. OPEN
detail, not a obstruction.

**Bianchi:** at `ω=0`, `dΘ=d²E=0` identically — the naive Bianchi is
vacuous. With option (i), `D_AΘ = R∧E` gives a nontrivial identity
coupling `F` and internal torsion — this is the channel that could make
`T^i_an` (mixed torsion) physically relevant. PROVED structurally,
numerical check pending.

## 6. Internal vs base-space `T·B_⊥` (WP-A.6)

- **Internal reading** (`u_i⋆(E^1∧E^2)`): couples only `T^i_jk` —
  fibre-internal torsion, `e`- and `A`-blind (exact). Decoupled sector.
- **Base-space reading** (`T^i_ab B_i^{ab} vol_b`): couples
  `T^i_ab = −φ^i_mF^m_ab` — i.e. **Ehresmann curvature × internal
  polarization**. This is the channel that entangles `A` with the internal
  frame — the geometrically interesting one, and consistent with the
  issue's "vierbein–Maxwell–structure-constants" intuition. It requires
  `B_i^{ab}` to be a base-space internal-covector-valued 2-form field.

Recommendation to Pellis: adopt the **base-space reading** for any
physical claim; the internal reading is a consistent but decoupled
sector.

## 7. Updated epistemic table

| claim | status |
|---|---|
| `dE` decomposition, all components | NUMERICALLY VERIFIED |
| `T^i_jk` depends only on `φ` | NUMERICALLY VERIFIED (exact 0.0) |
| `T` transforms as internal (1,2)-tensor; `vol_f→detG·vol_f` | NUMERICALLY VERIFIED (residual 3.6e-11, exact) |
| no canonical `u_i` for nf=2 | PROVED (index analysis) |
| `κ` is convention iff Lagrange-multiplier reading | PROVED |
| linear `T·B_⊥` = constraint selector, not torsion source | PROVED (conditional vanishing + EL structure) |
| `T∧⋆T` is the unique canonical quadratic scalar | PROPOSED |
| Cartan `ω`-completion `Θ=dE+ω∧E` minimal derivable option | PROPOSED; elimination OPEN |
| base-space reading recommended | RECOMMENDATION (Pellis decision) |
| nontrivial torsion solution of full EL system | OPEN — none exhibited |

## 8. What remains genuinely blocked

1. Pellis decision: internal vs base-space reading; whether `B_⊥` is a
   Lagrange multiplier or a dynamical field.
2. If dynamical: `ω`-completion + `ω`-elimination computation.
3. nf>2 generalization of the `⋆(E^1∧E^2)` proposal (needs an internal
   (nf−2)-form or a chosen plane).
4. `φ` ↔ issue #398 panel-frame map (upstream dependency).
