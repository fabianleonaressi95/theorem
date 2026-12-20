# T250 — Möbius holonomy, orientation local systems, and the crosscap comparison

**Classification:** **EXACT_CERTIFICATE** for the obstruction to extending the T117 sign holonomy as a flat rank-one sign local system over \(X=\Delta(B_6^\circ)\cong S^4\), assuming the T247 cycle/filling data. **CONDITIONAL / COMPARATIVE** for the dictionary with world-sheet Möbius amplitudes and crosscaps in unoriented string theory. No physical identification is asserted.

**Depends on:** T117, T247, T248, T249.

## 1. Fixed topological data

Let \(X=\Delta(B_6^\circ)\cong S^4\), let \(Z_{12}\) be the T117 cycle, and let \(C_{24}\) be the T247 simplicial 2-chain with
\[
\partial C_{24}=Z_{12}\qquad (\mathbb F_2).
\]
T117 assigns sign holonomy \(-1\) to the oriented six-step Möbius cycle. Its monodromy character takes the nonidentity value in \(C_2\cong\{+1,-1\}\).

## 2. Flat-extension obstruction

A rank-one sign local system (fiber \(\mathbb Z\) or \(\mathbb R\), with structure group \(C_2\) acting by multiplication by \(\pm1\)) determines a monodromy representation
\[
\rho:\pi_1(X)\longrightarrow C_2.
\]
Since \(X\cong S^4\) is simply connected, \(\pi_1(X)=0\), and hence every such representation is trivial. Equivalently, the associated first Stiefel–Whitney class lies in
\[
H^1(X;\mathbb F_2)=0.
\]
Therefore no flat sign local system on all of \(X\) can restrict to the nontrivial T117 sign holonomy on \(Z_{12}\).

The same obstruction is visible in the parity encoding. A flat sign assignment determines a cocycle \(a\in Z^1(X;\mathbb F_2)\) recording whether transport reverses sign. If its restriction had odd evaluation on \(Z_{12}\), simplicial Stokes and \(\partial C_{24}=Z_{12}\) would give
\[
1=\langle a,Z_{12}\rangle
=\langle a,\partial C_{24}\rangle
=\langle\delta a,C_{24}\rangle
=0,
\]
a contradiction. Thus the T117 sign character cannot extend flatly over this fixed filling.

T248 instead supplies a non-flat edge-sign extension encoded by a 1-cochain \(\omega\in C^1(X;\mathbb F_2)\), with curvature \(F=\delta\omega\) and odd pairing \(\langle F,C_{24}\rangle=1\). This is a discrete cochain extension, not a flat local system. T250 does **not** claim that the 14-triangle support is minimal.

**Coefficient warning:** the sign local system has fiber \(\mathbb Z\) or \(\mathbb R\), on which \(-1\) acts nontrivially. The \(\mathbb F_2\)-valued cocycle is only the characteristic-class/parity encoding of that sign monodromy; multiplication by \(-1\) itself is invisible on an \(\mathbb F_2\)-fiber.

## 3. What the Möbius-band comparison does and does not say

The Möbius band \(M\) is non-orientable. Its orientation double cover is a cylinder, with deck involution exchanging the two local orientation choices. Its orientation character is nontrivial:
\[
w_1(M)\in H^1(M;\mathbb F_2),\qquad w_1(M)\ne0.
\]
This is a clean geometric model for sign reversal after transport around a loop.

In unoriented open-string theory, the Möbius amplitude is a world-sheet contribution. Its role includes implementing the orientation-reversal/twist projection and constraining Chan–Paton sectors. Sagnotti's anomaly-cancellation analysis concerns the consistency of the combined Klein-bottle, annulus, and Möbius contributions (and, in the relevant models, tadpole/anomaly conditions). These are not the same mathematical object as the simplicial 2-cochain \(F=\delta\omega\) on \(X\).

The legitimate comparison is therefore structural:

| Discrete Q6 complex | Unoriented-string literature |
|---|---|
| sign holonomy on \(Z_{12}\) | orientation reversal / twist around a world-sheet cycle |
| failure of a flat extension over \(C_{24}\) | consistency constraints on unoriented world-sheet sectors |
| curvature cochain \(F=\delta\omega\) | not automatically a crosscap state or tadpole |
| odd Stokes pairing | not automatically an anomaly-cancellation equation |

A crosscap is additional world-sheet data associated with an orientation-reversing identification. It must not be identified with the filling chain \(C_{24}\) without a separately constructed map of spaces, fields, and amplitudes.

## 4. Consequences for T249 and the next mathematical question

T249 proves a symmetry obstruction for a fixed filling and an \(S_6\)-invariant 2-cochain. T250 adds a distinct obstruction: even before imposing \(S_6\)-symmetry, the nontrivial cycle sign character cannot be extended as a *flat* sign local system over the simply connected ambient complex.

The next exact task, if pursued, is to construct the orientation double cover of the **cycle or a chosen defect complement**, specify its deck involution, and determine whether the cochain data descend. A cover of the whole \(S^4\) cannot be nontrivial as a connected two-sheeted covering. A nontrivial construction must therefore change the base (for example by removing a specified defect locus) or retain curvature/singular data. Any such defect complement and its topology must be explicitly defined; it is not supplied by the Möbius analogy alone.

## 5. References and scope

- Sagnotti (1993) is the primary reference here for the interplay of unoriented one-loop amplitudes and anomaly cancellation.
- Pradisi–Sagnotti (1989) and Bianchi–Sagnotti (1991) support the discussion of \(\mathbb Z_2\) twist/orbifold data and Möbius twist projections.
- Angelantonj–Sagnotti (2002) is the broad review of open strings and orientifolds.
- Hirani (2003) and Desbrun–Hirani–Leok–Marsden (2005) provide the discrete exterior-calculus/cochain background.

These references support the comparison vocabulary; the flat-extension obstruction above follows directly from \(\pi_1(S^4)=0\) and simplicial Stokes, not from string theory.

**Status:** flat-extension obstruction **EXACT_CERTIFICATE**; physical crosscap identification **OPEN**.
