# T229 — Q6 orientation double cover of the T228 Johnson surface

The orientation double cover of the explicit T228 nonorientable Johnson surface is a connected orientable genus-11 surface with f-vector (40,180,120) and integral homology H0=Z, H1=Z^22, H2=Z.

**Date:** 2026-12-09
**Depends on:** [T228](T228-nonorientable-johnson-surface.md)

**Scope:** This result does not claim a metric throat, smooth embedding in a four-manifold, or a Lorentzian PSU/Anti-Twin solution.

## Theorem

Let \\(\\Sigma\\) be the connected closed nonorientable triangulated surface of T228. Its orientation bundle defines a connected two-sheeted covering
\\[
p:\\widetilde\\Sigma\\longrightarrow\\Sigma
\\]
with
\\[
(f_0,f_1,f_2)(\\widetilde\\Sigma)=(40,180,120),\\qquad
\\chi(\\widetilde\\Sigma)=-20.
\\]
The total space is orientable of genus 11, and
\\[
H_0(\\widetilde\\Sigma;\\mathbb Z)=\\mathbb Z,\quad
H_1(\\widetilde\\Sigma;\\mathbb Z)=\\mathbb Z^{22},\quad
H_2(\\widetilde\\Sigma;\\mathbb Z)=\\mathbb Z.
\\]
The deck involution is fixed-point-free, has order two, reverses the orientation class, and has quotient exactly \\(\\Sigma\\).

## Explicit orientation cocycle and lifted cells

Write every base triangle in increasing vertex order. If an edge \\(e\\) is shared by faces \\(f,g\\), let \\(c_f(e),c_g(e)\\in\\{\\pm1\\}\\) be its coefficients in their simplicial boundaries. Define
\\[
t(f,g;e)=-c_f(e)c_g(e).
\\]
For each face take two orientation germs \\( (f,s)\\), \\(s=\\pm1\\). Across the common edge identify \\( (f,s)\\) with \\( (g,s,t(f,g;e))\\). Apply the same identification to each of the two endpoint-corners of that edge. The resulting corner quotient constructs the lifted vertices, edges, and faces. In particular, it does not treat the cover as two disjoint copies.

The exact audit imports the 60-face list from T228 and reconstructs this quotient. It verifies 40 vertex classes, 180 distinct lifted edges, 120 distinct lifted triangles, two incident faces per lifted edge, and a single 9-cycle link at each lifted vertex. The lifted 1-skeleton is connected, proving that this is the connected orientation cover.

## Orientation and deck transformation

Orient the lift of a base face by (s) times its increasing base orientation. The transition rule makes the two induced orientations cancel on every lifted edge. The signed sum of all 120 lifted faces is therefore an integral fundamental cycle.

The deck map sends \\( (f,s)\\mapsto(f,-s)\\). The audit verifies its induced action on corner classes, that it is fixed-point-free and of order two, and that it reverses the oriented fundamental cycle. Forgetting the orientation germ recovers exactly the T228 face/corner identifications, so the quotient is \\(\\Sigma\\).

Since \\(\\chi=-20=2-2g\\), the orientable genus is \\(g=11\\).

## Integral homology certificate

A spanning tree of the lifted 1-skeleton has 39 edges; the remaining 141 edges give integral fundamental-cycle coordinates for \\(\\ker\\partial_1\\). In these coordinates the 120 lifted face boundaries form an integer matrix of size \\(141\\times120\\). Its Smith normal form has rank 119 and all 119 nonzero invariant factors equal to 1. Thus \\(H_1\\) is torsion-free of rank \\(141-119=22\\). The explicit primitive signed fundamental cycle spans \\(\\ker\\partial_2\\), so \\(H_2\\cong\\mathbb Z\\); connectedness gives \\(H_0\\cong\\mathbb Z\\).

## Scope

This proves the topological orientation cover of the combinatorial surface in T228. This result does not claim a metric throat, smooth embedding in a four-manifold, or a Lorentzian PSU/Anti-Twin solution. The two sheets here are local orientations; identifying them with the two physical PSU sectors requires a separate geometric construction.

**Status:** EXACT CERTIFICATE (explicit orientation cocycle, corner quotient, and integral Smith audit)  
**Audit:** `audits/q6_t229_orientation_double_cover.py`  
**Tests:** `tests/test_q6_t229_orientation_double_cover.py`  
**Date:** 2026-12-09
