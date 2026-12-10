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

## 4. Reproducibility

Script:
`scripts/audits/q6_track_b_terminal_link_h2_gate.py`

The script rebuilds the frozen republic, reruns the exact rational H1 audit for all 303 prefixes and the 2,000 vertex-link connectivity cuts, then checks the terminal link graph and the Euler-characteristic computation of \(\beta_2\). It writes:
`q6_track_b_terminal_link_h2_gate.json`.

## 5. Remaining construction task

The new relative triangulation must simultaneously realize all 304 ordinary-star unions and their SDRs. Its terminal stage is now constrained: the last proper prefix has second Betti number 101, and the final link has first Betti number 10. The next geometric construction must build the terminal link complement with this exact homological contribution, then extend the repair compatibly through all earlier prefixes.

**Still OPEN:** the common relative triangulation, literal star identities for all prefixes, boundary-trace regular-neighbourhoods, terminal complementary-link homotopy equivalences, actual (5′)–(6′) inclusion maps, and Theorem 9.2.
