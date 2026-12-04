# Exact D4 representation on the three M3 harmonic 1-modes

## Result

For the labelled orbit-edge chain complex with 64 vertices, 256 edges and
384 cyclic square 2-cells, the exact rational harmonic space
\[
\mathcal H^1_{\rm orb}=\ker B_1\cap\ker B_2^T
\]
has dimension three. The induced action of the M3-generated (D_4) group
on this space is not merely inferred from the Betti number: all eight signed
edge permutations were restricted to an exact rational basis.

In the ordered group elements
\[
1,R,R^2,R^3,S,SR,SR^2,SR^3,
\]
the character is
\[
\boxed{\chi_{\mathcal H^1}=(3,-3,3,-3,3,-3,3,-3).}
\]

The generator matrices in the computed rational basis are
\[
\boxed{\rho(R)=-I_3,\qquad \rho(S)=I_3.}
\]
They satisfy (R^4=S^2=I) and (SRS=R^{-1}) exactly. The representation
therefore factors through the quotient by its kernel
\[
D_4/\langle R^2,S\rangle\cong\mathbb Z_2.
\]
In particular, (R^2) and (S) act trivially, while the coset represented
by (R) acts by (-I_3).

Using the convention that the one-dimensional irreducible (B_1) has
(R\mapsto-1), (S\mapsto+1), the decomposition is
\[
\boxed{\mathcal H^1_{\rm orb}\cong 3B_1.}
\]
There is no (A_1,A_2,B_2), or (E) summand.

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
3. Compute a basis of the simultaneous kernel of (B_1) and (B_2^T)
   over \(\mathbb Q\).
4. Restrict each of the eight signed D4 edge actions to this three-dimensional
   space and compute the character.
5. Decompose the character using the four one-dimensional irreducibles
   (A_1,A_2,B_1,B_2) and the two-dimensional irreducible (E).

The executable audit is
`audits/audit_m3_d4_harmonic_h1_representation.py`; regression tests are
`tests/test_m3_d4_harmonic_h1_representation.py`.

## Interpretation boundary

The result establishes three independent harmonic cochains with identical
(D_4) transformation law (B_1). This is a representation-theoretic
classification of the topological harmonic sector. It does not by itself
identify them as physical polarizations, gauge fields, or propagating modes,
nor does it derive a dynamical action or dispersion relation.
