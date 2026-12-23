# T-Q6-SHEAF-002 — S6-equivariant rank-five coefficient complex

**Status:** implementation and tests added; CI is the verification gate.

## Scope

This extension reuses the established Q6 cubical cell structure rather than
rebuilding the rank-two curved connection of #1448 or the lattice Bianchi
audit of #1449. It constructs the ordinary flat cellular cochain complex
on the cubical 2-skeleton and tensors it with the five-dimensional standard
irreducible representation of S6:

\[
V_{\mathrm{std}}=\{x\in\mathbb R^6:\sum_i x_i=0\},\qquad
C^k(Q_6;V_{\mathrm{std}})=C^k(Q_6;\mathbb R)\otimes V_{\mathrm{std}}.
\]

The action of S6 permutes the six cube coordinates. On the coefficient
fiber it acts by the standard representation. On oriented square cells
the coordinate permutation contributes the sign required to restore
increasing-axis orientation.

## Identities under test

For the five adjacent transpositions generating S6, the audit checks

\[
D_0\rho_0(g)=\rho_1(g)D_0,\qquad
D_1\rho_1(g)=\rho_2(g)D_1,
\]

as well as \(D_1D_0=0\), and orthogonality of the five-dimensional
fiber representation. The cubical incidence counts remain 64 vertices,
192 edges and 240 square faces.

The cellular boundary formulas are exact integer formulas. The representation
is expressed in an orthonormal numerical basis, so the intertwining checks
are floating-point tests with tolerance \(10^{-12}\), not a formal proof
in Lean or an exact algebraic-number certificate.

## Epistemic status

- **EXACT_COMBINATORIAL:** cell indexing, oriented cubical boundary formulas,
  and the fact that adjacent transpositions generate S6.
- **NUMERIC:** orthogonal fiber matrices and generator intertwining residuals.
- **OPEN:** exact symbolic representation certificate; classification of
  equivariant gauge classes for curved edge connections; spectral decomposition
  by S6 irreducibles; any continuum Cartan/Weitzenbock identification.

This is a flat equivariant coefficient system. It does not imply that generic
curved edge transports from #1448 are S6-equivariant or gauge-equivalent to it.
