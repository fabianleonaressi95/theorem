# Q6 Hodge-coupled bigraded DH–kappa7 action

**Status:** exact finite cubical-cochain/Hodge coupling and chain-map identities. This is not yet a discrete Cartan field equation or a physical derivation of alpha.

## 1. Cubical cochain complex

Use the 2-skeleton of the six-cube with canonical orientations:
\[
C^0(Q_6)\xrightarrow{D_0}C^1(Q_6)\xrightarrow{D_1}C^2(Q_6),
\qquad(\dim C^0,\dim C^1,\dim C^2)=(64,192,240).
\]
The incidence matrices are the same oriented cubical matrices used by the DH class-average construction. Exact closure is
\[
D_1D_0=0.
\]

With standard Euclidean cochain inner products, define
\[
\Delta_0=D_0^TD_0,\quad
\Delta_1=D_0D_0^T+D_1^TD_1,\quad
\Delta_2=D_1D_1^T.
\]
Each Laplacian is symmetric positive semidefinite by factorization. The cochain identities imply
\[
D_0\Delta_0=\Delta_1D_0,\qquad
D_1\Delta_1=\Delta_2D_1.
\]
Thus the Hodge Laplacian is a chain endomorphism.

## 2. Coupling to the internal 72-dimensional sector

Let \(H\) be the positive two-sheet q=5/q=7 Hessian from
\`DH_Q6_KAPPA7_BIGRADED_ACTION.md\`, with trace Gram matrix \(G_{72}\). For each cochain degree define
\[
\boxed{\mathscr H_q=\Delta_q\otimes I_{72}+I_{\dim C^q}\otimes H.}
\]
The full matrices have sizes 4608, 13824 and 17280. The implementation uses tensor-factor identities and does not allocate these dense matrices.

The product metric is \(I_{\dim C^q}\otimes G_{72}\). Since \(\Delta_q\) is symmetric and \(H^TG_{72}=G_{72}H\), every \(\mathscr H_q\) is self-adjoint in that metric.

The previous exact square decomposition gives \(H\geq19I/20\), while \(\Delta_q\geq0\). Therefore
\[
\boxed{\mathscr H_q\geq\frac{19}{20}I.}
\]
This is a strict coercivity bound for all three cochain degrees.

## 3. Coboundary compatibility

Define product coboundaries \(\mathbb D_q=D_q\otimes I_{72}\). Because the same internal Hessian acts in every degree,
\[
\begin{aligned}
\mathbb D_q\mathscr H_q
&=(D_q\Delta_q)\otimes I+D_q\otimes H\\
&=(\Delta_{q+1}D_q)\otimes I+D_q\otimes H\\
&=\mathscr H_{q+1}\mathbb D_q.
\end{aligned}
\]
Hence the coupled action preserves exact and coexact sectors and does not break the cubical differential. The full Kronecker matrices are unnecessary: the equality is certified by the exact incidence/Hodge identities on the Q6 factor.

## 4. Cyclic covariance

The coordinate cycle \(j\mapsto j+1\pmod6\) induces orthogonal signed cochain actions \(R_q\) and obeys
\[
D_qR_q=R_{q+1}D_q,\qquad R_q\Delta_q=\Delta_qR_q.
\]
The internal action has its diagonal \(C_6\) symmetry \(T\), with \([T,H]=0\). Thus the product symmetry \(R_q\otimes T\) commutes with \(\mathscr H_q\) and intertwines the product coboundaries.

## 5. What this establishes

Exact:
- \(D_1D_0=0\) on the Q6 2-skeleton;
- positive-semidefinite Hodge Laplacians in degrees 0, 1, 2;
- Hodge/coboundary commutation;
- coordinate-cycle covariance on all three cochain degrees;
- self-adjoint, strictly positive product Hessians with lower bound \(19/20\);
- exact compatibility of the coupled Hessian with product coboundaries.

Not established:
- the internal 72-dimensional sector is a coefficient bundle with a derived parallel transport/connection over Q6;
- a link-dependent covariant coboundary \(D_A\) or its curvature/torsion Euler–Lagrange equations;
- equivalence of the product action's stationary equations with discrete Cartan equations;
- a 6D-to-4D Lorentzian cut-and-project limit;
- a physical normalization, a De Aquino parameter map, or a value of alpha.

The next geometric milestone is to replace the trivial coefficient action \(D_q\otimes I_{72}\) with a genuinely link-covariant differential, then vary the same action with respect to those links. This document deliberately does not call the present tensor-product construction a gauge connection.
