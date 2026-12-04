# Q6 / hexagram bridge to the 64-tetrahedron IVM construction

**Status:** exact combinatorial proposal plus geometric hypothesis; no tetrahedron-to-state assignment has yet been source-verified.
**Date:** 2026-12-04
**Related PR:** #847, Haramein 64-tetrahedron field and discrete Cartan bridge.

## 1. The nontrivial common structure

Q6 has vertex set
\[
V(Q_6)=\mathbb F_2^6=\{b=(b_1,\ldots,b_6):b_i\in\{0,1\}\}.
\]
It has 64 states. Its edges are the six single-bit flips
\[
b\sim b\oplus e_i,\qquad i=1,\ldots,6,
\]
so every state has degree 6 and the graph has 64*6/2 = 192 edges.

The 64 binary states can be read as six-line hexagrams (with a fixed convention for which bit is the lower/upper line). The bitwise complement
\[
\bar b=b\oplus(1,1,1,1,1,1)
\]
pairs the 64 states into 32 antipodal pairs. Parity splits the vertices into two classes of 32:
\[
V_0=\{b:\sum_i b_i=0\pmod2\},\qquad
V_1=\{b:\sum_i b_i=1\pmod2\}.
\]
Every Q6 edge joins opposite parity classes.

These are exact facts about Q6, independent of Haramein's physical interpretation.

## 2. A particularly suggestive IVM correspondence: 12 radial directions = six antipodal axes

The Vector Equilibrium / IVM description uses 12 radial directions. If, in a specified reference frame, these are organized as six antipodal pairs
\[
\{+n_i,-n_i\},\qquad i=1,\ldots,6,
\]
then the six bit coordinates have a natural geometric interpretation: each bit chooses one sign on one axis.

Define the 64 signed-sum points
\[
X(b)=\sum_{i=1}^{6}(-1)^{b_i}n_i.
\]
Then
\[
X(b\oplus e_i)-X(b)=-2(-1)^{b_i}n_i.
\]
Thus every Q6 edge is a single-axis sign flip, and its displacement is parallel to one of the six IVM axes. The 12 oriented radial directions are precisely the six possible edge-direction pairs, provided the actual IVM radial vectors can be shown to form six antipodal pairs.

This is the strongest clean bridge currently available:
- 64 hexagrams = 64 sign choices on six antipodal axes;
- 192 Q6 edges = 192 one-axis flips;
- 12 oriented radial directions = six antipodal axis pairs.

It is a mathematically exact construction once the six vectors n_i are fixed. It is **not yet** proof that Haramein's 64 tetrahedra occupy the points X(b), nor that the IVM's 12 vectors in the cited source have exactly the required six-pair geometry.

## 3. What the tetrahedra correspondence would require

Let T_H be the set of 64 tetrahedra in the reconstructed Haramein complex. A proposed labeling is a bijection
\[
\lambda:T_H\longrightarrow\mathbb F_2^6.
\]
This labeling alone is only a naming convention. It becomes geometrically meaningful only if it preserves specified structures.

For each tetrahedron tau, record:
- its four vertex coordinates and centroid c_tau;
- its oriented four triangular faces;
- its four face-neighbors (where present);
- its orientation sign and local frame;
- its assigned six-bit label lambda(tau).

A geometric realization hypothesis is
\[
c_\tau=c_0+\lambda_\parallel X(\lambda(\tau)),
\]
where lambda_parallel is a scale factor and the six n_i are measured/reconstructed IVM axes. This is a falsifiable centroid test, not a source claim.

A weaker alternative is to associate the six signed directions to six transport channels attached to each tetrahedron, without requiring centroid equality. That alternative would require a precise transport/neighbor rule.

## 4. Important obstruction: face adjacency cannot be Q6 adjacency

A tetrahedron has four triangular faces. In an ordinary face-to-face tetrahedral complex, each face can be incident to at most one other tetrahedron. Therefore the face-adjacency graph has degree at most four.

Q6 is 6-regular. Consequently, the graph obtained by connecting tetrahedra only when they share a triangular face **cannot be isomorphic to Q6**.

This is a useful obstruction, not a failure of the broader idea. The six Q6 flips could instead represent:
1. six oriented transport channels (the six IVM axes);
2. a broader edge/vertex-contact graph, if defined unambiguously;
3. a two-step or nonlocal adjacency on the tetrahedral complex;
4. six labels per cell that are not identical to its four face-neighbors.

Any future claim of graph isomorphism must state which adjacency relation is used and pass degree, spectrum, cycle and automorphism checks.

## 5. Two-sheet / orientation interpretation

The Q6 parity split gives two classes of 32 states. It is tempting to identify them with two tetrahedral orientation families (for example, two opposite orientations or two interpenetrating sets). This is a **candidate interpretation only**.

To test it, the tetrahedron labeling must show:
- exactly 32 tetrahedra of each orientation class;
- every proposed Q6 flip changes class;
- the geometric orientation of the tetrahedra agrees with the parity assignment under a single declared convention.

The complement pairing b <-> bbar is a separate involution and should not be conflated with parity. Under the signed-sum embedding, it gives
\[
X(\bar b)=-X(b).
\]
This yields 32 antipodal pairs of points if the origin is chosen at the center.

## 6. Connection to the 8 stellated tetrahedra and the 64→512 step

The count 64 = 8*8 suggests a two-level index:
\[
b=(s_1,s_2,s_3),\qquad s_j\in\mathbb F_2^3,
\]
or equivalently eight blocks of eight states. This partitions Q6 into eight 3-cubes by fixing any chosen three bits. Each block contains 8 vertices and 12 internal edges; the full Q6 has 8 such blocks under this partition, with additional edges between blocks.

This is a combinatorial partition, not yet the claimed eight stellated tetrahedra. To identify a block with one stellated tetrahedron, the geometric construction must provide an explicit map from its eight constituent tetrahedra to the eight Q3 states, and must explain how the blocks meet.

For the next scale, Q6 alone does not determine the 64→512 refinement. A natural product labeling for 512 child cells is
\[
(b,s),\qquad b\in\mathbb F_2^6,\quad s\in\mathbb F_2^3,
\]
but the three-bit child label is only combinatorial. It is not the same thing as an eight-child tetrahedral subdivision until coordinates, orientations, and a gap-free/non-overlapping tiling are supplied.

## 7. Required computational audit

Once coordinates and incidence for the 64 tetrahedra are available, build the following artifacts:

1. tetrahedra: ordered list of 64 oriented tetrahedra (four vertex indices each).
2. face_incidence: map each triangular face to its incident tetrahedra and induced orientations.
3. centroids: 64 three-dimensional centroid vectors.
4. q6_labels: bijection from tetrahedron IDs to the integers 0..63 / six-bit strings.
5. transport_channels: six directed flip channels per label, each tagged by one of the six axes.

Then test:

- bijectivity of the 64 labels;
- centroid residuals after best-fit scale/rotation/translation for c_tau <-> X(b);
- whether the 12 candidate radial directions form six antipodal pairs;
- whether each Q6 flip displacement is parallel to its assigned axis;
- face-adjacency degree bound (at most four);
- whether the proposed six-channel transport has a realizable path in the tetrahedral complex;
- parity balance 32+32 and complement pairing 32 pairs;
- stability of the mapping under the claimed eight-block decomposition;
- compatibility with a genuine eight-child geometric subdivision.

The fit must be evaluated against a null model (random 64-point assignment or unconstrained 3D embedding) so that a low residual is not accepted merely because enough fitting freedom was introduced.

## 8. Epistemic status

**Exact:** Q6 has 64 vertices, 192 edges, degree 6, two parity classes of 32, and 32 complement pairs. Six antipodal vectors generate a 64-point signed-sum configuration whose Q6 edges are single-axis flips.

**Conditional geometric bridge:** the 12 IVM radial directions can be interpreted as six antipodal axes if their actual coordinates confirm this.

**Open:** whether Haramein's 64 tetrahedron centroids or transport channels realize the signed-sum/Q6 structure; whether the eight 8-cell blocks correspond to the eight stellated tetrahedra; whether the 64→512 geometric refinement respects a Q6-derived hierarchy.

**Explicitly not claimed:** Q6 is not itself the tetrahedral complex; Q6 face-adjacency cannot equal ordinary tetrahedron face-adjacency; the 64-count alone proves no physical equivalence.
