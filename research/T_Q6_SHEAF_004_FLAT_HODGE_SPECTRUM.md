# T-Q6-SHEAF-004 — Flat Hodge spectrum resolved by S6 types

## Scope

This audit advances the flat rank-five coefficient system from the cochain
character decomposition to the spectra of its three Hodge Laplacians. It does
not introduce curved transports.

## Operators

With the cellular coboundaries (D_0:C^0\to C^1) and
(D_1:C^1\to C^2), the scalar operators are

\[
L_0=D_0^T D_0,\qquad
L_1=D_0D_0^T+D_1^TD_1,\qquad
L_2=D_1D_1^T.
\]

The rank-five flat coefficient system gives (L_k\otimes I_5). Therefore
the scalar matrices have dimensions 64, 192, and 240, rather than forming
unnecessarily large 320, 960, and 1200 dimensional dense matrices.

## Spectral representation method

Each scalar Laplacian is diagonalized numerically. For each clustered
eigenspace, traces of the eleven S6 conjugacy-class representatives are
computed on that eigenspace. The coefficient character is obtained by
multiplication with the standard-fiber character (m_1-1). Multiplicities
are then computed using exact integer character inner products and the
Murnaghan–Nakayama values from T-Q6-SHEAF-003.

The code checks eigenspace invariance under all class representatives,
integrality of the rounded traces, and equality between the sum of
irreducible dimensions and the eigenspace dimension times five.

## Independent harmonic cross-check

The zero eigenspaces must recover:
- degree 0: one scalar constant mode, tensored with the standard 5D module;
- degree 1: no harmonic modes;
- degree 2: 111 scalar harmonic modes, hence 555 coefficient modes.

The degree-two harmonic S6 decomposition is compared directly against the
exact Euler-character decomposition in T-Q6-SHEAF-003. This is an independent
operator-kernel computation, not merely a reuse of the Euler identity.

## Epistemic status

**NUMERIC:** eigenvalues, eigenvalue clustering, eigenspace bases, and
restricted character traces depend on floating-point linear algebra.

**EXACT CONDITIONAL STEP:** once the eigenspace characters are correctly
resolved, multiplicities are exact integer character inner products.

**NOT CLAIMED:** exact algebraic-number eigenvalues, curved-connection
spectra, or classification of non-flat gauge classes.
