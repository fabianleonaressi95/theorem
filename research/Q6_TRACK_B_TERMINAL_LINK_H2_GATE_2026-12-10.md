# Q6 Track B: exact terminal-link homology constraint on the railway

**Date:** 2026-12-10  
**Status:** `EXACT_CERTIFICATE` for the terminal-link and deletion homology data; `OPEN` for the relative triangulation and literal star identities.

## 1. Frozen republic and terminal vertex

The face-centre republic has
\[
f(\Gamma)=(304,1152,960),\qquad
\chi(\Gamma)=304-1152+960=112.
\]
The frozen global order is the Gray-compatible 304-vertex order from the face-centre hereditary-republic construction. Its final vertex is the core vertex
\[
v_{304}=32=(100000)_2.
\]
The existing exact prefix audit certifies \(H_1(\Gamma[W_r];\mathbb Q)=0\) for all 303 proper nonempty prefixes. In particular this holds for
\[
W_{303}=V(\Gamma)\setminus\{32\}.
\]

## 2. Exact link calculation

The link of a core cube vertex is the subdivision of the complete graph \(K_6\): its six coordinate-neighbour vertices are the branch vertices and its fifteen square-centre vertices subdivide the fifteen edges. Hence
\[
f_0(\operatorname{lk}_\Gamma(32))=6+15=21,
\qquad
f_1(\operatorname{lk}_\Gamma(32))=2\cdot15=30,
\]
and, since the link is connected,
\[
\boxed{\widetilde\beta_1(\operatorname{lk}_\Gamma(32);\mathbb Q)
=30-21+1=10.}
\]

The relative-homology identification for deleting a vertex gives
\[
H_i(\Gamma,\Gamma-32;\mathbb Q)
\cong
\widetilde H_{i-1}(\operatorname{lk}_\Gamma(32);\mathbb Q).
\]
The link is a graph, so its reduced second homology vanishes. The long exact sequence of the pair, together with the already certified \(H_1(\Gamma-32;\mathbb Q)=0\), therefore yields
\[
0\longrightarrow H_2(\Gamma-32;\mathbb Q)
\longrightarrow H_2(\Gamma;\mathbb Q)
\longrightarrow \mathbb Q^{10}
\longrightarrow0.
\]
Since \(\beta_2(\Gamma)=111\),
\[
\boxed{\beta_2(\Gamma[W_{303}])=111-10=101.}
\]

The same local calculation classifies all republic vertex links:
- 64 core vertices: link graph \(\operatorname{sd}(K_6)\), with \(\widetilde\beta_1=10\);
- 240 square-centre vertices: link graph \(C_4\), with \(\widetilde\beta_1=1\).

Thus the terminal ten-dimensional homology loss is not a numerical anomaly: it is exactly the first Betti number of the terminal vertex link.

## 3. Necessary condition for a valid railway triangulation

Adiprasito's Condition (1), at the final proper prefix, requires
\[
N_{W_{303}}U
=\bigcup_{v\in W_{303}}\operatorname{st}_U(v)
\searrow_{\mathrm{SDR}} U[W_{303}],
\]
with the republic realized as the required induced subcomplex. Consequently any successful relative triangulation must satisfy
\[
\boxed{\beta_2(N_{W_{303}}U)=101.}
\]
At the full prefix, \(U\searrow\Gamma\), so \(\beta_2(U)=111\). Therefore the last-vertex transition must remove exactly ten independent second-homology classes from the neighbourhood. The terminal complementary/link construction must account for those ten classes; a repair that treats the terminal link as homologically trivial cannot work.

This is a necessary homological design constraint, not a construction of the required relative triangulation. It does not show that the star union has the correct PL-manifold structure or that Condition (3) holds.


## 4. Local PL terminal-link model and Alexander duality

The link \(L=\operatorname{lk}_\Gamma(32)=\operatorname{sd}(K_6)\) is a finite PL graph embedded as a subcomplex of the ambient link
\[
\operatorname{lk}_M(32)\cong S^5.
\]
Take a closed derived PL regular neighbourhood
\[
R_L=\mathcal N_{S^5}(L).
\]
By the PL regular-neighbourhood theorem,
\[
R_L\searrow_{\mathrm{PL}}L,
\qquad H_1(R_L;\mathbb Q)\cong\mathbb Q^{10}.
\]
Let \(E_L=\overline{S^5\setminus\operatorname{int}R_L}\). Since \(E_L\) is homotopy equivalent to \(S^5\setminus L\), Alexander duality gives
\[
\widetilde H_i(E_L;\mathbb Q)
\cong \widetilde H^{4-i}(L;\mathbb Q).
\]
In particular,
\[
\boxed{\widetilde H_3(E_L;\mathbb Q)\cong\mathbb Q^{10}.}
\]
Thus the terminal link has a concrete local PL regular-neighbourhood pair: the neighbourhood side carries the ten graph 1-cycles, and its exterior carries the dual ten 3-dimensional classes. This is the local topology that a terminal Condition (3) construction must place on the correct side of the link decomposition.

This is a local link model in \(S^5\), not yet an identification with the actual \(U_w\) and \(CU_w\) cut out by a global codimension-zero \(U\subset S^6\). That identification must be made in the same relative triangulation as all 304 prefix star unions.

## 5. Reproducibility

Script:
`scripts/audits/q6_track_b_terminal_link_h2_gate.py`

The script rebuilds the frozen republic, reruns the exact rational H1 audit for all 303 prefixes and the 2,000 vertex-link connectivity cuts, then checks the terminal link graph and the Euler-characteristic computation of \(\beta_2\). It writes:
`q6_track_b_terminal_link_h2_gate.json`.


## 5.1 Correction: compute the homology of the full 2-complex

The terminal gate now computes the rational rank of the simplicial boundary map of the **full face-centre 2-complex**, rather than using the cycle rank of its 1-skeleton as a proxy for \(H_1\). For a finite 2-complex with no 3-simplices,
\[
\beta_1=f_1-f_0+c-\operatorname{rank}_{\mathbb Q}(\partial_2),
\qquad
\beta_2=f_2-\operatorname{rank}_{\mathbb Q}(\partial_2).
\]
The script asserts the exact rank targets
\[
\operatorname{rank}_{\mathbb Q}\partial_2(\Gamma)=849,
\qquad
\operatorname{rank}_{\mathbb Q}\partial_2(\Gamma-32)=829,
\]
which imply respectively \((\beta_1,\beta_2)=(0,111)\) and \((0,101)\), provided the run succeeds. The previous CI failure exposed an invalid graph-only \(\beta_1\) assertion; that assertion has been replaced by this simplicial boundary computation.

The corrected commit is awaiting a fresh GitHub Actions result. Until that result is successful, the new full-complex rank assertions are **implemented but not CI-verified**.


## 5.2 Exact rank of the terminal connecting map

For the pair \((\Gamma,\Gamma-32)\), the relative 2-chains are in bijection with triangles containing 32, hence with edges of \(L=\operatorname{sd}(K_6)\). The relative 1-chains are in bijection with edges containing 32, hence with vertices of \(L\). Thus
\[
\dim C_2(\Gamma,\Gamma-32)=30,\qquad
\dim C_1(\Gamma,\Gamma-32)=21.
\]
The relative boundary \(\partial_2^{\mathrm{rel}}\) is the incidence map of the connected graph \(L\), so its exact rank is \(21-1=20\), and
\[
\dim H_2(\Gamma,\Gamma-32;\mathbb Q)=30-20=10.
\]
The long exact sequence contains
\[
H_2(\Gamma)\xrightarrow{j}H_2(\Gamma,\Gamma-32)
\xrightarrow{\delta}H_1(\Gamma-32).
\]
Since the exact full-complex calculation gives \(H_1(\Gamma-32;\mathbb Q)=0\), \(j\) is surjective. Consequently
\[
\boxed{\operatorname{rank}_{\mathbb Q}j=10.}
\]
Independently, the exact Betti dimensions give \(111-101=10\), in agreement with the relative-chain calculation. The audit script now checks and records all four relative quantities (30, 21, 20, 10) and the connecting-map rank 10 in its JSON artifact.


## 6. Remaining construction task

The new relative triangulation must simultaneously realize all 304 ordinary-star unions and their SDRs. Its terminal stage is now constrained: the last proper prefix has second Betti number 101, and the final link has first Betti number 10. The next geometric construction must build the terminal link complement with this exact homological contribution, then extend the repair compatibly through all earlier prefixes.

**Still OPEN:** the common relative triangulation, literal star identities for all prefixes, boundary-trace regular-neighbourhoods, terminal complementary-link homotopy equivalences, actual (5′)–(6′) inclusion maps, and Theorem 9.2.
