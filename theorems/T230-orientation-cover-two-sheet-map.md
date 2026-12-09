# T230 — Orientation-cover realization in the Q6 two-sheet target

The T229 orientation double cover admits an explicit integral relative chain map to the T224 two-sheet target. The two lifts of each Johnson edge map to the same shared equatorial diagonal; the positive face lift is filled entirely in the lower sheet and the negative lift entirely in the upper sheet. The orientation fundamental class maps to a nonzero class in H2(D,A0;Z).

**Date:** 2026-12-09  
**Depends on:** [T228](T228-nonorientable-johnson-surface.md), [T229](T229-orientation-double-cover.md), T224 (separate PR #1154; not merged into this stack)  
**Audit:** `audits/q6_t230_orientation_cover_two_sheet_map.py`  
**Scope:** This result does not claim a metric throat, smooth embedding, or Lorentzian PSU/Anti-Twin solution.

## 1. Target and source pairs

Let \\(D=D_-\\cup_I D_+\\) be the T224 pushout, with \\(I=J(6,3)\\), 20 interface vertices and 90 shared diagonal edges. Let \\(A_0\\subset D\\) be the original lower carrier from T224; in particular every interface vertex belongs to \\(A_0\\), while the 90 new diagonals do not.

Let \\(p:\\widetilde\\Sigma\\to\\Sigma\\) be the connected orientation cover from T229. The source pair is
\\[
(\\widetilde\\Sigma,\\widetilde\\Sigma^{(0)}),
\\]
where \\(\\widetilde\\Sigma^{(0)}\\) is its 40-vertex subcomplex. The target pair is \\((D,A_0)\\).

## 2. Integral filling of each interface triangle

Orient each T228 face by increasing order of its three binary vertices. For an oriented Johnson edge \\(u\\to v\\), let
\\[
w(u,v)=u\\wedge v
\\]
be its coordinatewise intersection, a weight-two vertex. The T224 lower triangle \\([w,u,v]_-\\) gives
\\[
[u,v]=\\partial[w,u,v]_-+[u,w]+[w,v].
\\]
Thus the boundary of each interface triangle is homologous, through three lower T224 triangles, to a closed six-edge path in the lower cube graph.

That six-edge path is filled integrally inside the lower carrier. For each directed cube edge \\(u\\to v\\), use the canonical deletion path \\(P(x)\\) from a vertex \\(x\\) to the zero vertex, deleting its 1-coordinates in increasing order. The loop
\\[
[u,v]+P(v)-P(u)
\\]
is filled by the square cells obtained by commuting adjacent coordinate flips until the two deletion paths agree. Every square used has all vertices of weight at most three, so it is a genuine lower-sheet T224 cell. Summing these edge homotopies around the six-edge path gives a 2-chain \\(F_-(f)\\subset D_-\\) satisfying
\\[
\\partial F_-(f)=\\partial f.
\\]
Define \\(F_+(f)\\subset D_+\\) by applying bitwise complement to the lower filling of the complemented face. It satisfies the same boundary identity. All coefficients are integers.

## 3. The chain map

The orientation-cover corner and edge-germ identifications are those of T229. Define \\(\\Phi:C_*(\\widetilde\\Sigma,\\widetilde\\Sigma^{(0)})\\to C_*(D,A_0)\\) on cells as follows:

- each lifted vertex maps to its underlying weight-three interface vertex in \\(A_0\\);
- each of the two lifted edges over \\(e\\in E(J(6,3))\\) maps to the single shared diagonal generator \\(e\\in C_1(D)\\);
- the positive lift of a face \\(f\\) maps to \\(F_-(f)\\), and the negative lift maps to \\(F_+(f)\\).

The two edge lifts have the same endpoints after applying \\(\\Phi_0\\), and their common image is not contracted: it is exactly the T224 diagonal. Since both fillings have boundary equal to the same oriented interface triangle, the identity
\\[
\\partial\\Phi_2(\\widetilde f)=\\Phi_1\\partial(\\widetilde f)
\\]
holds for all 120 lifted faces. The vertex map lands in \\(A_0\\), so this is a chain map of the stated relative pairs.

The map is not asserted to be an isomorphism or a homotopy equivalence. It deliberately folds the two lifted copies of each interface edge onto the one shared diagonal while sending the two face lifts into opposite sheets.

## 4. Nonzero image of the orientation class

The T229 fundamental cycle is
\\[
[\\widetilde\\Sigma]
=\\sum_{f\\in F(T228)}(\\widetilde f_+-\\widetilde f_-),
\\]
using the base-increasing simplex generators on both lifts. Its image is
\\[
Z=\\sum_f(F_-(f)-F_+(f)).
\\]
For each face, \\(\\partial F_-(f)=\\partial F_+(f)\\), hence \\(\\partial Z=0\\). The audit computes the integral relative 2-chain and verifies that it remains nonzero after quotienting by \\(C_2(A_0)\\): lower original squares are discarded, but the new lower triangles and upper-sheet cells remain. Since \\(D\\) is two-dimensional, \\(C_3(D,A_0)=0\\); therefore a nonzero relative 2-cycle represents a nonzero class:
\\[
\\boxed{\\Phi_*[\\widetilde\\Sigma]\\ne0
\\quad\\text{in }H_2(D,A_0;\\mathbb Z).}
\\]

This is an explicit nonzero relative class, not an identification with a previously named PSU throat generator. No metric, smooth embedding, or Lorentzian PSU/Anti-Twin solution is claimed.

**Status:** EXACT CERTIFICATE (integer chain map and explicit nonzero relative 2-cycle)  
**Tests:** `tests/test_q6_t230_orientation_cover_two_sheet_map.py`
