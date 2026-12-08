# Q6 fundamental-group presentation: review package for Derek Holt

**Date:** 8 December 2026  
**Repository baseline:** `main`, with the exact presentation construction recorded in merged PR [#1123](https://github.com/fabianleonaressi95/theorem/pull/1123).  
**Purpose:** request an independent review of the cellular presentation, the GAP implementation, and the appropriate standard for a reproducible computational certificate.  
**Status:** the topological triviality statement is exact under the canonical cubical-incidence identification stated below. The GAP script constructs the presentation and checks counts; an execution log and an independent Tietze/rewriting certificate are not currently claimed.

## 1. Scope: which complex is under discussion?

Let (X=[0,1]^6) with its standard cubical cell structure, and let (X^{(2)}) be its 2-skeleton. Its f-vector is
[
(f_0,ldots,f_6)=(64,192,240,160,60,12,1).
]
Thus (X^{(2)}) has 64 vertices, 192 edges and 240 square faces. The Q6 vertex labels may be read as six binary line coordinates, equivalently as a pair of three-bit trigrams. The latter labelling does not change the canonical cubical incidence structure.

The conclusion below depends on the **actual incidence and attaching maps** being those of the standard cubical 6-cube. The three counts (64,192,240), by themselves, do not determine the fundamental group of an arbitrary 2-complex.

## 2. Exact topological conclusion

The full cube (X) is contractible, so (pi_1(X)=1). Attaching cells of dimension at least three does not change the fundamental group. Since (X) is obtained from (X^{(2)}) by attaching 3-, 4-, 5- and 6-cells, the inclusion induces an isomorphism
[
pi_1(X^{(2)})\congpi_1(X)=1.
]
Therefore
[
\boxed{\pi_1(X^{(2)})=1.}
]

This is an exact topological proof. It does not depend on GAP, KBMAG, a rewriting-system termination result, or a numerical computation.

The 1-skeleton is the connected 6-cube graph. Its fundamental group is free of rank
[
|E|-|V|+1=192-64+1=129,
]
so (pi_1(X^{(1)})\cong F_{129}). Filling the 240 square faces imposes the face-boundary relations and yields the trivial group.

The vertex-translation group ((\mathbb Z/2\mathbb Z)^6) is a symmetry group acting simply transitively on the vertices. It is **not** the fundamental group of either the graph or its square-filled 2-skeleton.

## 3. Explicit spanning-tree presentation

Vertices are represented by integers (0,ldots,63), with bit (i) representing coordinate (i). Choose root (0) and the tree parent
[
p(v)=v-2^{\lfloor\log_2 v\rfloor},\qquad v\ne0.
]
These 63 parent edges form a spanning tree. The remaining 129 edges give generators (x_e).

For every pair of coordinate directions (i<j), and every choice of the other four bits, the corresponding square has oriented boundary
[
v\to v+2^i\to v+2^i+2^j\to v+2^j\to v.
]
Replacing tree edges by the identity, non-tree edges by their generators, and reversed edges by inverse generators gives one relator per square. Hence
[
\pi_1(X^{(2)})=
\langle x_1,\ldots,x_{129}\mid r_1,\ldots,r_{240}\rangle.
]

No relations (x_i^2=1) are imposed. These generators are based loop generators arising from non-tree edges after collapsing the chosen spanning tree; they are not the six coordinate translations.

The canonical GAP construction is already in:
- `computations/q6_fundamental_group_presentation.g`
- `research/Q6_FUNDAMENTAL_GROUP_HOLONOMY_KBMAG_2026-12-08.md`

The script checks the counts 64, 192, 63, 129 and 240 and constructs the finitely presented group. It explicitly does **not** claim to run a simplifier or produce a Tietze certificate.

## 4. What is being requested from Derek?

We would value a focused review in four parts.

### A. Presentation correctness

1. Is the spanning-tree choice and edge orientation implemented consistently?
2. Does each of the 240 coordinate squares appear exactly once?
3. Are the boundary words correctly reduced after collapsing the tree?
4. Are there any GAP-specific pitfalls in the construction of the free group and quotient?

### B. Computational certification

The topological argument already proves triviality. The computational question is therefore one of independent reproducibility and auditability:

1. Is it useful to run a GAP simplification of the 129-generator, 240-relator presentation as a secondary check?
2. If a simplifier returns a trivial presentation, what exact output and transformation trace should be retained?
3. Can the transformations be replayed independently, or should a certificate be expressed as a sequence of elementary Tietze moves?
4. Would KBMAG add meaningful independent evidence here, or would it be redundant given the direct topological proof?

We do not claim that `SimplifiedFpGroup` has already reduced this presentation to the trivial presentation. Nor do we claim that a KBMAG certificate has been generated. These are possible verification tasks, not completed results.

### C. Independent implementation

Would you recommend a second implementation, independent of the current GAP script, that reconstructs the spanning tree, enumerates all square boundaries, and compares the resulting presentation data? If so, which invariants or canonical encodings would make the comparison most useful?

### D. The more interesting adjacent problem: connection holonomy

For arbitrary edge transports (U_e\in G), the 129 non-tree edges determine a representation of the graph fundamental group
[
\rho_U:F_{129}\longrightarrow G.
]
A square boundary word evaluates to a plaquette holonomy (H_f\in G).

For a general curved discrete connection, (H_f) is not required to be the identity: it is curvature data, not a relator imposed on the connection. If every square holonomy is the identity, the representation factors through (pi_1(X^{(2)})=1), and the flat connection is gauge-trivial on this simply connected carrier.

This distinction suggests a separate and potentially richer problem: identify and certify the exact subgroup generated by the 129 fundamental-cycle transports for a specified exact edge connection. Approximate floating-point SU(2) matrices alone do not define an exact abstract presentation. An exact algebraic matrix group and its relations would have to be established first.

## 5. Requested deliverables

A useful outcome of the review would be:

1. a short mathematical review of the presentation construction;
2. any corrections to the GAP script;
3. a recommended reproducibility standard for a computational cross-check;
4. if worthwhile, an independently replayable simplification record;
5. advice on whether the connection-holonomy subgroup is a better target for KBMAG than the already topologically trivial fundamental group.

## 6. Epistemic status

| Claim | Status |
|---|---|
| Standard cubical 6-cube f-vector and cell counts | Exact |
| (pi_1(X^{(1)})\cong F_{129}) | Exact |
| (pi_1(X^{(2)})=1), for the canonical cubical 2-skeleton | Exact, by contractibility and cellular attachment |
| 129-generator / 240-face-relator presentation algorithm | Implemented in GAP source; count checks are in the script |
| GAP script executed in a recorded environment | Not yet evidenced in this review package |
| GAP Tietze reduction trace to the trivial presentation | Not yet produced |
| Independent KBMAG certificate | Not yet produced; may be unnecessary for the topological claim |
| Exact group generated by a specified PSU–Anti-Twin relative connection | Open until exact link/frame data and relations are supplied |

## 7. Collaboration proposal

The request is intentionally narrow. We are not asking for a general endorsement of Q6 or of its physical interpretation. We would appreciate your independent assessment of one finite cellular presentation and the best computational standards for auditing it. If that review is positive, a second phase could investigate exact connection-holonomy groups, where computational group theory may contribute a genuinely new classification.

I would be glad to share the GAP source and discuss the construction in a short technical meeting.

Best regards,  
Fabian
