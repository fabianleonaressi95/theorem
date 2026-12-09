# H3 flag Laplacian and the quadratic polynomial: operator audit

**Date:** 2026-12-06  
**Status:** exact consequences of the finite graph definition; geometric derivation of the coefficients remains OPEN.  
**Relation to prior work:** follow-up clarification to [PR #646](https://github.com/fabianleonaressi95/theorem/pull/646) and the existing [dodecahedron–icosahedron–Q6 quadratic-origin audit](DODECA_ICOSAHEDRON_Q6_QUADRATIC_ORIGIN_2026-11-30.md).

## 1. Purpose and correction of scope

The proposed scalar function is
\[
q(x)=\frac12+\frac{x}{120}+\frac{x^2}{240}.
\]
A natural question is whether it is selected by an operator built directly from the combinatorics of the 120 dodecahedral flags.

The prior audit already constructed the three-coloured H3 flag graph, its Laplacian, radial-shell quotients, the graph-Poisson Green function, and several Q6 incidence operators. It found that the unweighted flag-graph Green potential is not radial and that the tested shell/cut and Q6 incidence operators do not yield the proposed constant-curvature recurrence. This note records what follows if one nevertheless substitutes the flag Laplacian into the polynomial, and makes explicit why that substitution is a valid operator definition but **not a derivation of the coefficients**.

## 2. The canonical flag graph

Let \(\mathcal F\) be the set of 120 flags \(v\subset e\subset F\) of the regular dodecahedron. The three flag-adjacency involutions \(r_0,r_1,r_2\) change respectively the vertex, edge, or face while holding the other two entries fixed. They satisfy the H3 Coxeter relations
\[
r_i^2=1,\qquad (r_0r_1)^5=(r_1r_2)^3=(r_0r_2)^2=1.
\]

Let \(S_i\) be the permutation matrix of the \(i\)-th adjacency on \(\mathbb R^{\mathcal F}\). Each \(S_i\) is symmetric and involutive. Define
\[
A_{\rm flag}=S_0+S_1+S_2,\qquad
L_{\rm flag}=3I-A_{\rm flag}.
\]
The graph is connected, simple and 3-regular. Thus \(L_{\rm flag}\) is a real symmetric positive-semidefinite matrix, with
\[
\ker L_{\rm flag}=\operatorname{span}\{\mathbf1\}.
\]
The determinant character of H3 changes sign under each generator, so the flag graph is bipartite. Consequently the adjacency spectrum is symmetric about zero, and the Laplacian spectrum is symmetric about \(3\).

## 3. The polynomial functional calculus

One may define
\[
Q_{\rm flag}:=q(L_{\rm flag})
=\frac12I+\frac1{120}L_{\rm flag}
+\frac1{240}L_{\rm flag}^2.
\]
This is a canonical, finite-range, symmetric operator once the flag graph and the polynomial have both been specified. It is not, by itself, evidence that the dodecahedral geometry selects the coefficients \(1/120\) and \(1/240\).

The spectral theorem gives
\[
\operatorname{Spec}(Q_{\rm flag})
=\left\{q(\lambda):\lambda\in\operatorname{Spec}(L_{\rm flag})\right\}.
\]
For a 3-regular graph, \(0\leq\lambda\leq6\). Since
\[
q'(\lambda)=\frac{1+\lambda}{120}>0
\quad(\lambda\geq0),
\]
we obtain the exact enclosure
\[
\boxed{\frac12 I\preceq Q_{\rm flag}\preceq\frac7{10}I.}
\]
In particular, \(Q_{\rm flag}\) is strictly positive definite and invertible. This conclusion is conditional only on the stated graph definition; it does not require numerical diagonalization.

Expanding in adjacency powers gives
\[
Q_{\rm flag}
=\frac9{16}I-\frac1{30}A_{\rm flag}
+\frac1{240}A_{\rm flag}^2.
\]
Thus it has propagation at most two in the flag graph: its matrix entries vanish between flags at graph distance greater than two.

The first two spectral moments of the 3-regular graph determine its trace exactly:
\[
\operatorname{tr}L_{\rm flag}=3\cdot120=360,
\]
\[
\operatorname{tr}(L_{\rm flag}^2)
=120\cdot3^2+\operatorname{tr}(A_{\rm flag}^2)
=1080+360=1440.
\]
Therefore
\[
\boxed{\operatorname{tr}Q_{\rm flag}
=60+\frac{360}{120}+\frac{1440}{240}=69.}
\]
Equivalently, the mean eigenvalue of \(Q_{\rm flag}\) is \(69/120=23/40\).

These are exact consequences of regularity and the chosen polynomial. They do not determine the full spectrum of \(L_{\rm flag}\), nor do they identify the polynomial as a geometrically preferred one.

## 4. Why this is not yet the desired derivation

There are three logically different statements:

1. **Definition:** given \(L_{\rm flag}\), the matrix \(q(L_{\rm flag})\) is well-defined.
2. **Spectral consequence:** its eigenvalues are \(q(\lambda)\), with the positivity and trace bounds above.
3. **Geometric derivation:** the flag incidence, a variational principle, a response law, or a symmetry principle forces the coefficients in \(q\).

Only the first two statements follow from the construction in this note. The third is OPEN.

In particular, \(Q_{\rm flag}\) is not the graph Green operator \(L_{\rm flag}^{+}\): it acts on the constant mode by \(q(0)=1/2\), whereas the Laplacian pseudoinverse annihilates that mode. Nor does the existence of the polynomial functional calculus imply that the scalar variable \(x\) in the original response law is a Laplacian eigenvalue, a graph distance, or a shell index. Those identifications require separate definitions and evidence.

The discrete-difference identity
\[
\Delta^2q(k)=q(k+2)-2q(k+1)+q(k)=\frac1{120}
\]
is an identity on the integer argument \(k\). It must not be conflated with a statement about \(L_{\rm flag}\). Also,
\[
q'(0)=\frac1{120},\qquad \Delta q(0)=\frac1{80};
\]
the derivative and the first forward difference at zero are different quantities.

## 5. Exact next tasks

The next operator-level work should be limited to the following falsifiable tasks.

1. **Exact H3 certificate.** Replace the floating-point reflection enumeration used in the existing flag audit by exact matrices over \(\mathbb Q(\sqrt5)\), or provide an exact Coxeter-group presentation/permutation certificate. Verify all 120 elements and all three adjacency permutations.
2. **Full flag-Laplacian spectrum.** Compute the characteristic polynomial and eigenvalue multiplicities of \(L_{\rm flag}\) exactly. A representation-theoretic route may decompose the regular representation of H3 and diagonalize the sum of the three simple-reflection operators on each irreducible block.
3. **Independent coefficient-selection principle.** Specify an observable and a variational, probabilistic, or dynamical law from which the coefficients \(1/120\) and \(1/240\) follow without inserting them into the definition.
4. **Comparison with existing negative tests.** Any proposed operator must be checked against the already recorded non-radial Green potential, radial-shell residual, cut-chain residual, signed-A5 orbit/stabilizer obstruction, and Q6 square-incidence residual. A new weighted or coupled operator must have its weights derived independently, not fitted to the target polynomial.
5. **Reproducibility.** Add exact tests for the group relations, graph counts, characteristic polynomial, and the claimed coefficient-selection theorem before upgrading any result status.

## 6. Epistemic classification

| Claim | Status |
|---|---|
| 120 dodecahedral flags and three flag adjacencies | Exact finite combinatorics |
| \(L_{\rm flag}=3I-A_{\rm flag}\) is symmetric PSD with one-dimensional kernel | Exact graph theorem |
| Flag graph is bipartite; Laplacian spectrum is symmetric about 3 | Exact from the Coxeter determinant character |
| \(Q_{\rm flag}=q(L_{\rm flag})\) is positive definite with spectrum in \([1/2,7/10]\) | Exact conditional operator consequence |
| \(\operatorname{tr}Q_{\rm flag}=69\) | Exact conditional trace identity |
| Full exact spectrum over \(\mathbb Q(\sqrt5)\) | OPEN |
| A geometric/dynamical principle selecting \(q\) | OPEN |
| Derivation of the original quadratic response law from flag incidence | OPEN |

**Conclusion.** The polynomial can be applied to the canonical H3 flag Laplacian, and this yields a well-defined positive finite-range operator with exact bounds and trace. That construction does not explain why this polynomial, rather than any other polynomial, should be chosen. The coefficient-origin question remains open and must be solved by an independent geometric or dynamical principle.


## 7. Exact rational permutation certificate and full spectrum

The floating-point reflection enumeration is no longer needed to compute the abstract H3 flag-graph spectrum. We use the standard group isomorphism
\[
H_3\cong A_5\times C_2.
\]
Write permutations in \(S_5\) by their image tuples on \(\{0,1,2,3,4\}\). The following three even permutations are double transpositions:
\[
a_0=(0,2,1,4,3),\quad
a_1=(1,0,3,2,4),\quad
a_2=(0,4,3,2,1).
\]
Set
\[
r_i=(a_i,1)\in A_5\times C_2.
\]
Each \(r_i\) is an involution, and direct exact permutation composition gives
\[
\operatorname{ord}(r_0r_1)=5,\quad
\operatorname{ord}(r_1r_2)=3,\quad
\operatorname{ord}(r_0r_2)=2.
\]
The three elements generate all 120 elements of \(A_5\times C_2\). Since the Coxeter group \([5,3]\) has order 120, this gives an isomorphism from the H3 Coxeter presentation to this rational permutation model. Right multiplication by \(r_0,r_1,r_2\) constructs the 120-vertex, 3-regular flag Cayley graph exactly.

The implementation is audits/h3_flag_exact_spectrum.py; regression tests are in tests/test_h3_flag_exact_spectrum.py. The construction uses only finite permutation composition and integer matrices. SymPy is used only for the exact characteristic-polynomial computation (install the symbolic extra with pip install -e '.[symbolic]').

The exact Laplacian characteristic polynomial is
\[
\begin{aligned}
\chi_L(t)={}&t(t-6)(t-4)^6(t-2)^6\\
&\cdot(t^4-16t^3+91t^2-216t+181)^3\\
&\cdot(t^4-12t^3+48t^2-74t+35)^4\\
&\cdot(t^4-12t^3+48t^2-70t+23)^4\\
&\cdot(t^4-8t^3+19t^2-12t+1)^3\\
&\cdot(t^5-18t^4+123t^3-394t^2+581t-306)^5\\
&\cdot(t^5-12t^4+51t^3-92t^2+65t-12)^5.
\end{aligned}
\]
The factor degrees with multiplicities sum to
\[
1+1+6+6+4(3+4+4+3)+5(5+5)=120.
\]
All factors are irreducible over \(\mathbb Q\) as returned by exact factorization. The displayed exponents are algebraic multiplicities of each irreducible factor, not multiplicities of each individual root.

For orientation, the 30 distinct real eigenvalues (rounded to six decimal places) and their individual multiplicities are:
\[
\begin{array}{r|r@{\qquad}r|r}
\lambda& m&\lambda&m\\\hline
0.000000&1&0.097887&3\\
0.278585&5&0.454991&4\\
0.824429&3&0.845793&4\\
1.111617&5&1.171994&5\\
2.000000&6&2.097887&3\\
2.169791&4&2.315355&5\\
2.533563&5&2.560594&4\\
2.824429&3&3.175571&3\\
3.439406&4&3.466437&5\\
3.684645&5&3.830209&4\\
3.902113&3&4.000000&6\\
4.828006&5&4.888383&5\\
5.154207&4&5.175571&3\\
5.545009&4&5.721415&5\\
5.902113&3&6.000000&1
\end{array}
\]
The multiplicities sum to 120. The spectrum is symmetric under \(\lambda\mapsto6-\lambda\), as required by bipartiteness of the 3-regular flag graph.

**Consequence for the proposed polynomial.** Since \(q'(\lambda)=(1+\lambda)/120>0\) on \([0,6]\), the 30 distinct Laplacian eigenvalues remain distinct under \(q\). Thus \(q(L_{\rm flag})\) has 30 distinct eigenvalues, with the same multiplicities as the corresponding Laplacian eigenvalues, obtained exactly by applying
\[
q(\lambda)=\frac12+\frac{\lambda}{120}+\frac{\lambda^2}{240}
\]
to the roots of the displayed algebraic factors. The exact characteristic polynomial of \(L_{\rm flag}\) is now established for the abstract H3 flag graph; the independent geometric/dynamical selection of \(q\) is still OPEN.

**Validation boundary.** The finite group presentation, group order, adjacency matrix, integer Laplacian, and characteristic polynomial are exact. The six-decimal eigenvalue table is numerical display data derived from the exact factors. This proves the spectrum of the abstract Coxeter flag graph; the separate coordinate-level matching to a particular embedded regular dodecahedron remains an identification step, not a spectral uncertainty.


## 8. Exact sign obstruction: not a Markov or positive averaging kernel

The (C_2) coordinate in (A_5\times C_2) changes under each of the three generators. It therefore gives an exact bipartition of the Cayley graph. In particular, the graph has no triangles, so
[
(A_{\rm flag}^2)_{ij}=0
\quad\text{whenever }i\sim j.
]
Using
[
Q_{\rm flag}=\frac9{16}I-\frac1{30}A_{\rm flag}
+\frac1{240}A_{\rm flag}^2,
]
we obtain the following exact entries:

- On the diagonal, ((A^2)_{ii}=3), hence
  [
  (Q_{\rm flag})_{ii}=\frac9{16}+\frac3{240}=\frac{23}{40}.
  ]
- For every flag-graph edge (i\sim j), triangle-freeness gives
  [
  (Q_{\rm flag})_{ij}=-\frac1{30}.
  ]
- Since (L_{\rm flag}\mathbf1=0), every row sum is
  [
  Q_{\rm flag}\mathbf1=q(0)\mathbf1=\frac12\mathbf1.
  ]

Consequently (Q_{\rm flag}) is **not entrywise nonnegative**. It is not a Markov transition matrix, nor a positive averaging kernel. Multiplying it by two fixes the row sum to one but leaves the edge entries equal to (-1/15), so normalization does not repair positivity. This rules out the direct interpretation of this particular (Q_{\rm flag}) as a one-step probability transition or positive averaging operator.

This is a structural obstruction, not a numerical observation. It does **not** rule out interpretations as a positive-definite quadratic form, a signed/nonlocal response operator, or a component of a larger coupled system. Those require their own definitions and tests.

The exact rational implementation is in `exact_quadratic_operator()` and `exact_quadratic_kernel_audit()`; regression coverage checks the diagonal, every edge entry, and all row sums. The coefficient-selection principle remains OPEN.
