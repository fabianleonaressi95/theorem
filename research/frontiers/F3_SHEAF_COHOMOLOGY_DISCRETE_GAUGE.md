# F3 — Sheaf cohomology and discrete gauge theory

**Status:** mathematical interface proposal, motivated by a linked preprint; no RGS sheaf model is yet constructed.

## Source motivation

The supplied group scrape links [arXiv:2609.31541](https://arxiv.org/abs/2609.31541), described as unifying Sipser–Spielman codes and Dijkgraaf–Witten gauge theories using sheaf cohomology, with a twisted sheaf gauge theory and non-Abelian D4 topological order. The paper's exact definitions and theorem hypotheses must be checked before reproducing its claims.

## Basic sheaf data

Let X be a topological space or a specified finite poset/cell complex. A sheaf F assigns:
- an object F(U) to each open set (or chosen local region) U;
- restriction maps F(U)→F(V) for V⊆U;
- identity and composition compatibility.

For a finite cell/poset model, local sections and restriction maps can be represented by finite modules and matrices. The resulting cochain complex computes a chosen sheaf-cohomology model only when the construction and resolution are specified.

## Discrete gauge interpretation

A local gauge field is assigned to cells/edges with a declared structure group G. Gauge transformations act at vertices or local patches. Plaquette/face data encode curvature or holonomy. A sheaf formulation can organize local data and compatibility conditions, but it does not by itself define a gauge theory action or a topological order.

## Proposed Q6 construction

1. Choose a cover or finite poset of Q6 cells.
2. Assign a coefficient module or representation to each local region.
3. Specify every restriction map and verify functorial composition exactly.
4. Build the associated cochain complex and verify δ²=0.
5. Define a gauge group action and prove restriction maps are equivariant.
6. Identify cocycles, coboundaries, and gauge-equivalence classes.
7. Only then add a lattice action (for example a finite-group gauge action) and calculate partition functions or excitations.

## Required controls

- Constant sheaf: recover expected ordinary cohomology in a benchmark case.
- Trivial gauge group: recover the untwisted cochain construction.
- Small finite groups: enumerate gauge orbits exactly.
- Non-Abelian test: verify conjugation and face-holonomy conventions on explicit examples.
- Compare sheaf cohomology with independently constructed cellular cohomology where hypotheses permit.

## RGS correspondence: open

**RGS-HYPOTHESIS:** Q6 local-to-global structure could support a sheaf model for PSU–Anti-Twin sectors.

No sheaf, local coefficient system, D4 action, or non-Abelian topological order is inferred from current RGS data. Local modules, restrictions, gauge action, and observable invariants must be constructed explicitly.

## Deliverables

A finite Q6 site/face cover, restriction matrices, exact cochain audit, gauge-orbit enumeration, and comparison table against the source paper.
