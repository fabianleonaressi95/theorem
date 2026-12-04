# Wyler–W(D₅)–Jitterbug bridge: four-step verification status

**Date:** 2026-12-04. **Baseline:** `main` @ `1e1ffa37`.
Consolidates the user's proposed chain
`Jitterbug → D₅-structure → π⁵/1920 → α_W` against existing merged
evidence. Nothing here is a new derivation; it is an honest map of what
is proved, certified, candidate, or open.

## Verified arithmetic (recomputed this session)

- `|W(D₅)| = 2⁴·5! = 1920` — PROVED (root-system identity; also
  EXACT_CERTIFICATE via `scripts/audit_wyler_d5_q6_embedding.py`:
  5 simple reflections satisfy Coxeter relations, generate exactly
  1920 matrices).
- `|W(D₃)| = 2²·3! = 24` — PROVED; faithful action on the 8-vertex cube
  graph verified (`scripts/audit_jitterbug_q3_wd3.py`: 24 elements, 24
  distinct vertex permutations, transitive, preserves Q₃ edges and the
  embedded Q₃⊂Q₆).
- `α_W = (9/8π⁴)(π⁵/1920)^{1/4} = 0.007297348130031834`,
  `α_W⁻¹ = 137.0360824481643` — matches the documented value; differs
  from the low-energy reference by Δ(α⁻¹) ≈ 8.34e-5 (descriptive only).

## Step-by-step status of the user's four verification steps

### Step 1 — Action: W(D₅) on the Q₆-derived structure — **DONE (graph level)**

`s_i ⊕ [1]` (i=1..5) act on R⁶ fixing the 6th coordinate; they are exact
automorphisms of the Q₆ graph (64 vertices, 192 edges preserved).
**Caveat already documented:** this is an action on the *graph*, not on
the Wyler Lie ball or any complex domain. The stabilizer chain
`Q₆ → W(D₅) → W(D₃) → Jitterbug` is established only at the level of
finite permutation actions.

### Step 2 — Reduction: Jitterbug configurations as orbits/sections — **REFINED (positive structural link + proved inequivalence, 2026-12-04)**

- W(D₃) ≅ signed permutations of 3 coords (order 24) acts on the 8 cube
  vertices = 8 Jitterbug panels — verified, **but NOT transitively**
  (see correction below).
- **Correction (2026-12-04, deeper check):** the earlier claim
  "vertex_action_transitive" in `audit_jitterbug_q3_wd3.py` was weaker
  than true transitivity (it tested the union of images, not orbits).
  The correct orbit structure, verified by
  `scripts/audit_wd3_vs_rotation_panel_actions.py`:
  - **W(D₃) has TWO orbits of 4** — the even/odd parity classes of
    sign vectors = the two tetrahedra inscribed in the cube. On each
    tetrahedron it acts as the **full S₄ on 4 points** (24 distinct
    permutations, trivial kernel). This matches the Jitterbug **M_T
    tetrahedral branch** structure — a positive structural link, not
    just numerology.
  - The rotation group acts **transitively on all 8** (single orbit),
    mixing the two tetrahedra.
  - Both groups are S₄ (derived series 24→12→4→1, G′≅A₄, G″≅V₄), but
    the cycle-type multisets differ → the permutation actions are
    **provably inequivalent** (conjugate subgroups of Sym(8) have
    identical cycle types; intersection only 12/24).
- **Conclusion:** W(D₃) does not act transitively on the 8 panels — it
  respects the tetrahedral Z₂-grading and acts as S₄ on each sheet.
  This is the correct refinement of the "24" numerology: the relevant
  identification is **W(D₃) ≅ S₄ acting on each tetrahedron of 4
  panels**, which is exactly the tetrahedral-branch symmetry. The
  rotation-group action on all 8 is a different, inequivalent action.
- Jitterbug *configurations* (continuous flexes) are curves, not finite
  orbits — the orbit picture applies only to discrete panel incidence.

### Step 3 — Measure: derive π⁵/1920 without inserting it — **PARTIALLY RESOLVED (classical identification verified, 2026-12-04)**

**What the literature gives (verified this session):** the volume of
the Lie ball — the type-IV bounded symmetric domain `ℜⁿ_IV ⊂ ℂⁿ` — is

```
V(ℜⁿ_IV) = πⁿ / (2^{n−1} · n!)        (Hua-school domain volume)
```

For n=5 this is `π⁵/(2⁴·5!) = π⁵/1920` — **exactly** the Wyler factor.
The `2⁴` is not a Weyl-quotient artifact inserted by hand: it is part
of the classical volume formula for the type-IV domain (the
`2^{n−1}` comes from the domain's definition/measure convention; the
`n!` from the radial/angular decomposition). Sources: standard
bounded-symmetric-domain volume computations (Hua Lo-ken school;
confirmed in Rakhmonov–Abdullayev, *Vestnik Udmurt. Univ.* 2019, and
Khudayberganov–Abdullayev, *J. Sib. Fed. Univ.* 2020, which quote
`V(ℜⁿ_IV) = πⁿ/2^{n−1}n!` explicitly).

**Structural upgrade:** the type-IV domain in complex dimension n has
automorphism group `SO*(2n)` — for n=5, `SO*(10)`, which is a **type
D₅** group. Its Weyl group is W(D₅) of order `2⁴·5! = 1920`. So the
coincidence is no longer "1920 appears in a formula": the denominator
is simultaneously (a) `|W(D₅)|` and (b) the γ-product denominator of
the D₅-type domain volume. This strongly suggests the correct statement
is: **the Lie ball is the Hermitian symmetric space of type D₅, and
its Bergman volume's denominator IS the order of its own Weyl group** —
a general fact for these domains, not a Q₆-specific derivation.

**What remains open:**
1. Whether Wyler's original construction uses exactly this domain and
   measure convention ( Robertson's 1971 objection about unit-radius
   normalization still applies — see
   `WYLER_D5_WEYL_VOLUME_Q6_AUDIT` §5).
2. Whether the Q₆/Jitterbug construction selects this domain — still
   no map from the 64-vertex polytope or panel mechanism to `ℜ⁵_IV`.
3. Whether W(D₅) acts on the domain preserving the measure with
   fundamental domain of volume `V/1920` — the quotient interpretation
   is now the *natural* one (Weyl group of the domain's own type) but
   is not proved.

### Step 4 — Coupling: normalization → EM kinetic term → α — **OPEN (structural obstruction documented)**

No derivation connects the domain volume to the QED kinetic-term
normalization. The honest status:

- The Wyler route gives a *number* (α_W⁻¹ = 137.03608) from a classical
  domain volume — but the step "volume → coupling" requires identifying
  the EM field's configuration space with (a quotient of) that domain,
  which is precisely the missing map of Step 3.
- The Pellis route has its own exact obstruction
  (`PELLIS_WEYL_INTERTWINER_OBSTRUCTION`: M_T eigenvalues in cubic
  field, Pellis A_P ∈ Q(√5) — naive identification impossible).
- These are **two independent candidate mechanisms**; neither is
  derived. The minimal falsifiable requirement for EITHER is an
  explicit operator `D` + intertwiner `T` with `DT = TM_T` or the
  domain-map for the Wyler route — both OPEN.

## What would count as progress (falsifiable)

- [x] `π⁵/(2⁴·5!)` identified as the Lie-ball (type-IV) volume
      `πⁿ/(2^{n−1}n!)` at n=5 — classical formula verified against
      literature this session. Remaining sub-item: confirm Wyler's
      original convention matches this measure (Robertson objection).
- [ ] W(D₅) action on the type-IV domain `ℜ⁵_IV` (automorphism group
      SO*(10), type D₅): invariance of the Bergman measure, generic
      freeness, chamber/orbit count = 1920.
- [ ] A Q₆/Jitterbug-derived object (not the bare graph) that maps onto
      that domain — e.g. a moment-map/image construction from the
      64-vertex polytope or the panel mechanism.
- [ ] Intertwiner `T` for the Pellis route, or a statement that the
      Wyler route supersedes it.
- [x] ~~Action-level identification W(D₃)↔cuboctahedron rotations~~ —
      **REFUTED**: the two S₄ actions on 8 panels are provably
      inequivalent (see Step 2).

## Epistemic ledger

| claim | status |
|---|---|
| `\|W(D₅)\|=1920`, faithful action on Q₆ graph | EXACT_CERTIFICATE |
| `\|W(D₃)\|=24` on 8 panels | EXACT_CERTIFICATE — but **two orbits of 4** (two tetrahedra), full S₄ on each; NOT transitive |
| W(D₃)≅S₄ on each tetrahedron ↔ M_T branch | STRUCTURAL CANDIDATE (action verified, mechanism link open) |
| W(D₃) and cube-rotation actions on panels equivalent | **REFUTED** (orbit structure 4+4 vs 8; cycle types differ) |
| `α_W` numerical value | DOCUMENTED FORMULA |
| `π⁵/1920` = Lie-ball (type-IV) volume `πⁿ/(2^{n−1}n!)` at n=5 | **VERIFIED (classical, sourced)** |
| type-IV domain = type D₅ symmetric space, `\|W(D₅)\|` = volume denominator | STRUCTURAL CANDIDATE (strong) |
| W(D₅) acts on domain with fundamental domain `V/1920` | CANDIDATE — unproved |
| Q₆/Jitterbug selects the Lie ball | OPEN — no map exists |
| derivation of α from this chain | OPEN |

## References (existing repo records)

- `research/WYLER_D5_WEYL_VOLUME_Q6_AUDIT_2026-12-03.md` — full audit,
  Robertson/Gilmore scale objection, acceptance tests.
- `research/WEYL_PELLIS_HEUREKA_ALPHA_BRIDGE_2026-12-03.md` — the
  Pellis-route bridge and its missing intertwiner.
- `research/PELLIS_WEYL_INTERTWINER_OBSTRUCTION_2026-12-03.md` — exact
  no-go for naive eigenvalue identification.
- `scripts/audit_wyler_d5_q6_embedding.py`,
  `scripts/audit_jitterbug_q3_wd3.py` + tests — reproducible certificates.
