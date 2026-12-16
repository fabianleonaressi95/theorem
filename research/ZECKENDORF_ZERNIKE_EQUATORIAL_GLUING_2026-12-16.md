# Exact equatorial gluing of two stereographic polynomial hemispheres

**Date:** 2026-12-16  
**Status:** EXACT_CERTIFICATE for the finite conforming trace complex at \(N=2\); higher regularity, elliptic operator domains and spectral convergence remain OPEN.

## 1. Two charts and boundary identification

Represent the sphere as two closed unit disks, one for each stereographic hemisphere. Identify their boundary circles by the same longitude \(\theta\). The chart metric on either disk is
\[
g=\Omega^2(du^2+dv^2),\qquad \Omega=\frac{2}{1+r^2}.
\]
At the equator \(r=1\), the conformal factor is 1.

Use polynomial spaces \(P_N\), \(P_{N-1}^2\), and \(P_{N-2}\) on each hemisphere. A global scalar is obtained by matching boundary values:
\[
f_N(1,\theta)=f_S(1,\theta).
\]
A global one-form is obtained by matching its tangential trace:
\[
(-P_N\sin\theta+Q_N\cos\theta)
=
(-P_S\sin\theta+Q_S\cos\theta).
\]
There is no tangential two-form trace on a one-dimensional boundary. The southern chart is assigned the opposite local orientation; top-form coefficient vectors are converted to one common global orientation by a minus sign on the southern block.

## 2. Exact finite trace constraints

The audit expands \(\cos^a\theta\sin^b\theta\) into Laurent Fourier modes using Gaussian rational arithmetic, then equates real and imaginary parts of the nonnegative Fourier coefficients. This gives rational constraint matrices. Their nullspaces are computed by exact rational row reduction.

The two-hemisphere differentials are block diagonal before restriction. The scalar matching condition is preserved by \(d_0\), and the one-form tangential matching condition is the conforming trace condition for \(d_1\). The code verifies the resulting global chain identity
\[
D_1^{\mathrm{glob}}D_0^{\mathrm{glob}}=0.
\]

## 3. First global certificate

For \(N=2\), the finite global complex has dimensions
\[
\dim(C^0,C^1,C^2)=(7,7,2),
\]
differential ranks \((6,1)\), and cohomology dimensions
\[
\boxed{(b_0,b_1,b_2)=(1,0,1)}.
\]
These are the Betti numbers of the sphere. The result is a finite-dimensional conforming de Rham complex with the correct cohomology at this first truncation; it is not by itself a proof of convergence to the smooth de Rham complex or of a full spectral approximation theorem.

## 4. What is and is not glued

The construction enforces continuity of scalar traces and tangential continuity of one-form traces. It does not impose matching normal derivatives or higher Sobolev regularity. It is therefore appropriate as a conforming weak de Rham complex, not as a claim that arbitrary piecewise polynomial representatives are globally smooth.

The Hodge mass matrices and metric adjoints from the one-hemisphere construction can now be assembled on the two charts, restricted to these matching subspaces, with boundary/interface treatment made explicit. A self-adjoint global Laplacian still requires a declared operator domain and integration-by-parts/interface conditions.

## 5. Relation to Q6

No Q6 chain map has been constructed. In particular, the matching dimensions \((7,7,2)\) at \(N=2\) are not evidence for the Q6 decomposition \(64=1+7+7+49\). The next algebraic step is to build global mass matrices on the constrained subspaces and test the resulting harmonic representatives and Laplacian blocks before attempting a Q6 transfer.
