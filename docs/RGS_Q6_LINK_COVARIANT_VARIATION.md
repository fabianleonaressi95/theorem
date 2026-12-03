# Q6 link-covariant differential and exact plaquette variation

**Status:** finite link-covariant kinematics and exact group-level first variation, tested numerically against central differences. This is not yet the Euler–Lagrange system of the Palatini/Cartan action.

## 1. Independent link variables

Each canonically oriented edge \(e=(u,v)\) carries an independent \(U_e\in SL(2,\mathbb C)\). Reverse transport is \(U_{vu}=U_{uv}^{-1}\). The convention is that \(U_{uv}\) transports a frame at \(v\) to the frame at \(u\). Vertex gauge transformations act by
\[
U_{uv}\mapsto g_uU_{uv}g_v^{-1},\qquad
\phi_u\mapsto \operatorname{Ad}_{g_u}\phi_u.
\]
No Levi-Civita condition, metric compatibility constraint, or torsion-free condition is imposed on the links.

## 2. Link-covariant coboundary

For a vertex field \(\phi\) in the adjoint representation define
\[
(D_A\phi)_{uv}=\operatorname{Ad}_{U_{uv}}\phi_v-\phi_u.
\]
It is based at \(u\), and transforms covariantly:
\[
(D_{A^g}\phi^g)_{uv}
=\operatorname{Ad}_{g_u}(D_A\phi)_{uv}.
\]
Around an oriented square \(f=(v_0,v_1,v_2,v_3)\), the transported sum telescopes to
\[
\boxed{(D_A^2\phi)_f=
\operatorname{Ad}_{H_f}\phi_{v_0}-\phi_{v_0},\quad
H_f=U_{01}U_{12}U_{23}U_{30}.}
\]
Thus curvature is the obstruction to covariant closure. For flat face holonomy \(H_f=I\), this obstruction vanishes for every \(\phi\); for generic non-flat links it is nonzero.

This is the discrete analogue of \(D_A^2\phi=[F_A,\phi]\). It is a kinematic identity, not a field equation.

## 3. Exact first variation of a plaquette

Vary one canonical link by
\[
U_e(t)=e^{tX}U_e,\qquad X\in\mathfrak{sl}(2,\mathbb C).
\]
For a face containing \(e\), write its cyclic product as \(H_f=P U_e Q\) if traversed forward, or \(H_f=P U_e^{-1}Q\) if traversed backward. Then
\[
\delta H_f\,H_f^{-1}=
\begin{cases}
\operatorname{Ad}_{P}X,&\text{forward},\\
-\operatorname{Ad}_{P U_e^{-1}}X,&\text{backward}.
\end{cases}
\]
The implementation computes this insertion without differentiating a sampled path. Its six real test directions are a basis of \(\mathfrak{sl}(2,\mathbb C)\). Tests compare the insertion with central differences of the full face product for both traversal orientations.

## 4. Verification

The audit covers:
- 192 independent canonical links and 240 square faces;
- gauge covariance of \(D_A\phi\) and of the face curvature obstruction;
- nonzero curvature obstruction on the deterministic non-flat link configuration;
- exact left-trivialized insertion formula against central differences.

The numerical representatives are near-identity \(SL(2,\mathbb C)\) matrices. Floating-point comparisons test the exact algebraic identities; they do not turn the numerical sample into a theorem about all link configurations.

## 5. What remains open

This module does **not** yet:
- define the full covariant cubical differential on arbitrary \(p\)-cochains with all incidence transports and prove \(D_A^2=[F_A,\cdot]\) in every degree;
- differentiate the Frechet logarithm \(F_f=\log H_f\) on a controlled branch;
- include derivatives of every transported coframe and face term in the Palatini action;
- compute the complete link Euler–Lagrange covector and prove its gauge/Noether covariance;
- establish equivalence between that covector and the discrete torsion residual \(D_A(E\wedge_hE)\);
- derive continuum Cartan equations or a Lorentzian cut-and-project limit.

The next milestone is the full derivative of the same link-dependent action with respect to every independent link and coframe, with branch control, gauge covariance, and a discrete Noether identity.
