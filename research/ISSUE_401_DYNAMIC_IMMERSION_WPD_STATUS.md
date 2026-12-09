# Issue #401 — dynamic immersion 64-TG/Jitterbug: WP-D status map

**Baseline:** `main` @ `1e1ffa37`. Issue #764 WP-D items mapped to
existing merged evidence. No new computation claimed beyond citing
verified artifacts.

## Requirement → evidence map

| #401 requirement | evidence | status |
|---|---|---|
| reproduce/validate static 64-TG/FCC-D3 baseline + Jitterbug mechanism | `research/64TG_JITTERBUG_EXACT_INCIDENCE_AND_DYNAMIC_BOUNDARY_2026-11-24.md`, `src/audit_64tg_jitterbug_incidence.py`, `research/JITTERBUG_3D_RIGIDITY_HESSIAN_2026-11-24.md` | DONE (pre-existing, merged) |
| configuration space, rigid constraints, incidence maps, candidate `F: Q_64TG→Q_JB` | `VESICA_JITTERBUG_REVOLUTE_LINKAGE_CONSTRAINT_MODEL_2026-12-03.md`, `VESICA_SIX_STATE_JITTERBUG_PANEL_CYCLE_2026-12-03.md` | PARTIAL — constraint model exists; `F` as a map between configuration spaces NOT defined |
| Jacobian rank/nullity **along the branch**, not one pose | `VESICA_JITTERBUG_HEUREKA_REVOLUTE_JACOBIAN_2026-12-03.md` + `tests/test_vesica_jitterbug_revolute_jacobian.py` | DONE at 5 sampled positions on branch (M_O): 120×120 Jacobian rank **113**, one internal infinitesimal DOF, explicit tangent in kernel — NUMERICALLY VERIFIED, CI run 47145587553 |
| finite continuation cuboctahedron/VE → icosahedral intermediate → octahedron | `VESICA_JITTERBUG_CASE3_SECOND_ORDER_OBSTRUCTION_2026-12-03.md`, `VESICA_JITTERBUG_CASE3_SECOND_ORDER_INTEGRABILITY_GATE_2026-12-03.md` | **OBSTRUCTED (proved locally)**: the unique internal tangent is NOT second-order integrable at the Case-3 static lift — `YᵀH[v,v] ≠ 0` (norm 0.0711, stable across h=2e-3…5e-4, rel. var <1e-7). No smooth one-parameter mechanism through that point in the ideal 20-body/24-revolute model |
| lengths, rigidity, hinge closure, collisions, orientation, multiplicity | Jacobian audit covers closure equations; collision/orientation/multiplicity NOT audited | PARTIAL — engineering-level checks (thickness, clearance, tolerances) explicitly out of scope per Stachel-model docs |
| classify `F` as immersion/embedding/quotient/covering/projection or document obstruction | second-order obstruction IS the documented obstruction | **OBSTRUCTION DOCUMENTED** — but only at one special static point; does not rule out other Case-3 realizations or the (M_T) tetrahedral branch |
| coil/RL: reuse mono-panel model only | `research/JITTERBUG_EIGHT_COIL_COUPLING.md`, `JITTERBUG_EIGHT_COIL_VALIDATION.md`, `JITTERBUG_EIGHT_PANEL_COIL_GEOMETRY_AUDIT_2026-11-24.md` | DONE as observable-level model; no 8-coil extension (correctly excluded by #764) |

## What WP-D adds vs. what exists

The heavy lifting is **already merged**: the revolute-joint Jacobian
(120 constraints, rank 113, mobility 1) and the second-order
integrability obstruction are exactly the WP-D items 3–5. What remains
genuinely open:

1. **Global configuration space**: the obstruction is local at one
   static lift. A complete answer needs either (a) a proof that the
   obstruction persists along the whole candidate branch, or (b) a
   different branch/realization where second-order integrability holds.
   The (M_T) tetrahedral branch audit exists
   (`VESICA_JITTERBUG_HEUREKA_TETRAHEDRAL_BRANCH_MT_AUDIT_2026-12-03.md`)
   but its second-order test has not been reported.
2. **The map `F` itself**: no canonical map `Q_64TG→Q_JB` has been
   defined — the incidence/homotopy data exist but the configuration-
   space morphism does not. This is a definition problem, not a
   computation.
3. **Engineering closure**: collisions, panel thickness, tolerances —
   explicitly deferred; requires physical parameters (excluded by #764
   for coil/RL, and generally data-limited).

## Epistemic classification

| claim | status |
|---|---|
| rank-113 Jacobian, mobility-1 tangent on (M_O) branch | NUMERICALLY VERIFIED (5 poses, CI green) |
| second-order obstruction at Case-3 static lift | NUMERICALLY VERIFIED (stable under step refinement; local, not global) |
| existence of smooth dynamic immersion | **OBSTRUCTED locally / OPEN globally** |
| `F: Q_64TG→Q_JB` definition | OPEN — not yet defined |
| collision/orientation/multiplicity audit | OPEN — needs physical parameters |

## Recommendation for #401 closure

Per issue #764 rules, a *demonstrated obstruction* can close an issue
only if the maintainer accepts the negative result. The honest status:
**local obstruction proved; global question open; `F` undefined**. The
minimal next computation with real value: run the same second-order
test on the (M_T) tetrahedral branch and at additional (M_O) poses to
map the obstruction's extent — cheap (existing machinery), high
informative value.
