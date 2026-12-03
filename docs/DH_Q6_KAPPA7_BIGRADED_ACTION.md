# Bigraded q=5/q=7 action on the induced C6 orbit space

**Status:** exact finite-dimensional construction and positive quadratic-action certificate. This is a mathematical candidate, not a derivation of the physical coupling or of alpha.

## 1. Induced q=7 operator

Let M=M_kappa7 act on the six-dimensional number-field carrier K, with order-six Galois automorphism sigma. The q=5 direction sector has
\[
A_5=\frac15 I_6+\frac{2}{15}\mathbf1\mathbf1^T.
\]
Because multiplication by kappa7 is covariant rather than invariant, induce it around the six-cycle:
\[
\mathcal K=\mathbb Q^6\otimes K,\quad
B=\operatorname{diag}(M,\sigma M\sigma^{-1},\ldots,\sigma^5M\sigma^{-5}).
\]
For T0=P tensor sigma, the exact identity is [T0,B]=0. This retains the full arithmetic orbit instead of averaging it to a zero-trace scalar.

## 2. Two-sheet action

With tau_x=[[0,1],[1,0]], A=A5 tensor I_K, define
\[
H=I_2\otimes(A+I+B^2)+\tau_x\otimes B.
\]
It commutes with T=I_2 tensor (P tensor sigma). The quadratic action is
\[
\mathcal S[\Psi]=\tfrac12\langle\Psi,H\Psi\rangle_{I_2\otimes I_6\otimes G},
\]
where G is the positive trace Gram matrix. H is self-adjoint in this metric.

## 3. Exact positivity

In the tau_x eigenbasis the two sectors are
\[
H_\pm=A+I+B^2\pm B
=A+(B\pm\tfrac12I)^2+\tfrac34I.
\]
Since B is self-adjoint in the trace metric, its square is positive semidefinite. Since spec(A5)={1,1/5,...,1/5}, A >= I/5. Thus
\[
\boxed{H_\pm\ge\tfrac{19}{20}I.}
\]
This is an exact coercivity certificate, not a numerical eigenvalue estimate.

## 4. Antipodal grading

For Gamma=I_2 tensor I_6 tensor S, S=sigma^3, the q=7 sheet coupling is odd:
\[
\Gamma(\tau_x\otimes B)\Gamma=-\tau_x\otimes B.
\]
The diagonal terms A+I+B^2 are even. The construction therefore keeps the two-sheet/parity distinction.

## 5. Status and open work

Established exactly: induced q=7 orbit covariance; q=5 central direction term; C6 invariance; self-adjointness in the tensor trace metric; antipodal oddness; strict positivity with lower bound 19/20.

Still open: derive this action from Q6 cubical cochains or a discrete Cartan/Noether principle; identify the physical meaning and normalization of sheet exchange; couple to Q6 coboundary/Hodge operators; derive a map to the sphere-closure coefficient and De Aquino's parameters. No value of alpha follows. The q=7 coupling coefficient is normalized to one here and must be derived independently for physical use.
