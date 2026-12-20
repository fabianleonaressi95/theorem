# Binocular Q6: ambient product versus geometric image

**Status:** exact finite product-space identity; numerical common-stimulus image audit.
**Epistemic labels:** `EXACT`, `NUMERIC`, `CONDITIONAL`, `OPEN`.

## 1. The distinction that must not be suppressed

Let (X) be a common target-point domain and let the two eye encoders be
(T_L:X\to\mathbb F_2^3) and (T_R:X\to\mathbb F_2^3). The binocular
encoding under one and the same target point is the diagonal/common-input map

[
D:X\to\mathbb F_2^3\times\mathbb F_2^3,
\qquad D(P)=(T_L(P),T_R(P)).
]

Its image is (D(X)). It is not automatically the Cartesian product of the
marginal images (T_L(X)\times T_R(X)).

The previous Vesica binary-completion audit reports, for C1 sphere membership:

- 8 distinct 3-bit patterns for the left channel on the sampled grid;
- 8 distinct 3-bit patterns for the right channel on the sampled grid;
- only 12 distinct paired patterns ((T_L(P),T_R(P))) when both channels
  are evaluated at the **same** sampled point (P).

Thus the marginal product has 8×8=64 possible pairs, but the measured
common-stimulus image contains 12 of them. The 12/64 figure is **NUMERIC**:
it belongs to the specified 10,625-point grid, not a theorem about every
continuous target domain or every experimental ensemble.

## 2. What is exactly true

If instead the model has two independently selectable inputs (P_L\in X_L)
and (P_R\in X_R), define

[
(T_L\times T_R)(P_L,P_R)=(T_L(P_L),T_R(P_R)).
]

If each component map is surjective onto (mathbb F_2^3), then the product
map is surjective onto (mathbb F_2^6). This is the ordinary product-map
theorem. It requires the product input domain (X_L\times X_R), not the
diagonal restriction (P_L=P_R=P).

The finite audit checks the 64-element codomain and its 8×8 product
enumeration exactly. The source grid's per-eye pattern counts and 12 paired
states are imported as reported finite numerical data and are not upgraded
to a continuous surjectivity theorem.

## 3. Consequence for the Vesica–Fano–Q6 diagram

The algebraic identity
[
\mathbb F_2^3\times\mathbb F_2^3=\mathbb F_2^6
]
and the partition (1+7+7+49=64) remain **EXACT**.

The claim that the common-stimulus Vesica geometry reaches every one of
those 64 states remains **OPEN**. In the existing grid audit, only 12 paired
states were observed for C1. Eye-specificity witnesses prove that the two
C1 predicates are not identical as functions, but do not prove joint
surjectivity.

A physically meaningful route to all 64 states would need either:
1. a justified independent-input protocol for the two channels, with
   independent control of (P_L) and (P_R); or
2. a proof that the common-input map (D) is surjective on the actual
   admissible stimulus domain.

Neither follows from (8\times8) alone.

## 4. Commutative-square criterion

For independent inputs, the square is

[
\begin{array}{ccc}
X_L\times X_R & \xrightarrow{\ T_L\times T_R\ } &
\mathbb F_2^3\times\mathbb F_2^3\\
\downarrow && \downarrow\\
\text{independent channel data} && Q_6
\end{array}
]

and surjectivity follows only if both channel maps are surjective.

For a common target, the map is instead (D(P)=(T_L(P),T_R(P))).
Replacing (D(X)) by (T_L(X)\times T_R(X)) silently changes the domain
and is not a commutative diagram.

## 5. Epistemic ledger

- **EXACT:** the ambient product has 64 states; the product of two
  surjective maps is surjective on the product domain.
- **NUMERIC:** the cited C1 grid has 8 marginal patterns per eye and 12
  observed common-input pairs out of 64.
- **CONDITIONAL:** 64-state reachability under independently controllable
  eye inputs, provided the independent-input model is physically justified.
- **OPEN:** surjectivity of the common-input Vesica map on a realistic
  admissible stimulus domain; physiological interpretation of C1.

## 6. Two-circle independent-input model (new geometric construction)

A minimal explicit model for independently selectable binocular inputs uses two
separate unit circles:

\[
C_L:S^1\ni\theta_L\mapsto(\cos\theta_L,\sin\theta_L),\qquad
C_R:S^1\ni\theta_R\mapsto(\cos\theta_R,\sin\theta_R).
\]

The input space is the product torus \(C_L\times C_R\cong S^1\times S^1\).
The angles are independent variables; there is no diagonal constraint
\(\theta_L=\theta_R\). Divide each circle into eight half-open arcs
\(I_k=[2\pi k/8,2\pi(k+1)/8)\), for \(k=0,\ldots,7\), and encode arc
\(I_k\) by the three-bit binary expansion of \(k\). Then the product
partition has exactly \(8\cdot8=64\) cells, naturally labelled by
\(\mathbb F_2^3\times\mathbb F_2^3=Q_6\).

**Status:** EXACT_CONSTRUCTION for the abstract product-circle partition.
This proves that two independently controlled circular parameters can carry
all 64 labels under the stated eight-sector encoding. It does **not** show
that the original common-target Vesica map has 64 states, that C1 sphere
membership is constant or varying in the required way on these circles, or
that the visual system physiologically supplies two independent inputs.
The 8-sector coding is an explicit coordinate construction, not a derived
neural code. The earlier C1 common-input result remains NUMERIC (12/64 on
the sampled grid), and its continuous reachability remains OPEN.

The next geometric identification still needed is to place \(C_L,C_R\) in
the original Vesica/Vieth–Müller configuration with centers and radii fixed
by the existing optical definitions, then test whether the induced eye maps
really realize the eight labels without inserting an arbitrary coding rule.


## 7. Gray coding: the toroidal grid inside the Q6 hypercube

Use the cyclic three-bit Gray sequence

[
000, 001, 011, 010, 110, 111, 101, 100.
]

Every consecutive pair differs in exactly one bit, including the wraparound
pair (100\to000). This is the property needed to encode the cyclic
adjacency of eight sectors; ordinary binary counting fails at the
(7\to0) boundary.

Label the vertices of the product grid by
[
v_{ij}=\bigl(g_i,g_j\bigr)\in\mathbb F_2^3\times\mathbb F_2^3,
\qquad i,j\in\mathbb Z/8\mathbb Z,
]
where (g_i) is the (i)-th Gray word. The 1-skeleton is the toroidal
grid (C_8\square C_8): it has 64 vertices, 128 undirected edges, and
degree 4 at every vertex. Since each Gray-cycle step flips one bit in
exactly one three-bit block, every grid edge is an edge of the six-cube
hypercube (Q_6).

The full (Q_6) graph has 64 vertices, 192 undirected edges, and degree 6.
Consequently the toroidal grid is an **exact spanning subgraph** of (Q_6),
with 128 of its 192 edges; 64 Q6 edges are not used by this particular
toroidal cellulation. Thus the two graphs share the same 64 labelled
vertices but are not the same graph.

The product CW structure on (S^1\times S^1), with eight 0-cells and
eight 1-cells on each factor, has
[
(V,E,F)=(64,128,64),\qquad \chi=64-128+64=0,
]
and torus Betti numbers ((b_0,b_1,b_2)=(1,2,1)). Keep the cell dimensions
separate: the 64 vertices, 128 edges, and 64 square faces are different
sets of cells. The 64 Q6 labels can index the 64 product sectors/faces,
but equal cardinality does not identify faces with vertices.

**Audit status:** the Gray-cycle adjacency, graph counts, spanning-subgraph
inclusion, Euler characteristic, and torus Betti numbers are exact
combinatorial/topological facts. The audit script is
`scripts/audits/q6_torus_gray_code_audit.py`; its JSON output is
`audits/Q6_TORUS_GRAY_CODE_AUDIT.json`. The finite checks were independently
recomputed during preparation, but the committed script has not yet been
run in a repository CI job.

## 8. Literature bridge: Adiprasito and Giesler (carefully delimited)

### Adiprasito

Karim Adiprasito, *Combinatorial Lefschetz Theorems Beyond Positivity*,
[arXiv:1812.10454](https://arxiv.org/abs/1812.10454), Theorem 9.2, gives
generic Lefschetz/duality statements for face rings associated with
triangulated manifolds under the theorem's hypotheses. For a chosen
triangulation of a two-dimensional torus, the dimension convention is
(d-1=2), hence (d=3), and the relevant range in the theorem is
(k=0,1).

This suggests a legitimate next algebraic step: choose and document a
rational triangulation of the torus, construct its face ring and an
Artinian/socle reduction, then check the hypotheses and the Lefschetz maps.
The theorem is **not** itself a theorem about the present Q6 graph, the
binocular encoding, or the Vesica optical realization. No application has
yet been carried out here.

### Giesler

Julius Giesler, *Jacobian rings and the infinitesimal Torelli Theorem*,
[arXiv:2601.17765](https://arxiv.org/abs/2601.17765), concerns nondegenerate
hypersurfaces in algebraic tori, Jacobian rings, Hodge-theoretic data, and
period-map/Torelli questions. The real product torus can be embedded in the
complex algebraic torus by
[
S^1\times S^1\hookrightarrow(\mathbb C^*)^2,
\qquad (e^{i\theta_L},e^{i\theta_R})\mapsto
(e^{i\theta_L},e^{i\theta_R}).
]
But this inclusion alone does not give a Giesler-type hypersurface problem.
Such a bridge would require an explicitly specified Laurent polynomial
(f(z_L,z_R)), its nondegeneracy conditions, and an analysis of the
resulting hypersurface, Jacobian ring, and relevant Hodge/period data.

**Literature status:** Adiprasito supplies a possible face-ring/Lefschetz
framework after a triangulation is fixed; Giesler supplies a possible
Jacobian/Hodge framework after a Laurent hypersurface is specified. These
are research directions, not imported proofs of the Q6 or optical claims.
