# Exact Q6 cubical links, their double, and the Lefschetz gate

**Date:** 2026-12-08  
**Status:** exact finite combinatorics; no Hard Lefschetz theorem claimed.

## 1. Which complex is being audited?

The standard Q6 object here is the single six-dimensional cube \([0,1]^6\), with all of its faces. A face is encoded by a word in \(\{-1,0,1\}^6\): \(-1\) denotes a free coordinate and 0 or 1 fixes that coordinate. Hence the number of k-faces is
\[
f_k=\binom{6}{k}2^{6-k},
\]
and the complete f-vector is
\[
(64,192,240,160,60,12,1).
\]
The total number of nonempty cubical faces is \(3^6=729\), and the Euler characteristic is 1. This is a PL 6-ball.

The 64-vertex, 192-edge, 240-square data are its 2-skeleton, not its complete cell structure.

## 2. The cubical link of every face

Let \(F\) be a k-face. It has \(6-k\) fixed coordinates. A coface is obtained by freeing any subset of these fixed coordinates. Thus the transverse cubical link is the full simplex on those \(6-k\) directions:
\[
\operatorname{Lk}(F)\cong\Delta^{5-k}.
\]
Its f-vector is
\[
f_j(\operatorname{Lk}(F))=\binom{6-k}{j+1},
\qquad 0\leq j\leq 5-k.
\]
For the top 6-cell, the link is empty (dimension \(-1\)). In particular, the vertex link is a 5-simplex, a 5-ball, not \(S^5\).

This is the key correction: **the links of the single cube are balls, not spherical links of a closed manifold.** The cubical link calculation is exhaustive over all 729 faces.

## 3. A closed comparison model: the topological double

Take two copies of the 6-cube and identify their entire boundaries by the identity. The result is the topological double of a PL ball, hence a PL 6-sphere:
\[
D([0,1]^6)\cong S^6.
\]
Its CW f-vector is
\[
(64,192,240,160,60,12,2),
\]
with Euler characteristic 2.

For every boundary k-cell, its link is two copies of \(\Delta^{5-k}\) glued along their boundary:
\[
\operatorname{Lk}_{D(Q_6)}(F)
\cong D(\Delta^{5-k})\cong S^{5-k}.
\]
Thus a vertex link is \(S^5\), a square-cell link is \(S^3\), and a 5-cell link is \(S^0\). The two top 6-cells have empty link \(S^{-1}\) in the usual augmented convention.

This is an exact topological double, useful as a closed combinatorial comparison model. **It is not yet the PSU–Anti-Twin geometry:** gluing two cubes along their complete boundaries is not the same as identifying the PSU throat at \(l=0\). The physical gluing locus and its incidence data must be specified independently.

## 4. Does this prove Hard Lefschetz?

No. Spherical links are a necessary topological setting for several combinatorial Hodge frameworks, but the sphere alone does not specify:
- the graded algebra or module;
- the coefficient field and orientation convention;
- the linear system of parameters (if using a face ring);
- the candidate Lefschetz element;
- the primitive bilinear form and its signature.

For an appropriate simplicial homology sphere and a theorem whose hypotheses are verified, combinatorial Lefschetz results may apply. The doubled cube is initially a regular CW sphere; to use a simplicial face-ring theorem one should first take a compatible barycentric subdivision and then define the ring and parameters. The exact local link enumeration does not by itself prove the required isomorphisms or Hodge–Riemann signs.

## 5. What must be asked of Adiprasito?

1. Is the barycentric subdivision of this regular CW double the right simplicial object for his link-wise framework?
2. Which face ring/sheaf and l.s.o.p. should be used for each link?
3. Is there a canonical Lefschetz element compatible across all links, or is an auxiliary fan/realization required?
4. Which theorem gives Hard Lefschetz and Hodge–Riemann for this precise class of links?
5. What extra data are needed to replace full-boundary doubling by the PSU throat gluing?

## 6. Reproducibility

The module `src/q6_cubical_links.py` enumerates all 729 faces and certifies:
- the face counts and the cube f-vector;
- the simplex structure and f-vector of each cubical link;
- the doubled-link sphere dimensions and \(\mathbb F_2\) Betti numbers;
- the double f-vector and Euler characteristic.

Tests: `tests/test_q6_cubical_links.py`.

**Epistemic boundary:** the cubical-link and topological-double statements are exact. A canonical Lefschetz package, the PSU throat gluing, the physical operator and the ZPE derivation remain open.
