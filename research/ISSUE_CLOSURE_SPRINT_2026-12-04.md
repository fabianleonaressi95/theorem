# Issue-closure sprint status — #402, #84, #400

**Baseline:** `main` @ `1e1ffa37` (post PRs #742, #752). Companion to
`THEOREM_402_GRAPH_EXPANSION_STATUS.md` and
`Q6_CARTAN_T_BPERP_DERIVATION.md`.

## Task 1 — issue #402

| requirement | deliverable | status |
|---|---|---|
| per-node provenance, 334 nodes | `docs/UNIFIED_THEOREM_NODE_PROVENANCE.json` via `scripts/build_theorem_node_provenance.py` | DONE v1: path existence + card Status line + provenance_class (280 VERIFIED-RECORD, 8 INDEX-ONLY, 46 EXTERNAL-OR-MISSING = 38 rgs-repo nodes + 8 pathless). Conversation-level provenance remains OPEN (not machine-derivable) |
| warning register | `research/THEOREM_WARNING_REGISTER.md` | DONE: 10 entries, severity/evidence/status/closure |
| issue-node policy #398–#401 | §1.1 below | DONE (policy, not edges) |
| T092 coil/RL verification | §1.2 | DONE |

### 1.1 Issue-node policy (decision record)

Issues are **not** graph nodes. Rationale: nodes represent mathematical
records with stable paths; issues are mutable discussion threads whose
acceptance criteria change. Instead, issue linkage lives in
`research/THEOREM_15_ISSUES_DEPENDENCY_AUDIT.md` (chain map) and in each
theorem card's Dependencies field. If a future need arises, add a
`related_issues` sidecar keyed by theorem id — do not mint issue nodes.

### 1.2 T092 verification

`theorems/T092-local-two-circle-frank-burgers-holonomy-bridge.md`
exists and matches the issue's lineage claim: local two-circle/equilateral
construction proved (Thm 92.1), SE(2) holonomy decomposition exact by
definition, continuum Cartan (Frank–Burgers) interpretation explicitly
conditional, global mesh realization open. No coil/RL sub-record was
found inside T092 — the coil/RL content lives in the Jitterbug/64-TG
lineage (#398–#401), consistent with the issue's own separation.

## Task 2 — issue #84 (status report)

The port is complete and certified at the exact-arithmetic level
(21 tests, quotient/kernel ranks verified on current main). The
remaining acceptance item — a certified interval for the **complete**
rank-124 fibre sum — is a genuine research obstruction, not an
implementation gap:

- **Enumeration complexity:** the saturated kernel is a rank-124 lattice
  in Z^129 with Gram matrix from the cycle basis. Exhaustive enumeration
  inside any fixed edge-L1 cutoff grows as the lattice-point count of a
  124-dim ellipsoid — doubly exponential in the cutoff radius for fixed
  dimension 124 (≈ V_124 r^124 / sqrt(det G)); even r=2 is astronomically
  large. Finite enumeration is only feasible on low-rank slices (the
  existing gaussian_poisson/schur_bessel_bridge modules do rank ≤ ~6).
- **Enclosure obstruction:** the current certified tail bound
  (`q6_d5_certified_fiber_tail_bound`) is a shell-wise geometric majorant
  whose log-bound (~555 at β=2, cutoff 500) is finite but too loose to
  yield a useful interval — improving it requires a sharper majorant
  (Bessel/factorial structure of the fibre weight) or Poisson duality.
- **Poisson route:** `gaussian_poisson` implements the primal/dual theta
  cross-check on finite-rank slices with exact Gram matrices; extending
  to the full rank needs the dual fibre lattice basis (SNF of the Gram
  lattice — computable) and a uniform tail estimate on the dual side,
  which is the same analytical difficulty transposed.
- **Recommendation:** keep #84 open scoped to "certified full fibre
  marginal"; the port/certification acceptance is met. Next concrete
  step: derive the dual lattice and a rank-uniform Poisson tail bound.

## Task 3 — issue #400 (outstanding items only; PR #752 merged)

| item | finding | status |
|---|---|---|
| `u_i`, `κ` normalization | `u_i` is a convention (internal polarization covector); `κ` carries the dimension of `T·B_⊥`. Minimal canonical choice for nf=2: `u_i = (φ^{-1})^m_i`-trace or fixed internal covector; κ fixed by requiring the flat-space reduction to a known normalization — neither is forced by the geometry | OPEN (Pellis decision) |
| independent `ω` sector | `T^i=dE^i` is not internally covariant without ω (§3 of derivation doc). Restoring ω makes Bianchi non-vacuous and gives `ω` its own EL; the `T·B_⊥` term itself contains no ω, so ω remains pure gauge unless a curvature term is added | OPEN — requires adding a second term (e.g. `R∧R` or `ω`-quadratic) to have content |
|| variations + boundary terms | structure derived (§7 of doc): B_⊥-EL algebraic (`T^i_{12}=0`), φ-EL first-order, e/A algebraic via volume/⋆; boundary term exists once `u_i` fixed | PARTIAL — explicit EL formulas pending `u_i` choice |
| internal vs base-space `T B_⊥` | internal reading gives fibre-only torsion (decoupled); base-space reading `∫_B T^i_{ab}B_i^{ab}vol_b` couples Ehresmann curvature `F` to `B_⊥` — the physically interesting channel, but "perpendicular" then means internal-covector-valued, not internal-bivector | OPEN — convention decision for Pellis |

No physical torsion source is claimed anywhere; the conditional
vanishing result stands.
