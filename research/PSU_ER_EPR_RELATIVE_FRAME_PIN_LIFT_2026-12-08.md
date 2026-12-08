# PSU–ER=EPR: relative face frame and Pin lift
**Date:** 2026-12-08  
**Status:** exact local algebra under declared frame identification; global geometric correspondence open.

## 1. Why the distinction matters

The two faces of the PSU are the same embedded surface with opposite oriented
normals. In an adapted Lorentz-orthonormal tetrad, keeping the time and two
tangent directions fixed while reversing the spacelike normal gives
\[
R_n(v)=v-2\eta(n,v)n,\qquad \eta(n,n)=+1.
\]
This map is Lorentz, but has determinant \(-1\). It belongs to the
orientation-reversing component of \(O(1,3)\), not to \(SO^+(1,3)\).
Therefore it has no lift as an element of the ordinary spin group
\(Spin^+(1,3)\) under this adapted-frame convention.

This is not the spinor's \(2\pi\mapsto-1\) central sign. Face reversal and
the spinorial 720-degree periodicity are different operations.

## 2. Relative frame identification

Let \(E_\pm\) be matrices whose columns are the four orthonormal frame
vectors of the two faces, expressed in one common identified ambient tangent
space. Then
\[
E_+^T\eta E_+=E_-^T\eta E_-=\eta,\qquad
\Lambda_{-\to+}=E_+^{-1}E_-,
\]
so that \(E_+\Lambda_{-\to+}=E_-\) and
\[
\Lambda^T\eta\Lambda=\eta.
\]
The code checks the Lorentz residual, determinant, and time orientation.
The comparison presupposes a common ambient identification / diagonal
Lorentz gauge. Under independent frame gauge transformations on the two
faces, the raw matrix \(\Lambda\) changes; it is not by itself a
gauge-invariant observable.

For a shared support with the adapted tangent frame unchanged and normal
reversed,
\[
\Lambda_{-\to+}=\operatorname{diag}(1,1,1,-1).
\]
It has determinant \(-1\), so the face-normal reversal is Pin-type.

## 3. Explicit Clifford Pin representative

Use complex Dirac matrices satisfying
\[
\{\gamma^a,\gamma^b\}=2\eta^{ab},\qquad
\eta=\operatorname{diag}(-1,+1,+1,+1).
\]
For a unit spacelike normal \(n\), define
\[
P_n=\gamma(n)=n_a\gamma^a,\qquad P_n^2=+I.
\]
The twisted adjoint action on Clifford vectors is
\[
\gamma(v)\longmapsto -P_n\gamma(v)P_n^{-1},
\]
which induces exactly
\[
v\longmapsto v-2\eta(n,v)n.
\]
Thus for the PSU adapted normal \(n=e_3\), the explicit Pin representative is
\(P_{e_3}=\gamma^3\), up to the conventional overall sign.

For a general orientation-reversing Lorentz transition \(\Lambda\), a
reference spacelike reflection \(R_n\) can be factored out:
\[
\Lambda=\Lambda_{\rm proper}R_n,\qquad
\Lambda_{\rm proper}=\Lambda R_n.
\]
When the factor is proper and orthochronous, its Spin lift must still be
specified (for example by a continuous path or bivector parameters). The
present implementation constructs the Pin reflection factor and deliberately
does not invent a Spin lift for a general proper factor. For the pure PSU
normal reversal, the proper factor is the identity, so the Pin lift above is
complete.

## 4. What is and is not gauge invariant

The relative map is meaningful only after declaring how points and tangent
spaces on the two faces are identified. A simultaneous (diagonal) Lorentz
gauge change conjugates the relative map, leaving conjugacy invariants such
as its trace unchanged. Independent gauge changes require a connection or
parallel-transport map between the frames before comparison.

A next geometric observable should therefore be built from a closed relative
holonomy, not from an untransported difference of local connection matrices.
No throat holonomy or ER bridge is derived in this change.

## 5. Relation to the quantum state

The Q6 bipartite coefficient matrix and its entanglement entropy are computed
in the preceding entanglement module. This module supplies the local
orientation-reversing frame transition and its Pin action. It does not yet
couple the Pin action to the Q6 state coefficients, derive a state-preparation
mechanism, or prove that entanglement determines a geometric throat.

The next gate is a gauge-covariant relative holonomy around a specified loop,
followed by a controlled comparison with the Q6 reduced density matrix. Only
then can a quantitative PSU–ER=EPR relation be tested.
