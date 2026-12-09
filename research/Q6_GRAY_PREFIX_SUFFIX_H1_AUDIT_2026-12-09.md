# Exact degree-one screen for the Q6 tabula Gray railway

**Status: PASS for induced core subcomplexes; not a full §9.3 railway certificate.**

## Construction

Let \(\Delta=Q_6^{(2)}\) be the cubical 2-skeleton with 64 vertices, 192 edges and 240 square 2-cells. Order its vertices by the binary-reflected Gray code
\[
g(t)=t\oplus(t\!\gg\!1),\qquad 0\leq t<64.
\]
For each proper nonempty prefix \(W_r=\{g(0),\ldots,g(r-1)\}\), and its suffix \(X_r=V(Q_6)\setminus W_r\), take the induced cubical subcomplexes
\[
\Delta[W_r],\qquad \Delta[X_r].
\]
The induced complex retains precisely those cube edges whose two endpoints lie in the vertex set and those square faces whose four vertices lie in it.

## Exact computation

The audit script builds the oriented square-boundary matrix
\[
D_2:C_2(\Delta[S];\mathbb Q)\longrightarrow C_1(\Delta[S];\mathbb Q)
\]
for each of the 126 induced complexes and computes its rank over \(\mathbb Q\) using exact rational arithmetic. Since every prefix and suffix is connected, \(\operatorname{rank}D_1=|V|-1\), and
\[
\beta_1(\Delta[S])=|E(S)|-|V(S)|+1-\operatorname{rank}_{\mathbb Q}D_2.
\]

**Result:** all 63 prefixes and all 63 suffixes are connected and have \(\beta_1=0\). The symmetric 32/32 cut has 80 edges and 80 square faces on each side, with \(\operatorname{rank}D_2=49\) and \(\beta_1=0\) on both sides. The script and tests are wired into the dedicated GitHub Actions workflow.

## Mathematical meaning and strict limitation

This closes an exact **core-level degree-one screen**: no Gray prefix or suffix of the cubical tabula itself carries rational first homology. It is consistent with the required \(H_1\)-vanishing for the \(k=3\) railway in the \(d=7\) application.

It does **not** prove the railway maps (5′)–(6′). Those maps concern the actual manifold neighbourhoods \(N_{W'}U\) and complementary pieces in one fixed triangulation of the doubled 6-cube \(S^6\), not merely the induced subcomplexes \(\Delta[W']\) and \(\Delta[X]\). The next construction must realize those pieces as PL submanifolds and produce explicit chain equivalences to the induced complexes (or compute their homology directly), while also verifying Conditions (1)–(4). No Theorem 9.2 proof is claimed.
