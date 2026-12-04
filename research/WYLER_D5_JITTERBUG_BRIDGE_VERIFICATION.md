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

### Step 2 — Reduction: Jitterbug configurations as orbits/sections — **PARTIAL**

- W(D₃) ≅ signed permutations of 3 coords (order 24) acts transitively
  on the 8 cube vertices = 8 Jitterbug panels — verified.
- The "24" numerology is sharper than a coincidence: `W(D₃) ≅ W(A₃) ≅
  S₄` (order 24), which is **isomorphic to the rotation group of the
  cuboctahedron** (O ≅ S₄). The full cuboctahedron symmetry group Oh has
  order 48. So the isomorphism class matches — but an isomorphism of
  abstract groups is not an identification of actions: one must still
  exhibit the homomorphism from the panel mechanism's symmetry group to
  W(D₃) (or prove the mechanism's rotation group *is* this S₄ acting on
  the panel frames). That action-level statement is OPEN.
- Jitterbug *configurations* (continuous flexes) are not W(D₃) orbits —
  the mechanism's configuration space is a curve, not a finite orbit.
  The orbit picture applies to the discrete panel incidence, not the
  flex.

### Step 3 — Measure: derive π⁵/1920 without inserting it — **OPEN (the real gap)**

What would constitute a derivation:

1. Identify the complex 5-dim bounded symmetric domain (type IV /
   Lie ball) whose Bergman/Lebesgue volume in the Wyler convention is
   `π⁵/(2⁴·5!)` — this is a **classical quotient-volume formula**:
   `Vol(domain) = πⁿ/∏γᵢ` for Hermitian symmetric domains, and for the
   type-IV domain in complex dim 5 the γ-product is `2⁴·5!`-related.
   **If this identification is correct, the "derivation" is a citation
   of the Hua/Kobayashi volume formula, not new physics.** The repo doc
   (`WYLER_D5_WEYL_VOLUME_Q6_AUDIT`) already flags: the `2⁴` must be tied
   to the domain/measure convention and checked against original
   Hua/Wyler definitions — NOT yet done.
2. Show W(D₅) acts on that domain preserving the invariant measure,
   generically freely, with fundamental domain of volume
   `Vol/1920` — this would explain the `1/|W|` factor.
3. Show the Q₆-derived construction selects exactly this domain and
   this measure — currently nothing connects the graph action to a
   complex domain.

**Honest assessment:** steps (1)–(2) are standard Lie theory and could
be written up rigorously; step (3) is where the actual research gap is.
Until (3) exists, `π⁵/1920` entering via "the type-IV domain volume"
is a definition, not a derivation from Q₆/Jitterbug.

### Step 4 — Coupling: normalization → EM kinetic term → α — **OPEN**

No derivation exists connecting any geometric volume to the QED
kinetic term normalization. The repo's alpha programme
(`WEYL_PELLIS_HEUREKA_ALPHA_BRIDGE`, `PELLIS_WEYL_INTERTWINER_OBSTRUCTION`)
correctly identifies the missing object: a common operator `D` with an
intertwiner `T` satisfying `DT = TM_T` — and proves the naive
eigenvalue identification is impossible (exact no-go: `M_T` eigenvalues
have degree 3, Pellis `A_P ∈ Q(√5)` has degree ≤2). The Wyler route and
the Pellis route are **two different candidate mechanisms for α** and
should not be conflated.

## What would count as progress (falsifiable)

- [ ] Exact statement + proof that `π⁵/(2⁴·5!)` is the Bergman volume
      of the type-IV domain `SO*(10)/U(5)` (or whichever domain Wyler
      used), with the measure convention fixed.
- [ ] W(D₅) action on that domain: invariance, generic freeness,
      chamber count = 1920.
- [ ] A Q₆-derived object (not the bare graph) that maps onto that
      domain — e.g. a moment-map/image construction from the 64-vertex
      polytope.
- [ ] Intertwiner `T` for the Pellis route, or a statement that the
      Wyler route supersedes it.

## Epistemic ledger

| claim | status |
|---|---|
| `\|W(D₅)\|=1920`, faithful action on Q₆ graph | EXACT_CERTIFICATE |
| `\|W(D₃)\|=24`, transitive on 8 panels | EXACT_CERTIFICATE |
| `α_W` numerical value | DOCUMENTED FORMULA |
| `π⁵/1920` = type-IV Bergman volume (conjectured identification) | HYPOTHESIS — needs source check |
| W(D₅) explains the `1/1920` factor | CANDIDATE |
| Jitterbug flex = W-orbit | **REFUTED as stated** (flex is a curve, not finite orbit) |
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
