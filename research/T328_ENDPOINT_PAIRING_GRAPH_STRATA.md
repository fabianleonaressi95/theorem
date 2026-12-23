# T328 — Graph strata of the 64 tetrahedral endpoint pairings

**Epistemic status: EXACT_COMBINATORIAL.**

T325 found two possible perfect matchings at each of the six tetrahedron-edge midpoints, hence 64 endpoint pairing assignments. T326/T327 classified their natural oriented (S_4)-action into 11 orbits. T328 now converts each assignment into its labelled panel–DAP incidence graph.

## Graph model

- The eight panel labels are vertices ((F_i,b)), with four tetrahedron faces and branch label (b\in\{0,1\}).
- Each of the six edge midpoints contributes two DAP vertices, one for each pair in the selected perfect matching.
- Each DAP is incident with the two panels it joins.

Thus every assignment gives an incidence graph with 8 panel vertices, 12 DAP vertices, and 24 panel–DAP incidence edges. Every panel has degree 3 and every DAP has degree 2.

## Exact classification

Exhaustive enumeration of all 64 bitstrings gives:

| Incidence-graph type | Assignments | Components | Cycle rank |
|---|---:|---:|---:|
| Connected: 8 panels, 12 DAPs | 56 | 1 | 5 |
| Two components, each with 4 panels and 6 DAPs | 8 | 2 | 3 per component; 6 total |

The cycle rank is (E-V+c) for the bipartite panel–DAP incidence graph. In the connected case this is (24-20+1=5). In the disconnected case it is (24-20+2=6), split as (12-10+1=3) in each component.

The 8 disconnected assignments are preserved as a subset by the natural (S_4) action. The 64 assignments still decompose into 11 (S_4)-orbits, with orbit-size histogram (1^2,3^2,4^2,6^2,12^3). The audit checks graph invariance under all (64\times24=1536) assignment/permutation actions.

## Interpretation

This is a useful refinement of the endpoint ambiguity: not all 64 pairings have the same incidence connectivity. There are 56 connected incidence patterns and 8 patterns splitting into two four-panel components.

The disconnected patterns are not thereby ruled out, nor are the connected patterns thereby physically realized. Graph connectivity is a necessary combinatorial descriptor, not a rigid-body compatibility test.

## Scope and next obstruction

**Proved by finite exhaustive enumeration:** the degree data, component stratification, cycle ranks, and (S_4)-invariance stated above.

**Not proved:** realizability of any particular pairing as a limiting 20-body configuration; endpoint Jacobian rank; nonlinear integrability; a finite path connecting (M_T) to (M_O).

The next genuinely kinematic step is to construct the endpoint poses and hinge frames for the continuation pairing and compute the corresponding 120-by-120 constraint Jacobian, then compare its kernel with the one-sided (M_T) limit. The alternative pairings must be treated separately rather than silently identified with that continuation.
