# Morfodinamica Quantistica — quantum geometry modules

This directory records the mathematical bridge from discrete combinatorial structures to quantum-geometric spin networks. Each module distinguishes exact representation-theoretic results, numerical checks, model-dependent constructions, and open physical identifications.

## Current scope

- **MQ-002 — Four-valent spin-1/2 quantum tetrahedron:** exact dimension and explicit basis of the SU(2)-invariant intertwiner space.
- **MQ-003 — One-link gluing of two quantum tetrahedra:** invariant contraction, shared-spin/area matching, and the distinction between area matching and shape matching.
- **MQ-005 — RGS–QLG bridge:** intentionally not asserted here. It requires an identified RGS cellular complex, a dual graph, face labels, orientations, and an explicit map to SU(2) representation data.
- **MQ-006 — Q6 singular FEEC refinement:** exact square-grid subdivisions of the Q6 2-skeleton, integer incidence matrices, positive reference inner products, and finite-dimensional Hodge Laplacians. Continuum and Mosco convergence remain OPEN.

## Records

- [MQ-002 mathematical note](foundations/MQ-002-quantum-tetrahedron.md)
- [MQ-003 mathematical note](foundations/MQ-003-quantum-tetrahedron-gluing.md)
- [MQ-006 mathematical note](foundations/MQ-006-q6-singular-feec-refinement.md)
- [MQ-T002 — dimension of the four-valent spin-1/2 intertwiner space](../theorems/MQ-T002-four-valent-spin-half-intertwiner-dimension.md)
- [MQ-T003 — invariant one-link gluing](../theorems/MQ-T003-invariant-one-link-gluing.md)
- [Reproducible audit MQ-002/MQ-003](../scripts/audit_mq002_mq003.py)
- [Reproducible Q6 singular FEEC refinement audit](../scripts/audit_q6_singular_feec_refinement.py)
- [MQ-006 regression tests](../tests/test_q6_singular_feec_refinement.py)
- [Machine-readable MQ-002/MQ-003 results](../results/mq002_mq003.json)

## Evidence policy

The dimension-two statement is an exact SU(2) representation-theoretic theorem. The explicit matrices and contraction checks are finite-dimensional computational audits. A spin-network contraction is not, by itself, a proof of a classical shape-matched Regge geometry, nor does the four-qubit NMR experiment establish a complete theory of quantum gravity.

The MQ-006 incidence identities and cell counts are exact integer/combinatorial checks. Its base-level Betti numbers are checked by finite-dimensional matrix ranks. The default Hodge weights are algebraic reference weights, not geometric mass matrices. No continuum FEEC, Mosco, resolvent, or spectral convergence claim is made.
