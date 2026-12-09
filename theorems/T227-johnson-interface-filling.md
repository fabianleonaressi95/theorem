# T227 — Q6 Johnson interface filling and singular-link obstruction

**Status:** EXACT CERTIFICATE (finite combinatorial construction and integral homology argument)  
**Depends on:** [T224](T224-relative-two-sheet-target-chain-map.md), [T226](T226-mayer-vietoris-two-sheet.md)  
**Audit:** audits/q6_t227_johnson_interface_filling.py  
**Tests:** tests/test_q6_t227_johnson_interface_filling.py  
**Date:** 2026-12-09  
**Scope:** a specific filling of the graph I=J(6,3). It is not a closed surface and is not identified with a smooth PSU throat.

For the canonical top filling of the Q6 equatorial Johnson graph J(6,3), the exact f-vector is (20,90,60), every edge has two incident faces, and the vertex links are three disjoint 3-cycles. Its integral homology is H1=Z^26 and H2=Z^15.

## 1. Construction

Let the vertices of I be the 3-subsets A of [6], with two vertices adjacent when their intersection has size two. For every 4-subset U of [6], take the tetrahedral boundary complex whose four vertices are the four 3-subsets of U. Retain its 1- and 2-skeleton, and glue these 15 tetrahedral boundaries along their common vertices. Denote the resulting 2-complex by F_top.

Equivalently:
- V(F_top)=binom([6],3), so there are 20 vertices;
- every edge {A,B} belongs to the unique 4-set U=A union B, so there are 90 edges;
- for each U in binom([6],4), include the four triangular faces among its four 3-subsets, giving 4 faces; there are 60 faces.

This is the top filling. The dual construction using 2-subsets in place of 4-subsets gives a distinct, isomorphic-in-counts star filling; neither is selected by the graph alone without this extra choice.

## 2. Edge incidence and vertex links

Every edge {A,B} has A union B=U of size four. Inside the tetrahedral boundary on the four triples of U, it belongs to exactly two triangular faces. No other 4-set contributes that edge. Thus every edge of F_top is incident to exactly two faces.

Fix a vertex A in binom([6],3). There are exactly three 4-sets containing A, namely A union {x} for x in [6]\\A. Each contributes one 3-cycle to the link of A. These three cycles have disjoint vertex sets: a neighbor of A is uniquely A minus {a} union {x}, and its added element x identifies the 4-set. Consequently
\[
lk_Ftop(A) = C_3 disjoint-union C_3 disjoint-union C_3.
\]
The link is not a circle. Therefore F_top is not a 2-manifold, despite the fact that every edge has two incident faces. Each of its 20 vertices is a singular vertex with three local sheets.

## 3. Integral homology

The 15 tetrahedral boundary subcomplexes are copies of S^2. Two distinct such subcomplexes intersect either in one vertex or not at all: two distinct 4-subsets of [6] contain at most one common 3-subset. Thus F_top is a union of 15 two-spheres glued at vertices.

The incidence graph G_inc is bipartite, with one class the 20 triples and the other class the 15 four-subsets; incidence is containment. It has 35 vertices and 60 edges and is connected. Its cycle rank is
\[
b_1(G_inc)=60-35+1=26.
\]
For a connected union of connected spaces glued only at points, the homotopy type is obtained by taking the wedge of the spaces together with one circle for each independent cycle in the incidence graph. Hence, integrally,
\[
H_k(F_top;Z) =
\begin{cases}
Z,&k=0,\\
Z^{26},&k=1,\\
Z^{15},&k=2,\\
0,&k\ge3.
\end{cases}
\]
In particular there is no torsion.

The Euler check agrees:
\[
chi(F_top)=20-90+60=-10=1-26+15.
\]

## 4. Consequence for the two-sheet interface

The graph I=J(6,3) from T224–T226 admits this explicit filling, but the filling does not produce a regular throat surface. It supplies:
- a 2-complex with the same 20 interface vertices and 90 interface edges;
- 60 selected triangular faces, with edge incidence exactly two;
- 20 singular vertices, each with three disjoint circular link components;
- H1=Z^26 and H2=Z^15.

The 71 graph cycles of I are not all killed by this filling: the resulting first homology has rank 26. The filling therefore removes 45 independent graph-cycle directions at the level of rank, while retaining 26. This rank comparison is a statement about the chosen attachment, not a canonical quotient map H1(I) to H1(F_top).

## 5. Limits and next obstruction

The choice of 4-subset (top) triangles is additional combinatorial structure. The graph J(6,3) alone does not distinguish it from the dual 2-subset (star) choice. This theorem does not claim that F_top is a 2-manifold or a continuum throat. It also does not establish a 2-sphere, a torus, or a metric PSU/Anti-Twin wormhole. To obtain a genuine surface one must choose a different face system and prove that every vertex link is a single circle; the edge-incidence condition alone is insufficient.
