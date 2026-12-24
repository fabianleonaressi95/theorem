# T371 — Exact comparison: cubical Q6 homology, Heawood and the 98 graph cycles

## 1. The cubical 2-skeleton

For the 6-cube, the 2-skeleton has
\[
|Q_6^{(0)}|=64,\qquad |Q_6^{(1)}|=192,\qquad |Q_6^{(2)}|=240.
\]
Use the standard oriented cubical chain complex
\[
C_2\xrightarrow{\partial_2}C_1\xrightarrow{\partial_1}C_0.
\]
The script constructs every cell and checks the integral identity
\[
\partial_1\partial_2=0.
\]

The 1-skeleton is the connected 6-cube graph, hence
\[
\operatorname{rank}_{\mathbb Q}\partial_1=64-1=63.
\]
It follows that
\[
\dim_{\mathbb Q}\ker\partial_1=192-63=129.
\]
The script computes rank 129 for \(\partial_2\) modulo the prime 1,000,003.
A nonzero minor modulo a prime is nonzero over \(\mathbb Z\), so
\(\operatorname{rank}_{\mathbb Q}\partial_2\ge129\). On the other hand,
\(\partial_1\partial_2=0\) implies
\(\operatorname{im}\partial_2\subseteq\ker\partial_1\), so its rank is at
most 129. Therefore the rank is exactly 129, and
\[
\boxed{H_1(Q_6^{(2)};\mathbb Z)=0.}
\]
The integral statement follows as well: the cube 1-skeleton has a free
integral cycle lattice of rank 129, and the 240 square boundaries generate
that lattice. The rank certificate is over Q; the known contractibility of
the full cube also gives the integral conclusion.

## 2. What the square faces do

Before adding square faces, the cube graph has cycle rank
\[
192-64+1=129.
\]
The square-boundary map has rank 129. Thus all 129 independent graph cycles
are killed when the square 2-cells are attached. In the standard Euclidean
inner product, the cubical 1-Hodge Laplacian
\[
\Delta_1=\partial_1^*\partial_1+\partial_2\partial_2^*
\]
has zero kernel, hence is positive definite on \(C_1\) (dimension 192).
There are no harmonic 1-forms on the cubical 2-skeleton.

## 3. Heawood and T369 are a different graph complex

The Fano Levi/Heawood graph has 14 vertices and 21 edges, so
\(\beta_1=8\). T369's expanded Q6-state incidence graph has 63 vertices
and 168 edges, so \(\beta_1=106\). Its split-surjection onto Heawood has
kernel rank \(106-8=98\).

These 106 cycles are cycles in the incidence graph whose vertices are
seven Fano lines and 56 non-diagonal Q6 states. They are not cycles in the
Q6 cube graph. The fact that both constructions use Q6 labels does not
identify their edge sets or their boundary operators.

## 4. A rigorous obstruction to a cubical H1 lift

Any chain map from the cubical 2-skeleton to the Heawood graph induces
\[
H_1(Q_6^{(2)};\mathbb Z)=0
\longrightarrow H_1(\mathrm{Heawood};\mathbb Z)\cong\mathbb Z^8.
\]
This induced map is necessarily zero. In particular, no chain map from the
cubical 2-skeleton can induce the T369 split-surjection on H1.

This does not prohibit other comparisons: maps on 0-chains, operators between
cochain spaces, correspondences, spectral comparisons, or constructions
using a different source complex may still be meaningful. But any such
construction must state its spaces, inner products, and intertwining identity
explicitly. It cannot be described as a cubical H1 lift.

## 5. Hodge-theoretic interpretation

There are two distinct Laplacians:

- On the Heawood graph, the graph 1-Laplacian has an 8-dimensional harmonic
  cycle space.
- On the cubical 2-skeleton, \(\Delta_1\) has no harmonic 1-forms because
  the square boundaries fill every graph cycle.

Thus the 98-dimensional T369 kernel is not an additional harmonic sector of
the cubical Q6 complex. It is the kernel on graph homology of the incidence
expansion map. Any future transfer operator between the cubical and incidence
models must be treated as a separate operator-level construction, with its
own metric and exact tests.

## 6. Reproducibility

The Python script constructs all 64 vertices, 192 edges and 240 squares;
checks \(\partial_1\partial_2=0\); and certifies the exact ranks by the
connectedness upper bound plus a modular lower-bound minor. The tests also
check the graph cycle ranks 129, 106 and 8 and the 98 kernel rank.

Status: exact cell enumeration, integral chain identity, exact rational
rank conclusion for \(\partial_2\), and the induced-homology obstruction.
No claim of a cubical-to-Heawood Hodge intertwiner is made.
