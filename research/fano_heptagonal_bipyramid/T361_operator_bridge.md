# T361 — Operator bridge: eight states, Fano labels, and Császár faces

**Scope:** exact finite operator identities and obstructions. This is not a geometric embedding or a continuous Jessen/Jitterbug deformation.

## 1. State-to-label coding

In \(\mathbb F_8=\mathbb F_2[\alpha]/(\alpha^3+\alpha+1)\), use bit encoding
\(a+b\alpha+c\alpha^2\mapsto a+2b+4c\). The nonzero powers have codes
\[
(1,\alpha,\alpha^2,\alpha^3,\alpha^4,\alpha^5,\alpha^6)
\leftrightarrow (1,2,4,3,6,7,5).
\]
Thus define \(c:\mathbb F_2^3\setminus\{0\}\to\mathbb Z_7\) by
\(c(\alpha^i)=i\). Zero is kept as a separate exceptional state.

Multiplication \(M(x)=\alpha x\) fixes zero and induces \(R(i)=i+1\) on the seven nonzero labels. The inversion permutation \(J(x)=x^{-1}\) for \(x\ne0\), \(J(0)=0\), induces \(S(i)=-i\). Therefore the coding conjugates these operators exactly on the seven-state orbit.

## 2. Face operators

For \(A_i=\{i,i+1,i+3\}\), \(B_i=\{i,i+2,i+3\}\):
\[
R(A_i)=A_{i+1},\quad R(B_i)=B_{i+1},
\]
\[
S(A_i)=B_{-i-3},\quad S(B_i)=A_{-i-3}.
\]
The induced maps are permutations of all 14 faces. Their vertex permutations induce signed simplicial chain maps in degrees 0, 1, 2. The exact audit checks
\[
\partial_1 P_1=P_0\partial_1,\qquad
\partial_2 P_2=P_1\partial_2
\]
for both generators, including orientation signs.

## 3. What does not extend

The state space has eight elements, whereas the Fano/Császár vertex set has seven. The zero state is fixed by \(M\), but the 7-cycle \(R\) has no fixed vertex. Consequently no map from all eight states to the seven vertices can intertwine \(M\) with \(R\). The correct equivariant correspondence is the restriction to the seven nonzero states, with zero retained as an exceptional fixed state.

The inversion map \(J\) is a permutation but is not \(\mathbb F_2\)-linear; the audit records an explicit additive counterexample. It is not to be conflated with a linear element of \(GL(3,2)\).

A nonzero additive translation \(T_a(x)=x+a\) also fails to preserve the seven nonzero states, since \(T_a(a)=0\). Thus translations act on the eight-state affine space, not as Fano/Császár vertex automorphisms.

## 4. Chain-level compatibility

The face complex has all 21 edges and the 14 triangles \(A_i,B_i\). For each vertex permutation, the script constructs induced edge and face permutations, including signs from sorting image vertices. It checks exact boundary commutation in degrees one and two. This proves these operators are simplicial automorphisms of the Császár complex.

## 5. Status

- **PROVED / EXACT_CERTIFICATE:** coding conjugacy on nonzero states; order-seven multiplication; inversion involution; exact 14-face permutations; signed chain-map identities; the zero-state extension obstruction; nonlinearity of inversion.
- **OPEN:** a geometric operator from a Jessen/Jitterbug realization to this simplicial complex; an ambient-space motion; any claimed continuous deformation between the sphere bipyramid and the torus.
- This is an operator-level bridge between the Fano labels and Császár face complex, not yet a geometric bridge from Jessen.

## Reproduction

~~~bash
python -m unittest discover -s research/fano_heptagonal_bipyramid -p 'test_jessen_fano_csaszar_operators.py' -v
python research/fano_heptagonal_bipyramid/jessen_fano_csaszar_operators.py
~~~
