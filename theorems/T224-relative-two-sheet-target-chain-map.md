# T224 — Relative two-sheet target and equatorial-diagonal-preserving chain map

**Status:** EXACT FINITE COMBINATORIAL TARGET AND CHAIN-MAP CERTIFICATE  
**Depends on:** [T223](T223-two-sheet-throat-subdivision.md), [T222](T222-throat-torus-descent-obstruction.md)  
**Audit:** `audits/q6_t224_relative_two_sheet_target.py`  
**Scope:** the refined Q6 two-skeleton. No torus quotient, smooth throat sphere, or continuum metric is asserted.

## 1. The target as a union of two sheets

Let (K') be the T223 refinement. For (v\in\{0,1\}^6), write (w(v)=|v|). Define two subcomplexes of (K'):

- (D_-): all original vertices with (w\leq3), all original Q6 edges whose endpoints have weight at most 3, all original squares whose vertices have weight at most 3, and all 90 T223 lower triangles together with their new diagonal edges;
- (D_+): the symmetric upper construction, using weights at least 3 and the 90 upper triangles.

Every crossing square has exactly one lower and one upper triangle, and these meet along the same diagonal joining its two weight-three vertices. There are no original Q6 edges with both endpoints of weight three. Consequently
\[
D=D_-\cup_I D_+,qquad D_-\cap D_+=I.
\]

The intersection (I) is a graph, not a 2-sphere: its vertices are the 20 weight-three binary words, and its edges are the 90 T223 diagonals. Equivalently, identify a weight-three word with a 3-subset of \([6]\); two such vertices are adjacent exactly when one element is exchanged. Thus
\[
I=J(6,3),\quad |V(I)|=20,\quad \deg_I(v)=3\cdot3=9,\quad |E(I)|=90.
\]
It is connected and has graph cycle rank (90-20+1=71). No spherical interpretation is needed or implied.

## 2. Exact cell counts

Each closed sheet has 42 vertices, 96 original Q6 edges, 90 shared-interface diagonals, 75 original same-side squares, and 90 triangles. Hence
\[
(f_0,f_1,f_2)(D_-)=(42,186,165)
=(f_0,f_1,f_2)(D_+).
\]
The interface has ((20,90,0)). Inclusion-exclusion gives
\[
(f_0,f_1,f_2)(D)=(64,282,330),
\]
in agreement with T223. The lower original subcomplex (A_0\subset D), consisting of original cells all of whose vertices have weight at most 3, has
\[
(f_0,f_1,f_2)(A_0)=(42,96,75).
\]
The relative target is the pair ((D,A_0)), not ((D,D_-)): the 90 interface diagonals and both sets of split triangles remain visible in the relative chain complex.

## 3. The chain-level target and the gluing relation

For every degree (n), the two-sheet chain group is the pushout
\[
C_n(D)=
\frac{C_n(D_-)\oplus C_n(D_+)}
{\langle (i_-c,-i_+c):c\in C_n(I)\rangle}.
\]
In degree zero the relation identifies the two copies of each equatorial vertex; in degree one it identifies the two copies of each of the 90 equatorial diagonals. There are no 2-cells in (I). The boundary operators on the two sheets descend to this quotient because the inclusions of (I) are cellular chain maps.

This gives the short exact sequence of cellular chain complexes
\[
0\longrightarrow C_*(I)
\xrightarrow{c\mapsto(i_-c,-i_+c)}
C_*(D_-)\oplus C_*(D_+)
\xrightarrow{(a,b)\mapsto i_-a+i_+b}
C_*(D)\longrightarrow0.
\]
In particular, the diagonal is a single shared generator in (C_1(D)), not two unrelated sheet edges and not a zero generator.

## 4. Subdivision chain map from the original Q6 carrier

Let (K) be the original Q6 two-skeleton and (A\subset K) its lower relative subcomplex (all original cells with every vertex of weight at most 3). Define
\[
S_0(v)=v,\qquad S_1(e)=e.
\]
For an oriented original square (q=[v_{00},v_{10},v_{11},v_{01}]), define
\[
S_2(q)=
\begin{cases}
q,&q\subset D_-\text{ or }q\subset D_+,\\
[v_{00},v_{10},v_{01}]_-+[v_{10},v_{11},v_{01}]_+,
& q\text{ crosses the throat}.
\end{cases}
\]
The two triangles use the common interface edge with opposite induced orientations. Therefore
\[
\partial S_2(q)=S_1(\partial q)
\]
for every crossing square; the equality is immediate for an unsplit square. Since (S_1) is the identity on original edges, (partial S_1=S_0\partial) as well. Thus (S:C_*(K)\to C_*(D)) is a chain map.

Moreover (S(A)\subset A_0), so it induces a relative chain map
\[
S_{rel}:C_*(K,A)\longrightarrow C_*(D,A_0).
\]
It preserves every original equatorial vertex and every original Q6 edge, and its split-square formula retains each new equatorial diagonal as the common boundary edge of the two sheet triangles. It does **not** identify, contract, or duplicate that edge in the glued target.

Because (D) is precisely the T223 subdivision of (K), and (A_0) is the induced subdivision of (A), the standard subdivision theorem for CW pairs implies that (S_{rel}) is a chain-homotopy equivalence. In particular it induces an isomorphism
\[
H_*(K,A)\cong H_*(D,A_0)
\]
and dually the corresponding relative cohomology isomorphism. This transports existing relative classes; it does not certify that a disputed source class is nonzero.

## 5. Exact audit obligations

The audit enumerates all 240 original squares and checks: (i) the 75/75/90 partition; (ii) exactly 90 lower and 90 upper triangles; (iii) 20 interface vertices and 90 distinct diagonals; (iv) degree nine at every interface vertex; (v) the sheet/intersection/union cell counts; and (vi) the chain identity \(\partial S_2=S_1\partial\) for every original square. It also checks that the original lower subcomplex maps into (A_0).

## Verdict

The relative target is the genuine two-sheet pushout (D_-cup_{J(6,3)}D_+), with the 90 equatorial diagonals retained as shared 1-cells. The map (S_{rel}) is an explicit subdivision chain equivalence from the original Q6 relative pair. This completes the finite combinatorial two-sheet target and its diagonal-preserving chain map; it does not yet produce a torus, a smooth (S^2), or a continuum PSU throat.
