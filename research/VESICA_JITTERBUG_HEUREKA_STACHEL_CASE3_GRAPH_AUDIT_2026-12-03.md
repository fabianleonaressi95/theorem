# Stachel HEUREKA Case 3: exact graph quotient and mechanical-lift gate

**Date:** 3 December 2026  
**Status:** source-derived graph identifications formalized; numerical graph rank and mechanical mobility remain open.  
**Baseline:** PR #716 merge commit `8ba6f6ac532873abedcb9f6a34ffb2c1fe64a9c0` on `heureka-finite-transport-audit-2026-12-03`.

## 1. Primary source and exact statement

H. Stachel, “The HEUREKA-Polyhedron,” *Colloquia Mathematica Societatis János Bolyai* 63, *Intuitive Geometry* (1994), pp. 447–459, p. 458, Case 3. Author-hosted source: <https://www.geometrie.tuwien.ac.at/stachel/060_Heureka.pdf>.

Stachel assumes the coincidence (K_{145}=K_{123}). Completing the quadrangle with (K_{124}) and (K_{246}) yields (Q_2=Q_4), hence (K_{236}=K_{456}). The quadrangle (Q_6) collapses and (Q_3=Q_5). He then permits an additional collapse of (Q_2), (Q_3), or both.

The paper's conclusion is deliberately two-level:
- the **spherical graph** allows a two-parametric motion;
- no corresponding motion of the **HEUREKA polyhedron** had been found;
- Stachel conjectures that (M_O) and (M_T) may be the only motions realizable by the polyhedron.

The first statement must not be silently promoted to the second.

## 2. Implemented exact quotient

`scripts/audit_vesica_jitterbug_stachel_case3_graph.py` records the named knot identifications and quadrangle equivalences, then enumerates all four source-described cases:

| Scenario | Collapsed quadrangles |
|---|---|
| Primary Case 3 | (Q_1,Q_6) |
| Additional (Q_2) collapse | (Q_1,Q_2,Q_4,Q_6) |
| Additional (Q_3) collapse | (Q_1,Q_3,Q_5,Q_6) |
| Both additional collapses | (Q_1,ldots,Q_6) |

The named-knot quotient records (K_{145}sim K_{123}) and (K_{236}sim K_{456}). The quadrangle quotient records (Q_2sim Q_4) and (Q_3sim Q_5).

These are **symbolic consequences of the text**, not a reconstructed complete graph embedding.

## 3. Why no Jacobian rank is reported yet

The paper defines the spherical framework globally as eight knots and twelve equal-length bars, with six spherical quadrangles. The Case 3 paragraph gives some identifications, but does not print a complete ordered endpoint list for all twelve bars or the complete ordered boundary incidence of all six quadrangles.

A rank calculation based on an invented completion would be non-reproducible. More importantly, even a correct spherical-graph Jacobian would only test the graph-level motion. It would not establish that the normals lift to eight labelled panel poses satisfying the DAP constraints.

The current audit therefore reports:
- graph two-parameter mobility: **LITERATURE-REPORTED, NOT RECOMPUTED**;
- graph Jacobian rank: **OPEN**;
- full 20-body / 24-revolute Jacobian rank in Case 3: **OPEN**;
- second-order compatibility: **OPEN**;
- finite two-parameter HEUREKA motion: **NOT ESTABLISHED**.

## 4. Data required to complete the numerical test

The next implementation gate is explicit and finite:

1. Transcribe the full ordered endpoint incidence of the 12 spherical bars from Stachel's figures/notation.
2. Transcribe the ordered boundary incidence of (Q_1,ldots,Q_6), including the quotient identifications.
3. Define the eight panel-normal labels and their correspondence with the spherical knots.
4. Construct a candidate lift from each spherical state to all eight labelled rigid-panel poses.
5. Express each DAP attachment point and oriented revolute axis in its incident body's local frame.
6. Assemble the full nonlinear constraint map and its Jacobian; compare the nullity with the six global (SE(3)) modes.
7. For any candidate second internal tangent, test second-order compatibility and then finite continuation.

A mechanical two-DOF claim requires a full Jacobian nullity of at least eight at a regular lifted state (six rigid motions plus two internal directions), followed by integrability/continuation checks. A rank drop at a singular configuration alone is insufficient.

## 5. Epistemic ledger

| Claim | Status |
|---|---|
| (K_{145}=K_{123}), (Q_2=Q_4), (K_{236}=K_{456}), (Q_6) collapses, (Q_3=Q_5) | **LITERATURE-SUPPORTED; SYMBOLICALLY FORMALIZED** |
| Optional collapse of (Q_2), (Q_3), or both | **LITERATURE-SUPPORTED; CASES ENUMERATED** |
| Spherical graph has two-parametric motion | **LITERATURE-REPORTED; NOT NUMERICALLY RECOMPUTED** |
| Numerical spherical graph rank/nullity | **OPEN** |
| Second internal DOF of the full HEUREKA mechanism | **NOT ESTABLISHED** |
| Finite two-parameter rigid-panel motion | **NOT ESTABLISHED** |

## 6. Reproduction

```bash
python scripts/audit_vesica_jitterbug_stachel_case3_graph.py --all-scenarios
python -m unittest tests.test_vesica_jitterbug_stachel_case3_graph -v
```

The tests verify only the exact quotient bookkeeping and the guard against promoting graph mobility to mechanical mobility. They do not claim a numerical kinematic result.
