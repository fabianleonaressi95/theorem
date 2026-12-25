# Cantor–I Ching–Q6, cube and vesica: a discrete–continuous bridge

**Status: OPEN research note.** The finite combinatorics and Euclidean volume/length identities below are exact. A common geometric mechanism linking them is a conjectural program, not a proved theorem.

## 1. Cantor construction and six-bit addresses

Let
\[
K_0=[0,1],\qquad
K_{n+1}=\tfrac13K_n\;\cup\;(\tfrac23+\tfrac13K_n).
\]
At level \(n\), there are \(2^n\) closed component intervals, each of length \(3^{-n}\). Thus at level six there are exactly 64 intervals, indexed by binary words \(b=(b_1,\ldots,b_6)\in\{0,1\}^6\).

The interval associated with \(b\) is
\[
I_b=\left[
\sum_{i=1}^{6}\frac{2b_i}{3^i},
\sum_{i=1}^{6}\frac{2b_i}{3^i}+\frac1{3^6}
\right].
\]
This gives a bijection between six-bit words (the 64 hexagrams as Yin/Yang strings) and the 64 level-six Cantor intervals. The convention for which end of the hexagram is bit 1 must be fixed when comparing with a particular I Ching ordering.

The total length retained at level \(n\) is \((2/3)^n\), tending to zero. The limiting Cantor set has Hausdorff dimension \(\log 2/\log 3\).

## 2. Q6 and Yin–Yang complement

Set
\[
V(Q_6)=\{0,1\}^6=(\mathbb Z_2)^6.
\]
Two vertices are adjacent exactly when their Hamming distance is one. Hence the 64 hexagram addresses are exactly the vertices of the six-dimensional cube graph.

Define the bitwise complement
\[
J(b_1,\ldots,b_6)=(1-b_1,\ldots,1-b_6).
\]
Then \(J^2=\mathrm{id}\), and \(J\) has no fixed points. It partitions the 64 words into 32 complementary pairs.

On the Cantor construction, the same complement reverses the address and the interval:
\[
x\mapsto 1-x,\qquad 1-I_b=I_{J(b)}.
\]
This is an exact compatibility between the finite address involution and the level-six interval family.

## 3. Why the factor 2/3 appears twice

There are two distinct exact occurrences of the number \(2/3\).

### 3.1 Cantor length retention

At each Cantor step, two retained subintervals each have one third of the parent's length. The retained one-dimensional measure is therefore multiplied by
\[
\frac13+\frac13=\frac23.
\]

### 3.2 Two complementary tetrahedra in a cube

Let a cube have side length \(a\). Its four even-parity vertices form a regular tetrahedron, and its four odd-parity vertices form the complementary regular tetrahedron. Each tetrahedron has volume
\[
V_T=\frac{a^3}{3}.
\]
Their interiors are disjoint, so together they occupy
\[
V_{T_+}+V_{T_-}=\frac{2a^3}{3},
\]
i.e. two thirds of the cube. The remaining central octahedral region has volume \(a^3/3\).

**Important distinction:** the Cantor factor is a ratio of one-dimensional length; the tetrahedral factor is a ratio of three-dimensional volume. Their common numerical value does not by itself establish a measure-preserving map or a shared fractal mechanism. It motivates a precise comparison of two-branch refinement rules and complementary geometric pieces.

## 4. The common \(\sqrt3\): cube diagonal and vesica chord

For a cube of side \(a\), the body diagonal is
\[
d_{\rm cube}=\sqrt{a^2+a^2+a^2}=a\sqrt3.
\]

For two circles of radius \(r\), whose centres are separated by \(r\), the two centres and either intersection point form an equilateral triangle of side \(r\). The common chord (the width of the vesica piscis) is therefore
\[
d_{\rm vesica}=2\sqrt{r^2-(r/2)^2}=r\sqrt3.
\]

Thus both lengths contain the exact factor \(\sqrt3\), after normalizing the cube side and circle radius to the same unit. This is a shared Euclidean metric identity, not an assertion that the cube diagonal and vesica chord are the same segment or that the vesica has the volume of a tetrahedron.

The equilateral-triangle geometry is the immediate source of the vesica chord factor. The cube diagonal factor follows from three orthogonal equal coordinate displacements.

## 5. Research diagram: what is established and what remains open

The exact correspondences are:

1. six-bit words \(\leftrightarrow\) 64 vertices of \(Q_6\);
2. six-bit words \(\leftrightarrow\) 64 level-six Cantor intervals;
3. bitwise Yin–Yang complement \(\leftrightarrow\) interval reflection \(x\mapsto1-x\);
4. two Cantor branches retain \(2/3\) of length at each stage;
5. two complementary cube tetrahedra occupy \(2/3\) of cube volume;
6. cube body diagonal and vesica common chord both have normalized length \(\sqrt3\).

The following are **OPEN** and must not be presented as consequences of the identities above:

- a canonical map identifying Cantor refinement with tetrahedral decomposition;
- an incidence-preserving map from the six-bit address tree to the Fano plane;
- an embedding of the complete Cantor limit into a Frolov sphere with additional geometric structure;
- a theorem that the common factors \(2/3\) and \(\sqrt3\) arise from one universal operator.

## 6. Proposed next exact checkpoints

- Define the two tetrahedra by parity of cube vertices and verify their volumes by a determinant.
- Verify that their union has disjoint interiors and that the complementary octahedron has volume \(a^3/3\).
- Define the level-\(n\) Cantor address map and prove injectivity and the interval-length formula.
- Prove equivariance of bitwise complement with interval reflection.
- Compare the two-branch Cantor recursion with the parity tetrahedron pair through an explicitly specified finite incidence structure; do not infer a geometric equivalence from matching fractions alone.

## Epistemic labels

- **PROVED (elementary exact geometry):** cube diagonal \(a\sqrt3\); vesica chord \(r\sqrt3\) for centre distance \(r\); each parity tetrahedron has volume \(a^3/3\); their pair has volume \(2a^3/3\).
- **PROVED (finite combinatorics):** 64 six-bit addresses, 64 level-six Cantor intervals, 32 complement pairs.
- **PROVED (classical analysis):** Cantor retained-length factor and Hausdorff dimension.
- **OPEN:** any unified geometric/fractal operator relating all these constructions.

## Reference

Francis Su, *Connected Sets and Cantor Sets*, Analysis Lectures:
https://realanalysis.blog/docs/francis-su-analysis-lectures/connected-sets-and-cantor-sets/
