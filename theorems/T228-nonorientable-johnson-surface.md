# T228 — Q6 closed nonorientable surface with 1-skeleton J(6,3)

An explicit mixed top/star triangulation of the Q6 interface graph J(6,3) is a connected closed nonorientable surface with f-vector (20,90,60), vertex links C9, genus 12, and integral homology H1=Z^11⊕Z/2 and H2=0. The face system has thirty top and thirty star triangles; every Johnson edge is incident to two faces, and all twenty vertex links are cycles of length nine.

This result does not claim a metric, smooth embedding, or Lorentzian PSU/Anti-Twin spacetime.

**Status:** EXACT CERTIFICATE (explicit finite triangulation and integral Smith-normal-form audit)  
**Depends on:** [T224](T224-relative-two-sheet-target-chain-map.md), [T226](T226-mayer-vietoris-two-sheet.md), [T227](T227-johnson-interface-filling.md)  
**Audit:** `audits/q6_t228_nonorientable_johnson_surface.py`  
**Tests:** `tests/test_q6_t228_nonorientable_johnson_surface.py`  
**Date:** 2026-12-09

## 1. Statement

There exists a simplicial complex \(\Sigma\) with:
- 20 vertices, identified with the 3-subsets of \([6]\);
- all 90 edges of the Johnson graph \(J(6,3)\) as its 1-skeleton;
- an explicit set of 60 triangular faces listed below;

such that every edge is in exactly two faces and every vertex link is a single 9-cycle. Thus \(\Sigma\) is a connected closed triangulated 2-manifold. It is nonorientable, with Euler characteristic \(-10\), hence nonorientable genus 12.

Its integral homology is
\[
H_k(\Sigma;\mathbb Z)=
\begin{cases}
\mathbb Z,&k=0,\\
\mathbb Z^{11}\oplus\mathbb Z/2,&k=1,\\
0,&k=2,\\
0,&k\ge 3.
\end{cases}
\]

The construction uses exactly 30 top triangles and 30 star triangles. This mixed selection repairs the disconnected vertex links of the pure top and pure star fillings in T227.

## 2. Explicit face system

A vertex is written as a six-bit word, with 1s at the elements of its 3-subset. Each row is an unordered triangle; the displayed order is only a reproducible listing convention.

```text
001101 001011 000111
001110 001101 001011
010011 001011 000111
010101 001101 000111
010110 001110 000111
010110 010101 000111
010110 010101 010011
011001 010101 010011
011010 010011 001011
011010 010110 001110
011010 011001 001011
011100 001110 001101
011100 011001 001101
011100 011001 010101
011100 011010 010110
100011 010011 000111
100101 010101 001101
100101 100011 000111
100110 001110 000111
100110 100101 000111
101001 011001 001011
101001 011001 001101
101001 100011 001011
101001 100101 100011
101010 001110 001011
101010 011010 001110
101010 100011 001011
101010 100110 100011
101100 011100 001110
101100 100101 001101
101100 100110 001110
101100 101001 001101
101100 101010 100110
101100 101010 101001
110001 011001 010011
110001 100011 010011
110001 100101 010101
110001 101001 100101
110010 010110 010011
110010 011010 010011
110010 100110 010110
110010 100110 100011
110010 101010 011010
110010 110001 100011
110100 011100 010101
110100 011100 010110
110100 100110 010110
110100 100110 100101
110100 101100 100101
110100 110001 010101
110100 110010 110001
111000 011010 011001
111000 011100 011010
111000 101010 101001
111000 101100 011100
111000 110001 011001
111000 110001 101001
111000 110010 101010
111000 110100 101100
111000 110100 110010
```

The vertex set is all six-bit words of Hamming weight three. Two vertices are adjacent exactly when their Hamming distance is two (equivalently, their 3-subsets intersect in two elements).

## 3. Local manifold certificate

The exact counts are
\[
(f_0,f_1,f_2)=(20,90,60),\qquad \chi=20-90+60=-10.
\]
The audit verifies:
1. every listed triangle is a 3-clique in \(J(6,3)\);
2. every one of the 90 Johnson edges occurs in exactly two listed triangles;
3. at each of the 20 vertices, the link graph has 9 vertices, is 2-regular, and is connected.

A finite connected 2-regular graph on nine vertices is \(C_9\). Hence every vertex link is a circle and the complex is a closed 2-manifold. The 1-skeleton is \(J(6,3)\), which is connected, so the surface is connected.

The 60 faces split into 30 top triangles (their three 3-subsets have union of size four) and 30 star triangles (their common intersection has size two).

## 4. Nonorientability and genus

Orient each face by its increasing vertex order. Along every edge, an orientation of a surface requires the two incident faces to induce opposite edge orientations. The audit propagates the resulting signs through the face-adjacency graph and finds a sign contradiction. Therefore no coherent global orientation exists.

Since \(\chi=-10\), the classification of connected closed surfaces gives nonorientable genus
\[
k=2-\chi=12.
\]
This is a nonorientable genus-12 surface, not an orientable genus-6 surface.

## 5. Integral homology certificate

Choose a spanning tree of the 1-skeleton. The integral cycle lattice \(\ker\partial_1\) has the 71 fundamental cycles indexed by non-tree edges. Expressing the 60 face boundaries in this basis gives an integer matrix
\[
B\in M_{71\times60}(\mathbb Z).
\]
The audit computes its Smith normal form and obtains diagonal invariants
\[
\underbrace{1,\ldots,1}_{59\text{ times}},2.
\]
Consequently \(\partial_2\) is injective, \(H_2=0\), and
\[
H_1\cong \mathbb Z^{71}/B\mathbb Z^{60}
\cong \mathbb Z^{11}\oplus\mathbb Z/2.
\]
Connectedness gives \(H_0=\mathbb Z\). This is an integral certificate, not merely a Betti-number calculation over a field.

## 6. Relation to the two-sheet interface

The surface has exactly the Johnson graph \(J(6,3)\) as its 1-skeleton, so it fills the same 20-vertex, 90-edge interface graph used in T224–T227. Unlike the T227 top filling, it is a genuine closed 2-manifold. Its mixed top/star face system is an explicit additional choice; it is not canonically determined by the graph alone.

This result supplies a combinatorial throat candidate for the two-sheet construction. It does not by itself provide a metric, a smooth embedding, a Lorentzian geometry, a PSU/Anti-Twin spacetime solution, or a physical wormhole. Those require separate geometric and analytic constructions.
