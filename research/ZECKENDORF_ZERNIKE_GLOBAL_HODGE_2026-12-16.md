# Exact global Hodge masses and Laplacians after equatorial gluing

**Date:** 2026-12-16  
**Status:** EXACT_CERTIFICATE for the finite (N=2) matched polynomial complex; global smooth operator domains and spectral convergence remain OPEN.

## Construction

Starting from the exact two-hemisphere trace-nullspace bases (B_0,B_1), assemble the chartwise metric masses as direct sums and pull them back:
[
M_0^{glob}=B_0^T(M_0^N\oplus M_0^S)B_0,qquad
M_1^{glob}=B_1^T(M_1^N\oplus M_1^S)B_1.
]
There is no trace restriction in degree two, so
[
M_2^{glob}=M_2^N\oplus M_2^S.
]
The southern top-form differential already carries the sign needed to express both charts in one global orientation. The top-form inner product is orientation-independent, hence its mass block is the ordinary positive direct sum.

The global metric adjoints are obtained by exact Riesz solves over \\(\mathbb Q(\log 2)\\):
[
(D_0^{glob})^*=(M_0^{glob})^{-1}(D_0^{glob})^TM_1^{glob},quad
(D_1^{glob})^*=(M_1^{glob})^{-1}(D_1^{glob})^TM_2^{glob}.
]
The three finite Hodge operators are
[
\Delta_0=D_0^*D_0,\quad
\Delta_1=D_0D_0^*+D_1^*D_1,\quad
\Delta_2=D_1D_1^*.
]

## Exact certificate at (N=2)

The audit verifies the two Riesz identities by exact substitution and the mass-weighted symmetry
[
M_k\Delta_k=(M_k\Delta_k)^T
]
in all three degrees. It also checks the constant scalar and globally oriented constant area-form representatives are harmonic. No decimal approximation to \\(\log 2\\) is used.

The global complex dimensions remain ((7,7,2)), with ranks ((6,1)) and Betti numbers ((1,0,1)), as established by the equatorial trace audit. The finite Hodge construction is consistent with those cohomology dimensions.

## Scope and limitations

- **EXACT_CERTIFICATE:** (N=2) global mass pullbacks, Riesz adjoints, mass-weighted symmetry, and the two explicit harmonic representatives.
- **OPEN:** positive-definiteness certificates for all higher truncations; larger exact symbolic solves; a complete self-adjoint operator domain with interface conditions; smoothness beyond matched traces; spectral convergence.
- **OPEN:** no Q6 chain map is established. In particular, no identification of the 49-dimensional Q6 mixed sector is inferred from finite polynomial dimensions.
