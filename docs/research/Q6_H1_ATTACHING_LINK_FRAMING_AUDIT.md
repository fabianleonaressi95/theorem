# H1 — Geometric attaching link and framing: exact status and construction contract

**Date:** 2026-12-15  
**Scope:** extension of T167 using the deterministic attaching words of T168.  
**Status:** exact combinatorial input verified; geometric link and Q6-induced integer framings remain OPEN. This document is a construction contract and an obstruction audit, not a claim that H1 is complete.

## 1. Fixed input (T167–T168)

Let (G=Q_6^{(1)}) be the 1-skeleton of the six-cube and let (X=Q_6^{(2)}) be its square 2-skeleton. The T167 4D 0/1-handlebody (H^{(1)}) has one 0-handle and 129 1-handles, so its spine is (G) and
[
pi_1(H^{(1)})cong F_{129},qquad H_1(H^{(1)};mathbb Z)congmathbb Z^{129}.
]
Its boundary (Y=partial H^{(1)}) is a connected oriented 3-manifold. With the standard boundary-connected-sum model,
[
Ycong#^{129}(S^1	imes S^2),qquad H_1(Y;mathbb Z)congmathbb Z^{129}.
]

T168 fixes, without ambiguity:
- the lexicographic BFS tree with 63 edges;
- the 129 oriented chord generators;
- the 240 oriented square attaching words (w_1,ldots,w_{240}) in (F_{129});
- the exact chain ranks (operatorname{rank}partial_1=63), (operatorname{rank}partial_2=129), and (operatorname{rank}H_2(X)=111).

The words specify free homotopy classes of loops in (Y) after choosing the spine/handlebody identification. They do not specify embeddings of those loops.

## 2. What follows geometrically, and what does not

### Proposition H1.1 — disjoint embedded representatives exist

For any finite list of free homotopy classes of loops in a smooth 3-manifold, there are pairwise disjoint smooth embedded circle representatives, after choosing representatives and making general-position perturbations.

**Reason.** A generic map from a finite disjoint union of circles into a 3-manifold is an immersion with no self-intersections and no intersections between distinct components: the expected dimension of a double-point set is (1+1-3<0). A sufficiently close perturbation preserves each free homotopy class. A PL version follows after choosing a triangulation and a sufficiently fine subdivision.

**Classification:** PROVED as an existence statement. It is not an explicit polygonal link, does not determine isotopy classes, and does not compute coordinates in a triangulation of (Y).

### Proposition H1.2 — a word does not determine a framing

For an embedded oriented circle (Ksubset Y), its oriented normal 2-plane bundle is trivial because every oriented real rank-two vector bundle over (S^1) is trivial. Homotopy classes of its framings form a torsor for
[
[S^1,SO(2)]congpi_1(SO(2))congmathbb Z.
]
Thus a free homotopy word alone cannot select an integer framing. Distinct integer twists give distinct framing classes while leaving the underlying attaching word unchanged.

**Classification:** PROVED. A zero framing assigned by convention is not a Q6-derived framing.

## 3. Linking-number caution

The boundary (Ycong#^{129}(S^1	imes S^2)) has free first homology of rank 129. A component representing a nonzero class in (H_1(Y;mathbb Z)) is not null-homologous. The ordinary integer linking number of two components is therefore not automatically defined by the usual bounding-chain formula.

Before reporting a (240	imes240) integer linking matrix, the construction must specify one of the following, with its hypotheses:
1. a surgery stage or quotient in which the relevant classes become null-homologous;
2. chosen bounding 2-chains, together with a proof that the resulting intersections are independent of choices;
3. an appropriate equivariant/intersection pairing in a specified covering or coefficient system.

A numerical matrix without this definition is not an invariant certificate.

## 4. A reproducible geometric route (not yet executed)

The required construction is split into deterministic substeps.

### H1-A — triangulated ambient boundary

1. Publish an explicit PL handle model for (H^{(1)}): one 0-handle and 129 labelled 1-handles, with fixed attaching disks and orientations.
2. Derive and publish a finite triangulation (K_Y) of its boundary (Y), including the face identifications and an orientation.
3. Publish the simplicial map from the T168 graph spine to (H^{(1)}), and the chosen collar/push-off data taking loop representatives into (Y).

**Gate:** every simplex and identification must be reproducible from integer/rational data; the resulting (Y) must pass manifold-link and homology checks.

### H1-B — 240 disjoint polygonal curves

For each T168 word (w_i):
1. construct a based edge loop in the fixed spine using the labelled 1-handles;
2. push it through the fixed collar to a PL loop in (K_Y);
3. apply a deterministic relative PL general-position procedure, with lexicographic tie-breaking, to obtain an embedded polygonal circle (K_i);
4. subdivide until the 240 circles are pairwise vertex-disjoint and have no intersecting simplices;
5. record the simplicial cycle, its orientation, and a word-recovery certificate in (pi_1(H^{(1)})).

**Gate:** exactly 240 embedded components; all pairwise disjoint; every component maps to its assigned T168 word. The algorithm must output the actual vertex/simplex lists, not only assert that general position is possible.

### H1-C — ambient framing and integer coefficient

An integer framing can be made reproducible only after fixing a reference trivialization. One valid route is:
1. construct and publish an explicit oriented PL/smooth parallelization (	au) of (TY) (existence of a parallelization for an oriented 3-manifold is not itself a canonical choice);
2. fix a metric or a combinatorial orthonormalization rule;
3. along each (K_i), use (	au) and the oriented tangent to construct a reference normal 2-frame by a declared deterministic rule;
4. specify the attaching framing as a section of the normal circle bundle and compute its winding relative to that reference frame.

The output integer is relative to the published (	au) and rule. It is not an absolute invariant independent of the chosen ambient parallelization. If the intended physics supplies a preferred coframe/Cartan field, that field may replace (	au), but it must be constructed independently and its gauge dependence audited.

**Gate:** 240 explicit normal sections and 240 integer winding certificates. No integer is to be filled in until the corresponding curve and reference framing exist.

## 5. Exact checks after the link is constructed

The implementation must provide:
- word recovery for all 240 components;
- pairwise disjointness in (K_Y);
- normal-bundle triviality and explicit framing section for every component;
- integer winding computed from the actual section, with a second independent implementation or exact combinatorial certificate;
- a correctly defined linking/intersection object, only where its hypotheses hold;
- the boundary homology after all 240 framed 2-handle surgeries;
- the resulting handle-chain complex and homology, compared against the T167 spine values.

A change of triangulation, collar, ambient parallelization, or local perturbation must be recorded as a change of auxiliary data. Invariance claims require explicit comparison maps.

## 6. H1 status ledger

| Item | Status |
|---|---|
| 64 vertices, 192 edges, 63 tree edges, 129 chord generators | **EXACT_CERTIFICATE** (T168) |
| 240 deterministic square words | **EXACT_CERTIFICATE** (T168) |
| (operatorname{rank}_{mathbb Q}partial_2=129), (H_2(X)=mathbb Z^{111}) | **EXACT_CERTIFICATE** (T168) |
| Existence of pairwise disjoint embedded representatives in (Y) | **PROVED** (general position; nonconstructive) |
| Explicit triangulation of (Y) and 240 polygonal components | **OPEN** |
| Q6-canonical framings | **OPEN** |
| Framing relative to a chosen explicit ambient parallelization | **OPEN** until constructed and computed |
| Ordinary integer linking matrix for all components | **NOT DEFINED automatically**; homology hypotheses must first be checked |
| Boundary homology after the 240 surgeries | **OPEN** |
| Extension to the 160 three-strata and 60 four-strata | **H2 OPEN** |

## 7. Decision

H1 is not completed by T168's word list or by the abstract general-position existence argument in T167. The next valid deliverable is the explicit triangulated boundary model and the 240 polygonal link. Only then can a geometric normal framing be calculated.

The construction must preserve the distinction between:
- combinatorial input (T168 words);
- geometric realization (embedded link);
- auxiliary reference structure (triangulation, collar, parallelization);
- integer framing (winding relative to that reference);
- topological output (surgery boundary and homology).

No framing values, linking entries, or H1 completion status are asserted in this document.
