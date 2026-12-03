# First exact operator-intertwining theorem: ideal-selected scalar Q6 double cover

**Date:** 3 December 2026  
**Status:** PROVED — finite-dimensional scalar graph-Laplacian theorem.  
**Scope warning:** this is not yet a Pellis Golden Resonance Operator theorem, a rank-two SU(2) gauge theorem, or a continuum theorem.

## Theorem

Let (V=(\mathbb Z_2)^6), let \(\mathcal H_Q=\ell^2(V)\), and let \(L_Q\) be the positive six-cube graph Laplacian
\[
(L_Qf)(v)=6f(v)-\sum_{i=1}^6 f(v+e_i).
\]
Let \(j=(1,1,1,1,1,1)\), \(Jf(v)=f(v+j)\), and let
\[
\mathcal H_P=\ell^2(V)\otimes\mathbb C^2,
\quad L_P=L_Q\otimes I_2,
\quad \tau=I\otimes\sigma_x.
\]
Define
\[
Ue_v=2^{-1/2}\big(e_v\otimes|+\rangle+
e_{v+j}\otimes|-\rangle\big).
\]
Then:

1. (U:\mathcal H_Q\to\mathcal H_P) is an isometry.
2. Its range is exactly the (+1) eigenspace of the involution \(S=J\otimes\sigma_x\).
3. The range is reducing for \(L_P\).
4. The exact intertwining identities hold:
\[
\boxed{\tau U=UJ},\qquad
\boxed{L_PU=UL_Q}.
\]
5. Equivalently, the ideal relation \(sg_*=1\), where \(g_*=g_1\cdots g_6\), selects a 64-dimensional quotient/reducing sector of the 128-dimensional scalar double-cover representation.

## Proof

For (v,w\in V), the two sheet-labelled basis vectors in (Ue_v) are orthogonal. If (v\ne w), their supports are disjoint: equality on the (+) sheet forces (v=w), and equality on the (-) sheet forces (v+j=w+j), again (v=w). Hence
\[
\langle Ue_v,Ue_w\rangle=\delta_{vw},
\]
so (U^*U=I).

Applying the deck exchange gives
\[
\tau Ue_v=2^{-1/2}(e_v\otimes|-\rangle+
e_{v+j}\otimes|+\rangle)=UJ e_v.
\]
The image is the (+1) eigenspace of (S=J\otimes\sigma_x): the equation (S(f_+,f_-)=(f_+,f_-)) is equivalent to (f_-=Jf_+), which has exactly 64 independent degrees of freedom and is precisely the image parametrized by (U).

Since translations commute with the cube Laplacian, \([L_Q,J]=0\). Therefore
\[
L_PUe_v=2^{-1/2}\big(L_Qe_v\otimes|+\rangle+
L_Qe_{v+j}\otimes|-\rangle\big)=UL_Qe_v.
\]
The same commutation shows that the image is invariant under (L_P); since (L_P) is self-adjoint, the orthogonal complement is invariant as well, so the image is reducing. This proves all claims.

In finite dimension the operators are everywhere-defined Hermitian matrices; there is no unbounded-domain issue in this theorem. The common normalization (2^{-1/2}) makes (U) unitary onto its image.

## Exact verification

Run:
```bash
python audits/rgs_ideal_q6_ideal_intertwiner.py
python -m pytest tests/test_rgs_ideal_q6_ideal_intertwiner.py -q
```
The audit checks all 64 basis vectors using exact integer coefficient dictionaries; the normalization cancels in each equality. A dedicated GitHub Actions workflow is added to run this audit and the related six-orbit and joint-spectrum obstruction audits on this PR.

## What this theorem does not establish

- It does not identify the 64-dimensional ideal-selected sector with the full 128-dimensional scalar double cover.
- It does not identify the selected six-state D6 orbit with a reducing subspace of the Q6 graph Laplacian; that orbit leaks under Q6 adjacency.
- It does not produce a unitary between the full 729-dimensional cubical cochain Hodge–Dirac space and the scalar double cover.
- It does not include rank-two SU(2) fibres, nontrivial edge transport, curvature, torsion, or the independent Cartan action.
- It does not define or intertwine the continuum Pellis Golden Resonance Operator.
- It does not prove a refinement limit, Mosco convergence, or any physical PSU/Anti-Twin interpretation.

## Next theorem target

Replace the scalar fibre \(\mathbb C\) by a specified rank-two fibre and specify the edge transporters on both sheets. Then determine the exact covariance condition under the deck exchange and test whether the ideal-selected sector remains reducing. Only after that should a Pellis transfer operator and its neck domain be coupled to this finite construction.
