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

### Step 3 — Measure: derive π⁵/1920 without inserting it — **PARTIALLY RESOLVED (volume verified; symmetry interpretation corrected 2026-12-04)**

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

**Correction (2026-12-04, user review — accepted):** an earlier version
of this note claimed the type-IV domain has automorphism group
`SO*(10)` of type D₅. **That was wrong.** The Lie ball `ℜⁿ_IV` is the
Cartan type-IV domain with automorphism group `SO₀(2,n)` (mod centre);
for n=5 this is `SO₀(2,5)`, complexification `𝔰𝔬(7,ℂ)`, root system
**B₃** — NOT type D₅. `W(D₅)` (order 1920) is therefore **not** the Weyl
group of the domain, and the `2⁴·5!` factor is **not** explained by the
domain's own symmetry. The coincidence returns to unexplained
CANDIDATE status.

**Euclidean vs Bergman measure (distinction required):** the formula
`V(ℜⁿ_IV)=πⁿ/(2^{n−1}n!)` is the **Euclidean** volume on
`ℂⁿ≅ℝ^{2n}` with Lebesgue measure — the same convention as Wyler's
quoted `V(D⁵)`. The Bergman measure on the same domain is
`N(z)^{-n}dμ_L` (see `docs/Q6_D5_D4_LIOUVILLE_BRIDGE.md` §2) and has a
different total volume. The two must not be conflated.

**Exact factorization + numerical check (this session):**
`πⁿ/(2^{n−1}n!) = Vol(unit 2n-ball)/2^{n−1}`; for n=5,
`V(L₅) = Vol(B^{10})/16`. Monte Carlo on the domain
`{N(z)>0, |zᵀz|<1} ⊂ ℂ⁵` (4×10⁵ samples in the unit 10-ball):
estimated volume `0.15997 ± 0.00098` vs `π⁵/1920 = 0.15939` —
consistent within ~1σ. The Euclidean volume claim is NUMERICALLY
VERIFIED; the closed form is classical.

**The Q6→domain map partially exists already:**
`docs/Q6_D5_D4_LIOUVILLE_BRIDGE.md` constructs the five-mode space
`E₅=ker(H₁−12I)` (the same rank-5 quotient as the fibre work), the
Liouville–Bergman chart `(q,π)↦z∈D₅⊂ℂ⁵`, the Bergman density
`dV_B=N^{-5}dμ_L`, and an exact D4-invariant five-dimensional module on
the M3 orbit graph — with an exact no-go for the naive intertwiner
between the two five-dimensional sectors (`audits/
audit_q6_d5_m3_d4_intertwiner_obstruction.py`). So the chain
`Q6 → E₅ → (q,π) → z ∈ L₅` is partially built; what is missing is the
measure normalization matching Wyler's Euclidean convention and the
coupling to `g_eff`.

**What remains open:**
1. Whether Wyler's original construction uses exactly this domain and
   measure convention (Robertson's 1971 objection still applies).
2. Why `2^{n−1}` appears in the volume — it equals the order of the
   even sign-change subgroup `(Z₂)^{n−1}`, but no proved mechanism
   connects it to Q₆/Jitterbug data.
3. Whether `W(D₅)` acts on the domain or on a Q₆-derived object with
   fundamental domain `V/1920` — unproved; the domain's own Weyl group
   is `W(B₃)` (order 48), so any D₅ action must come from outside the
   domain's automorphism group.
4. Deriving `g_eff` (hence `α`) — see Step 4.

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

### Step 4 progress (2026-12-04): exact quotient propagator computed

Following the Gaussian approximation of the Wilson/Bessel weight
(`I_m(β)/I_0(β) ≈ exp(−m²/2β)`), the induced quadratic form on the
rank-129 integer cycle lattice is `aᵀMa` with `M = cycles·cyclesᵀ`.
The fiber integral over `{a : aP = q}` (P = mode_map, 129×5) is a
Gaussian with:

- **Schur complement (exact, rational):**
  `S = PᵀM⁻¹P = 32(I₅+U₅)` — eigenvalues `{32×4, 192×1}`,
  `Tr(S)=320`, `det(S)=2²⁶·3`, `Tr(S⁻¹)=25/192`.
  The minimum fiber action is `qᵀS⁻¹q` — so **S⁻¹ is the precision
  (kinetic operator) and S the covariance** on the quotient; the
  notation must not be conflated (per review instruction).
- **Saturated kernel basis** via column-style HNF with transform
  tracking (124×129, verified `B·P_int = 0`, rank 124).
- **Exact lattice identity verified:**
  `det(M) = det(BMBᵀ)·det(S⁻¹)·covol²(im P)` — all terms exact.
- **Clean covolume:** `covol²(im_Z P) = 36864 = 192²` — the quotient
  lattice covolume equals the edge count squared.
- **Fiber fluctuation factor:** `(2πβ)⁶²/√det(BMBᵀ)` with
  `det(BMBᵀ) = 9052209845850270345191978576756195614261248000000`
  (163 bits) — a pure Q6-derived number, candidate for the
  measure-normalization role, but **not yet identified** with any
  classical domain measure.

Audit: `audits/audit_q6_d5_schur_propagator.py` (all 8 checks pass;
tests in `tests/test_q6_d5_schur_propagator.py`).

**Still open for Step 4:** (a) the exact non-Gaussian Bessel fiber sum
remains the rank-124 enumeration problem of #84; (b) `K_Q6[A]` as a
finite gauge operator with `Kd₀=0` is the active WP per the #779
coordination comment — **delivered** in
`research/Q6_MAXWELL_KERNEL_K_Q6.md` (K=D1ᵀD1, exact kernel, integral
coexact spectrum {4:15,…,12:5}); (c) no α or Wyler normalization is
implied by any of these numbers yet — `Tr(S)=320`, `covol=192`,
`det(S)=2²⁶·3` are exact Q6 outputs awaiting a coupling prescription.

**Scope limit (honest):** everything above is the *Gaussian/saddle
approximation* of the Wilson weight. It produces rational and integer
data only — it cannot generate `π⁵/1920`, which is a property of the
*exact* fiber-summed measure (the #84 rank-124 enumeration). The
Gaussian→exact gap is precisely where a π-power could enter; until
the exact sum is evaluated or bounded, the Wyler-measure connection
stays OPEN.
### D4 orbit-edge Hodge result (2026-12-04)

The full labelled D4-orbit edge complex has now been audited exactly:
256 edges, 384 cyclic square 2-cells, 352 distinct square vertex sets
(32 sets occur with two different cyclic boundaries),
\(\operatorname{rank}B_1=63\), \(\operatorname{rank}B_2=190\), and
\[
\beta_1=256-63-190=3.
\]
Its positive coexact spectrum has multiplicities
\[
(2:11,\;4:20,\;6:29,\;8:50,\;10:53,\;12:24,\;14:3).
\]
There is **no positive five-dimensional coexact eigenspace** in this
particular 256-edge orbit complex. The coexact inverse trace, restricted
to \(\operatorname{im}B_2\) and excluding the three harmonic modes, is
\(12221/420\). The full transverse space contains the harmonic sector, so
the unrestricted inverse is singular.

This is a finite-complex obstruction to obtaining the desired five-mode
coexact sector from this specific orbit cellulation; it is not a no-go for
every possible Q6 quotient, refinement, induced module, or continuum map.
The result is documented in
docs/Q6_D5_D4_LIOUVILLE_BRIDGE.md and
reports/m3_d4_orbit_edge_hodge_exact_2026-12-04.json. The strengthened
reproduction tests are in tests/test_m3_d4_orbit_edge_hodge.py.

**Coupling-normalization boundary:** the exact coexact inverse trace
\(12221/420\) is a finite propagator sum, not the coefficient of
\(F\wedge\star F\). For a lattice gauge cochain the bare quadratic action
has the form
\[
S_{\rm lat}[A]=\frac{1}{2g_0^2}\|B_2^TA\|^2,
\]
so the coupling is the prefactor, not the inverse trace. An induced
\(F^2\) coefficient requires an explicitly background-dependent,
gauge-covariant operator \(\mathcal K[A]\) and the second variation of
\(\frac12\operatorname{Tr}'\log\mathcal K[A]\), followed by a proved
four-dimensional continuum limit and a declared renormalization scheme.
The D4-orbit complex has three harmonic modes; the original cubical Q6
2-skeleton has \(\beta_1=0\). These distinct complexes cannot share their
zero-mode count by assumption.

## What would count as progress (falsifiable)

- [x] `π⁵/(2⁴·5!)` identified as the Lie-ball (type-IV) volume
      `πⁿ/(2^{n−1}n!)` at n=5 — classical formula verified against
      literature this session. Remaining sub-item: confirm Wyler's
      original convention matches this measure (Robertson objection).
- [ ] W(D₅) action on the type-IV domain `ℜ⁵_IV` (automorphism group
      SO*(10), type D₅): invariance of the Bergman measure, generic
      freeness, chamber/orbit count = 1920.
- [ ] Any external W(D₅) action on the type-IV domain or a Q₆-derived
      object: prove measure invariance, generic freeness, and an orbit/
      chamber count of 1920. The domain automorphism group is
      SO₀(2,5), complex type B₃, with Weyl order 48; W(D₅) is not its
      Weyl group and cannot be attributed to the domain's intrinsic
      automorphisms.
- [ ] A Q₆/Jitterbug-derived object (not the bare graph) that maps onto
      that domain — e.g. a moment-map/image construction from the
      64-vertex polytope or the panel mechanism.
- [ ] Intertwiner `T` for the Pellis route, or a statement that the
      Wyler route supersedes it.
- [x] ~~Action-level identification W(D₃)↔cuboctahedron rotations~~ —
      **REFUTED**: the two S₄ actions on 8 panels are provably
      inequivalent (see Step 2).
- [x] Exact quotient propagator `S = 32(I₅+U₅)` + saturated kernel +
      lattice identity + `covol²(im P)=192²` — computed exactly
      (`audits/audit_q6_d5_schur_propagator.py`).
- [ ] `K_Q6[A]` finite gauge operator: `Kd₀=0`, PSD, gauge-invariant
      action, Schur-consistency — active WP per #779 coordination.
- [ ] Identification of `det(BMBᵀ)^{-1/2}` / `covol=192` with a
      classical domain measure — OPEN.

## Epistemic ledger

| claim | status |
|---|---|
| `\|W(D₅)\|=1920`, faithful action on Q₆ graph | EXACT_CERTIFICATE |
| `\|W(D₃)\|=24` on 8 panels | EXACT_CERTIFICATE — but **two orbits of 4** (two tetrahedra), full S₄ on each; NOT transitive |
| W(D₃)≅S₄ on each tetrahedron ↔ M_T branch | STRUCTURAL CANDIDATE (action verified, mechanism link open) |
| W(D₃) and cube-rotation actions on panels equivalent | **REFUTED** (orbit structure 4+4 vs 8; cycle types differ) |
| `α_W` numerical value | DOCUMENTED FORMULA |
| `π⁵/1920` = Lie-ball (type-IV) Euclidean volume `πⁿ/(2^{n−1}n!)` at n=5 | **VERIFIED (classical + Monte Carlo ~1σ)** |
| Lie ball `V(L₅)=Vol(B^{10})/16` exact factorization | VERIFIED (algebra) |
| type-IV domain has D₅ symmetry / `W(D₅)` = domain Weyl group | **FALSE — corrected: Aut = SO₀(2,n), n=5 → B₃, `W(B₃)`=48** |
| 1920 = `|W(D₅)|` = `2⁴·5!` factorization of denominator | EXACT (arithmetic); **meaning unexplained** |
| `2^{n−1}` = order of even sign subgroup `(Z₂)^{n−1}` | VERIFIED (group theory); link to Q₆ open |
| Q6→E₅→(q,π)→z∈L₅ chain | PARTIALLY BUILT (`Q6_D5_D4_LIOUVILLE_BRIDGE.md`); Euclidean-measure matching OPEN |
| W(D₅) acts on domain with fundamental domain `V/1920` | CANDIDATE — unproved; domain Weyl group is `W(B₃)` |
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
