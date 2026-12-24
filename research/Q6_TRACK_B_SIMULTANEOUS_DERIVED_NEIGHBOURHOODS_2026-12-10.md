# Q6 Track B: simultaneous derived neighbourhoods — corrected construction

**Date:** 2026-12-10  
**Status:** \`EXACT_CERTIFICATE\` for the nested regular-neighbourhood system below; \`OPEN\` for the literal vertex-star métro and its boundary/link/homology gates.

> **Correction notice.** This file supersedes the earlier version of this note. The earlier chain formula using only chains whose least face belongs to \(K\) was not a subcomplex: deleting the least element of a chain need not preserve that condition. Its claimed derived-neighbourhood and owner-block conclusions are withdrawn. The construction below uses the closed derived star in a second barycentric subdivision, which is a genuine subcomplex.

## 1. Fixed filtration

Let \(M\) be the fixed combinatorial PL \(6\)-sphere and \(\Gamma\subset M\) the full induced face-centre republic, with \(f(\Gamma)=(304,1152,960)\). Fix the frozen order \(v_1,\ldots,v_{304}\), and put
\[
W_r=\{v_1,\ldots,v_r\},\qquad K_r=\Gamma[W_r],\qquad 0\le r\le304.
\]
Then \(K_0=\varnothing\), \(K_{304}=\Gamma\), and \(K_r\subseteq K_s\) for \(r\le s\).

## 2. One common triangulation and genuine derived neighbourhoods

Use the common triangulation \(T=\operatorname{sd}^2 M\). The subdivision \(\operatorname{sd}^2 K_r\) is a subcomplex of \(T\). Define
\[
N_r=\operatorname{cl\,st}_{T}(\operatorname{sd}^2K_r),
\qquad
U=N_{304}=\operatorname{cl\,st}_{T}(\operatorname{sd}^2\Gamma).
\tag{2.1}
\]
Here \(\operatorname{cl\,st}_T(L)\) is the closed simplicial star: the subcomplex consisting of all faces of simplices that contain a simplex of \(L\). This is a subcomplex by definition, unlike the invalid least-face-only chain collection in the withdrawn construction.

Since \(K_r\subseteq K_s\), we have \(\operatorname{sd}^2K_r\subseteq\operatorname{sd}^2K_s\), hence
\[
N_0=\varnothing\subseteq N_1\subseteq\cdots\subseteq N_{304}=U.
\tag{2.2}
\]
The standard derived-neighbourhood theorem (closed derived star after subdivision) says that \(N_r\) is a PL regular neighbourhood of \(K_r\) in \(M\); in particular it is a compact codimension-zero PL submanifold with boundary when \(K_r\ne\varnothing\), and it PL-collapses onto \(K_r\):
\[
N_r\searrow_{\mathrm{PL}}K_r,\qquad U\searrow_{\mathrm{PL}}\Gamma.
\tag{2.3}
\]
The point of (2.1) is that all 305 neighbourhoods live in the single triangulation \(T\). This is a simultaneous nested derived-neighbourhood system.

## 3. What is not proved by (2.1)

The equality
\[
N_r=\operatorname{cl\,st}_{T}(\operatorname{sd}^2K_r)
\]
is not the required equality
\[
N_r=\bigcup_{v\in W_r}\operatorname{st}_{U}(v)
\tag{3.1}
\]
for a single triangulation of \(U\) in which the \(v_i\) are the specified vertices and \(\Gamma\) remains the prescribed induced subcomplex. The stars in (3.1) are ordinary vertex stars of the *same* triangulation of \(U\); the stars in (2.1) are the closed derived stars of entire subdivided subcomplexes. These are different constructions.

In particular, no owner-block decomposition into ordinary vertex stars follows merely from barycentric subdivision. The previous owner-map argument relied on the withdrawn least-face-only chain collection and is not used.

## 4. Exact criterion to be met by a star realization

For any triangulation \(T_U\) of \(U\) and a specified vertex set \(W_r\), the union of closed vertex stars is
\[
\bigcup_{v\in W_r}\operatorname{st}_{T_U}(v)
=\operatorname{cl\,st}_{T_U}(W_r^{(0)}).
\]
Thus a candidate realization must verify, as literal equality of subcomplexes in one common \(T_U\),
\[
N_r=\operatorname{cl\,st}_{T_U}(W_r^{(0)})
\quad\text{for every }r=0,\ldots,304.
\tag{4.1}
\]
Checking only homotopy equivalence, equality after another subdivision, or equality of regular-neighbourhood types is insufficient. A certificate should list the maximal simplices on both sides and compare them for every prefix, and then separately verify the required induced-subcomplex and boundary-trace conditions.

## 5. Status ledger

**Exact in this corrected construction**
- one common triangulation \(T=\operatorname{sd}^2M\);
- nested derived regular neighbourhoods \(N_r\subseteq U\) for all 305 stages;
- the standard PL collapses \(N_r\searrow K_r\).

**Still OPEN**
1. Find a single relative triangulation \(T_U\) realizing (4.1) while preserving the specified induced republic.
2. Verify Adiprasito's boundary-trace regular-neighbourhood condition in that same triangulation.
3. Verify the hereditary terminal-link/complement condition.
4. Compute the actual inclusion maps and certify the required \(H_0,H_1\) gates for both pieces at every relevant stage.
5. Only after these geometric gates close, build the global Artinian/socle algebra and Lefschetz witnesses.

No CI result is asserted here. No proof of Adiprasito Theorem 9.2 or of the complete métro is claimed.
