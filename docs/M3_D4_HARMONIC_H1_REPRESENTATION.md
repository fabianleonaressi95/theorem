# Exact D4 representation on the three M3 harmonic 1-modes

## Scope

This audit computes the representation of the M3-generated \(D_4\) action on
\[
\mathcal H^1_{\rm orb}=\ker B_1\cap\ker B_2^T
\]
for the labelled orbit-edge chain complex with 64 vertices, 256 edges and
384 cyclic square 2-cells. It does not infer a representation from the
dimension \(\beta_1=3\): it constructs an exact rational basis and restricts
the signed edge-permutation action to that basis.

## Exact procedure

1. Reconstruct the two generators
   \[
   R(b_1,b_2,b_3,s_1,s_2,s_3)
   =(b_1,b_2,b_3\oplus b_1\oplus b_2,s_2,1\oplus s_1,s_3),
   \]
   \[
   S(b_1,b_2,b_3,s_1,s_2,s_3)
   =(b_1,b_2,b_3,1\oplus s_1,s_2,s_3).
   \]
2. Build the orbit edge set and distinct cyclic square boundaries.
3. Compute a basis of the simultaneous kernel of \(B_1\) and \(B_2^T\)
   over \(\mathbb Q\).
4. Restrict each of the eight signed D4 edge actions to this three-dimensional
   space and compute the character in the ordered group elements
   \(1,R,R^2,R^3,S,SR,SR^2,SR^3\).
5. Decompose the character using the four one-dimensional irreducibles
   \(A_1,A_2,B_1,B_2\) and the two-dimensional irreducible \(E\).

The executable audit is
\`audits/audit_m3_d4_harmonic_h1_representation.py\`; regression tests are
\`tests/test_m3_d4_harmonic_h1_representation.py\`.

## Interpretation boundary

The resulting decomposition distinguishes the three topological harmonic
modes by their actual \(D_4\) transformation law. It does not by itself
identify them as physical polarizations, gauge fields, or propagating modes.
The exact decomposition and generator matrices are outputs of the audit and
must be copied into this record only after the test has run successfully.
