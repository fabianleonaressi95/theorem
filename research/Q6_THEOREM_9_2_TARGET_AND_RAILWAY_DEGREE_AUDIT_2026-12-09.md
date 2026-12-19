# Q6 application of Adiprasito Theorem 9.2: target and railway-degree correction

**Date:** 2026-12-09  
**Status:** source-checked correction and exact proof obligations; not a completion claim.

## 1. Freeze the correct ambient pair

Let \(C=[0,1]^6\) be the standard cubical 6-ball and let
\[
M=D(C)=C^+\cup_{\partial C}C^-\cong S^6
\]
be its full-boundary PL double. The Q6 object relevant to the railway argument is the **2-skeleton**
\[
\Delta=C^{(2)}\subset C^+\subset M,
\]
with
\[
(f_0,f_1,f_2)=(64,192,240),\qquad \dim\Delta=2.
\]
It is not the 3-dimensional genus-129 handlebody double, and it is not the whole 6-ball regarded as a closed manifold.

For a closed 6-manifold the parameter in Adiprasito's notation is \(d=7\). The dimension threshold in the railway existence statement of §9.3 is
\[
\dim\Delta\leq d/2-1=5/2,
\]
so the integral bound is \(\dim\Delta\leq2\). Thus the Q6 2-skeleton is exactly at the maximal allowed dimension. This is the relevant dimension match.

## 2. Lefschetz maps required by Theorem 9.2

For \(d=7\), the theorem requires, for \(k=0,1,2,3\),
\[
\ell^{7-2k}:B^k(M)\longrightarrow B^{7-k}(M)
\]
to be an isomorphisms for generic admissible Artinian/socle reductions and generic \(\ell\). Explicitly:
\[
\ell^7:B^0\to B^7,\quad
\ell^5:B^1\to B^6,\quad
\ell^3:B^2\to B^5,\quad
\ell:B^3\to B^4.
\]
For combinatorial \(M\), the biased Poincaré non-degeneracy clause must also hold on every squarefree monomial ideal in the stated first-factor sense.

The topological double supplies an eligible closed PL 6-manifold. It does **not** make these maps true by a direct cubical-chain computation: the theorem's \(B^*(M)\) are the face-ring Artinian/socle quotients of one fixed simplicial triangulation of \(M\).

## 3. Correct degree of the railway homology gates

The railway is built for the subcomplex \(\Delta=C^{(2)}\), so the critical railway parameter is \(k=3\). In §9.3, conditions (5′) and (6′) require injectivity into the ambient \(M\) through degree
\[
k-2=1,
\]
not merely degree zero.

For every required initial segment \(W'\), the two maps to certify are therefore
\[
H_0(N_{W'}U;\mathbb Q)\to H_0(M;\mathbb Q),\qquad
H_1(N_{W'}U;\mathbb Q)\to H_1(M;\mathbb Q),
\]
and
\[
H_0(C_{W'};\mathbb Q)\to H_0(M;\mathbb Q),\qquad
H_1(C_{W'};\mathbb Q)\to H_1(M;\mathbb Q),
\]
where \(C_{W'}\) denotes the complementary manifold piece with the map specified in §9.3 (or the radial projection version after suspension). Since \(M\cong S^6\), \(H_1(M;\mathbb Q)=0\). Consequently injectivity forces
\[
H_1(N_{W'}U;\mathbb Q)=0,\qquad H_1(C_{W'};\mathbb Q)=0
\]
for every relevant initial segment. Connectivity alone is insufficient.

This corrects the dimension-three bridge, whose \(d=4,k=2,H_0\)-only gate belongs to the separate 3-manifold thickening and cannot certify the 6-sphere application.

## 4. Immediate exact combinatorial facts about the core

The cubical 2-skeleton has cellular chain groups of dimensions
\[
\dim C_0=64,\quad \dim C_1=192,\quad \dim C_2=240.
\]
Its first homology vanishes:
\[
H_1(C^{(2)};\mathbb Q)=0.
\]
Indeed, attaching cells of dimension at least three to a CW complex does not change \(H_0\) or \(H_1\), and the full cube is contractible. Equivalently, the 240 square boundaries span the cycle space of the 1-skeleton. The graph cycle rank is \(192-64+1=129\), and the rank of the cellular boundary \(D_2:C_2\to C_1\) is 129.

This is a useful exact core check, but it does not imply the same vanishing for all regular-neighbourhood pieces associated with a railway filtration.

## 5. What must now be constructed (and what is not a substitute)

For a fixed linear order of the 64 vertices of the tabula \(\Delta=C^{(2)}\), the proof package must provide:

1. One explicit simplicial triangulation of \(M=D(C)\), with the chosen copy of \(\Delta=C^{(2)}\) as an actual subcomplex.
2. For every initial segment, the codimension-zero neighbourhood \(N_{W'}U\), its complementary manifold piece, and the precise inclusion/radial-projection maps.
3. Exact chain maps and rational homology computations proving \(H_0\)- and \(H_1\)-injectivity for both pieces. Because \(H_1(M)=0\), this means both pieces must have zero \(H_1\).
4. For the §9.3 métro, certify Conditions (1)–(3) and the ambient injections (5′)–(6′): strong deformation retractions, boundary regular-neighbourhood restrictions, and terminal-link neighbourhood/complement conditions. Condition (4), the degree-k envelope identity, belongs to the stronger full-railway package; §9.3's métro definition lists (1)–(3), (5′), and (6′), not (4). Do not treat \(\mathcal A^3(U)=\mathcal A^3(\Gamma)\) as a métro blocker.
5. The face ring of that same global triangulation, its admissible Artinian/socle reductions, the four Lefschetz maps above, and the squarefree-ideal biased pairings. Local link face rings and the auxiliary cross-polytope model are not substitutes for this global algebra.

The existing 3D handlebody/double certificate, its 447-prefix H0 audit, and the local link calculations remain valid for their stated objects. They do not prove the degree-one gates for \((M,\Delta)=(S^6,C^{(2)})\).

## 6. Immediate obstruction test for any proposed filtration

Before spending effort on the face-ring determinants, compute the exact first homology of every proposed neighbourhood and complement. Since the ambient target is \(S^6\), a single nonzero \(H_1\) in either piece disproves that candidate railway's (5′) or (6′). This is a decisive finite rejection test, not a heuristic.

For each piece \(X\), compute boundary matrices over \(\mathbb Q\) and certify
\[
b_1(X)=\dim C_1(X)-\operatorname{rank}D_1(X)-\operatorname{rank}D_2(X)=0.
\]
The same triangulated pieces must then be checked against Conditions (1)–(3) and (5′)–(6′); homology vanishing alone is not sufficient. Condition (4) is an optional additional envelope certificate for a full railway.

## 7. Source

Karim Adiprasito, *Combinatorial Lefschetz Theorems Beyond Positivity*, arXiv:1812.10454, Theorem 9.2 and §§9.3–9.4. In §9.3 the manifold railway retains Conditions (1)–(4), while (5′) and (6′) are ambient homology injections through degree \(k-2\). Crucially, the §9.3 métro definition explicitly lists Conditions (1)–(3), (5′), and (6′), omitting the optional Condition (4) envelope identity. The existence statement applies to subcomplexes of dimension at most \(d/2-1\).

**Conclusion:** the correct Q6 target is the 2-dimensional face-centre republic in the explicit combinatorial \(S^6\). The abstract hereditary octavian métro exists by the final existence statement in §9.3, since \(d=7\) and \(\dim\Gamma=2\le d/2-1\). The repository still lacks a concrete finite métro witness and the corresponding explicit chain maps; the prior 3D \(H_0\)-only work cannot be promoted to the S6 \(H_0+H_1\) audit. The Artinian/Lefschetz part remains a separate computational obligation.
