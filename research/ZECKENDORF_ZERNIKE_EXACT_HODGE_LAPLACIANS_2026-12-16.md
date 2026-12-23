# Exact metric adjoints and Hodge Laplacians over Q(log 2)

**Date:** 2026-12-16  
**Status:** EXACT_CERTIFICATE for the first nontrivial truncation \(N=2\); larger truncations and spherical gluing remain OPEN.

This continuation solves, rather than merely writes down, the finite Riesz systems from the polynomial de Rham construction.

## Coefficient field

The scalar mass entries are \(a+b\log2\). The adjoint coefficients generally require quotients of polynomials in \(L=\log2\), so the calculation is carried out in
\[
\mathbb Q(L),\qquad L=\log2.
\]
The implementation uses exact rational polynomial numerators and denominators; it does not approximate \(\log2\).

## Solved metric adjoints

For the degree-dependent mass matrices and exterior derivative matrices:
\[
D_0^*=M_0^{-1}D_0^TM_1,
\qquad
D_1^*=M_1^{-1}D_1^TM_2.
\]
Both systems are solved by exact Gauss–Jordan elimination over \(\mathbb Q(L)\). The audit re-substitutes the solutions into both Riesz identities.

## Hodge Laplacians

The three coefficient operators are assembled as
\[
\Delta_0=D_0^*D_0,
\]
\[
\Delta_1=D_0D_0^*+D_1^*D_1,
\]
\[
\Delta_2=D_1D_1^*.
\]
The audit verifies mass-weighted self-adjointness:
\[
M_k\Delta_k=(M_k\Delta_k)^T.
\]
For \(N=2\), the dimensions are \(6,6,1\); constants are in the kernel of \(\Delta_0\), and the top-degree operator is nonzero.

## Scope and next limitation

This is an exact finite-dimensional Hodge system on the stereographic disk chart. It is not yet a full-sphere Laplacian: no equatorial boundary condition, parity constraint, or two-chart gluing is imposed. The result also does not identify this polynomial complex with the Q6 cellular complex or its 49 mixed modes.

The current exact rational-function implementation is certified at \(N=2\). Expression growth must be controlled before asserting larger exact truncations. A next step is to exploit block decomposition by angular/parity sectors and then formulate hemisphere gluing.
