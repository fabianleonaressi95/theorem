# Q6 Track B: simultaneous derived neighbourhoods for all 304 prefixes

**Date:** 2026-12-10  
**Status:** `EXACT_CERTIFICATE for the nested derived-neighbourhood system and its SDRs; `OPEN for identifying its block stars with Adiprasito's literal vertex-star métro and for Conditions (2), (3), (5'), (6'). No Theorem 9.2 application is claimed.

## 1. Fixed pair and filtration

Let \(M\) be the fixed combinatorial PL \(6\)-sphere and let \(\Gamma\subset M\) be the full induced face-centre republic, with
\[
f(\Gamma)=(304,1152,960).
\]
Fix the already frozen order \(v_1,\ldots,v_{304}\). For \(0\le r\le304\), put
\[
W_r=\{v_1,\ldots,v_r\},\qquad \Gamma_r=\Gamma[W_r].
\]
Thus \(\Gamma_0\subset\Gamma_1\subset\cdots\subset\Gamma_{304}=\Gamma\) is a filtration by induced subcomplexes.

## 2. One common derived subdivision

Take the barycentric subdivision \(\operatorname{sd}M\). For any subcomplex \(K\subseteq M\), let
\[
\mathcal N(K)=
\bigcup\left\{
[b(F_0),\ldots,b(F_q)]:
F_0\subsetneq\cdots\subsetneq F_q,\ F_0\in K
\right\},
\tag{2.1}
\]
where \(b(F)\) denotes the barycentre of the nonempty face \(F\) of \(M\). This is the closed derived neighbourhood of \(K\) in \(M\), with the standard derived-neighbourhood convention (chains whose least face belongs to \(K\)).

Set
\[
U=\mathcal N(\Gamma),\qquad N_r=\mathcal N(\Gamma_r).
\tag{2.2}
\]
All \(U,N_0,\ldots,N_{304}\) are subcomplexes of the **same** triangulation \(\operatorname{sd}M\). Since \(\Gamma_r\subseteq\Gamma_s\) for \(r\le s\),
\[
N_r\subseteq N_s\subseteq U.
\tag{2.3}
\]
By the PL regular-neighbourhood theorem, \(U\) is a compact codimension-zero PL submanifold of \(M\), and each nonempty \(N_r\) is a compact codimension-zero PL submanifold with boundary in \(M\). The standard derived-neighbourhood collapse gives
\[
|U|\searrow_{\rm PL}|\Gamma|,\qquad
|N_r|\searrow_{\rm PL}|\Gamma_r|.
\tag{2.4}
\]
The collapse is a strong deformation retraction after geometric realization. The case \(r=0\) is empty and is treated separately.

This is a simultaneous construction: it does not choose a new subdivision or a new regular neighbourhood separately for each prefix.

## 3. Exact owner map and block-star decomposition

For every nonempty face \(F\) of \(M\) meeting \(V(\Gamma)\), define its owner by
\[
o(F)=v_{\max\{\operatorname{rank}(v):v\in F\cap V(\Gamma)\}}.
\tag{3.1}
\]
Every face \(F_i\) in a chain \(F_0\subsetneq\cdots\subsetneq F_q\) occurring in \(U\) meets \(\Gamma\), because \(F_0\in\Gamma\) and \(F_0\subseteq F_i\). Moreover,
\[
o(F_0)\preceq o(F_1)\preceq\cdots\preceq o(F_q).
\tag{3.2}
\]
For \(v\in V(\Gamma)\), define the **owner block**
\[
\mathsf B_v=
\bigcup_{\substack{F_0\subsetneq\cdots\subsetneq F_q\\
F_0\in\Gamma,\ o(F_i)=v\text{ for some }i}}
[b(F_0),\ldots,b(F_q)].
\tag{3.3}
\]
The union is taken over all chains in the derived-neighbourhood complex \(U\). Then for every prefix \(W_r\),
\[
\boxed{\quad N_r=\bigcup_{v\in W_r}\mathsf B_v.\quad}
\tag{3.4}
\]

**Proof.** A chain simplex belongs to \(N_r\) exactly when its least face \(F_0\) is a face of \(\Gamma_r\), i.e. \(F_0\subseteq W_r\). Since \(F_0\subseteq F_i\), this is equivalent to \(o(F_0)\in W_r\). By monotonicity (3.2), it is equivalent to the existence of an \(i\) with \(o(F_i)\in W_r\). This is exactly membership in the union on the right of (3.4). \(\square\)

Equation (3.4) is an exact simultaneous **block-star** decomposition. It explains how the derived-neighbourhood filtration is organized by the original 304 tabula vertices without changing the common subdivision.

## 4. The literal-star issue is not hidden

The blocks \(\mathsf B_v\) in (3.3) are unions of barycentric simplices indexed by their owner. They are not, without a further subdivision/realization theorem, the ordinary simplicial closed stars \(\operatorname{st}_{U}(v)\) of 304 vertices \(v\) in a triangulation of \(U\). In \(\operatorname{sd}M\), the vertices are barycentres \(b(F)\), not the original tabula vertices alone.

Consequently (3.4) does **not** silently assert Adiprasito's exact literal identity
\[
N_r=\bigcup_{v\in W_r}\operatorname{st}_{U}(v).
\tag{4.1}
\]
The remaining conversion problem is to realize the owner blocks as ordinary vertex stars in one relative PL triangulation while preserving the induced republic and the common filtration. If that cannot be done, the block-star model is useful geometric data but is not a substitute for Condition (1).

## 5. What this construction proves and what it does not

**Exact here**
- one common subdivision \(\operatorname{sd}M\) for all 305 stages;
- nested codimension-zero derived neighbourhoods \(N_r\subseteq U\);
- PL regular-neighbourhood status and SDRs \(N_r\searrow\Gamma_r\);
- the owner-block identity (3.4) for every prefix.

**Still OPEN**
1. Convert the block-star decomposition (3.4) into the literal vertex-star identity (4.1), in a single relative triangulation preserving \(\Gamma\) as the required induced subcomplex.
2. Verify Adiprasito's boundary-trace regular-neighbourhood condition (2) for the actual pieces in that same model.
3. Verify the hereditary terminal-link/complement condition (3), not merely individual regular-neighbourhood existence.
4. Compute the actual inclusion maps for the pieces and certify (5')–(6') through \(H_1\). Since \(H_1(M;\mathbb Q)=0\), this requires vanishing \(H_1\) for both actual pieces at every relevant stage.
5. Construct the corresponding global Artinian/socle algebra and Lefschetz witnesses only after the geometric métro gates are closed.

The earlier local link audits (codimension two, three, and external vertex-link homology) remain necessary diagnostics. They are not promoted to global PL recognition by (2.1)–(3.4).

## 6. Status

\[
\boxed{\text{Nested derived-neighbourhood system: EXACT.}}
\qquad
\boxed{\text{Adiprasito literal-star métro: OPEN.}
\]
