# T279 — H3 regular module inside the 240 oriented Q6 plaquettes

## Result

This audit constructs an explicit, exact \(H_3\)-equivariant injection
\[
T:\mathbb Q[H_3]\hookrightarrow C_2(Q_6),\qquad \dim\mathbb Q[H_3]=120,
\quad \dim C_2(Q_6)=240.
\]
It is stronger than an \(A_4\)-restricted correspondence: the full group
\(H_3=A_5\times C_2\), in the same Coxeter realization used by the H3 flag
Laplacian, acts on the Q6 cube by even permutations of five coordinates and
global bit-complementation.

The injection is an algebraic witness built from an explicit seed vector.
It is not claimed to be a canonical geometric identification.

## 1. The H3 action on Q6

Use the existing three generators \(a_1,a_2,a_3\in A_5\), with pair-product
orders \(5,3,2\). The Coxeter generators are \((a_i,1)\in A_5\times C_2\).
Act on six-bit cube vertices by
\[
(p,c)\cdot(x_0,\ldots,x_4,x_5)
=(x_{p^{-1}(0)}+c,\ldots,x_{p^{-1}(4)}+c,x_5+c)
\pmod2.
\]
This is a faithful subgroup of the cube automorphism group. It preserves the
cubical cell structure. On oriented square cells, coordinate permutation
reorders the two oriented axes; global complement has determinant \(+1\)
on each two-dimensional face. Hence it induces an orthogonal signed
permutation representation
\[
\rho_2:H_3\to O(C_2(Q_6)).
\]

## 2. Explicit orbit intertwiner

Order the 240 square faces lexicographically by axis pair and then by the
four fixed bits. Define an integer seed \(v\in C_2(Q_6)\) by
\[
v_i=((i+1)^3+3(i+1)^2+7(i+1)+11)\bmod101-50,
\quad i=0,\ldots,239.
\]
Define
\[
T(e_g)=\rho_2(g)v,\qquad g\in H_3.
\]
By construction,
\[
T\lambda(h)=\rho_2(h)T
\]
for the left regular action \(\lambda\) on \(\mathbb Q[H_3]\). The audit
checks the signed group action and verifies the identity for the Coxeter
generators. It also checks that the oriented square-boundary map is
equivariant on those generators.

The \(240\times120\) integer matrix \(T\) has rank 120 modulo the prime
\(1\,000\,003\). Therefore it has full column rank over \(\mathbb Q\), and
\[
\boxed{\mathbb Q[H_3]\hookrightarrow C_2(Q_6)}
\]
is an exact \(H_3\)-module embedding.

Because the signed permutation actions are orthogonal, \(G=T^TT\) is
positive definite and commutes with the regular \(H_3\)-action. Its polar
normalization
\[
U=T(T^TT)^{-1/2}
\]
is therefore an isometric \(H_3\)-intertwiner. This existence statement is
exact; the square-root expression is understood by positive spectral
functional calculus.

## 3. Why the operator identity still fails

Let \(D_2:C_2(Q_6)\to C_1(Q_6)\) be the oriented square-boundary matrix and
\[
F_{Q_6}=\frac1{240}D_2^TD_2.
\]
This is the positive-semidefinite face-energy operator. Since every one of
the 240 square boundaries has four unit edge coefficients,
\[
\operatorname{tr}F_{Q_6}=\frac{240\cdot4}{240}=4.
\]
For the 120-vertex H3 flag graph,
\[
\operatorname{tr}(L_{H_3}^2)=1440,\qquad
\operatorname{tr}(L_{H_3}^2/240)=6.
\]
For every isometry \(U:\mathbb R^{120}\to\mathbb R^{240}\),
\[
\operatorname{tr}(U^TF_{Q_6}U)\leq\operatorname{tr}F_{Q_6}=4.
\]
Consequently
\[
\boxed{U^TF_{Q_6}U\ne L_{H_3}^2/240.}
\]
This excludes the direct isometric compression even though a full
\(H_3\)-module embedding exists.

There is also a direct exact witness for the chosen seed:
\[
(T^TD_2^TD_2T)_{0,1}\ne0,\qquad (L_{H_3}^2)_{0,1}=0.
\]
Thus the unnormalised orbit map does not accidentally give the desired
quadratic operator either.

## 4. Interpretation

This closes an important representation-theoretic gap:

- the 120 H3 flags and 240 Q6 squares are not merely counts that happen to
  fit; the full H3 regular module occurs inside the oriented Q6 square-chain
  module;
- the coefficient \(1/240\) has a literal Q6 plaquette-energy meaning;
- nevertheless the induced Q6 energy is not the H3 quadratic Laplacian term
  under the natural isometric compression.

The explicit seed is a reproducible witness, not a canonical geometric
selection rule. A canonical seed, an intertwiner selected by additional
geometry/physics, or a different derived operator normalization remains
open. The audit does not derive De Aquino's response function or a physical
momentum operator.

## 5. Reproducibility

\`\`\`bash
python -m audits.t279_h3_q6_plaquette_intertwiner
python -m unittest tests.test_t279_h3_q6_plaquette_intertwiner -v
\`\`\`

The new audit uses only the Python standard library. The modular rank
certificate implies full rational rank because a nonzero 120-by-120 minor
modulo the prime is nonzero over the integers.

## 6. Epistemic ledger

| Claim | Status |
|---|---|
| \(H_3=A_5\times C_2\) acts faithfully on Q6 cubical cells | **PROVED** |
| The explicit \(240\times120\) orbit map is H3-equivariant | **PROVED** |
| Its rational rank is 120 | **EXACT_CERTIFICATE** |
| The regular H3 module embeds in \(C_2(Q_6)\) | **EXACT_CERTIFICATE** |
| Polar-normalized isometric H3-intertwiner exists | **PROVED** |
| Direct compression of \(D_2^TD_2/240\) equals \(L_{H_3}^2/240\) | **REFUTED** |
| Canonical geometric/physical seed and normalization | **OPEN** |
