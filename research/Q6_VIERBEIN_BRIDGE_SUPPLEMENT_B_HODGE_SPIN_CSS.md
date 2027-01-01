# Dossier 23 — Supplement B: Hodge Spin lift on the existing Q6 Jordan–Wigner frame

## B.1 Do not conflate the two involution/complex-structure operators

The Hodge operator on Lorentzian two-forms satisfies \(*^2=-I\). Its Majorana representative is the orthogonal complex structure
\[
J_H\gamma_i=\gamma_{i+3},\qquad
J_H\gamma_{i+3}=-\gamma_i,\qquad J_H^2=-I.
\]
This is distinct from the anti-twin exchange \(J_{\rm AT}\) with \(J_{\rm AT}^2=+I\). They are not interchangeable.

## B.2 Use the existing Q6 Jordan–Wigner frame

Use the already established tensor order \((x_1,x_2,x_3,x_4,x_5,x_0)\), with the six Majoranas acting on \((x_4,x_5,x_0)\):
\[
\begin{aligned}
\gamma_1&=X_4,&\gamma_2&=Y_4,\\
\gamma_3&=Z_4X_5,&\gamma_4&=Z_4Y_5,\\
\gamma_5&=Z_4Z_5X_0,&\gamma_6&=Z_4Z_5Y_0.
\end{aligned}
\]
The Hodge complex structure is implemented on the spinor space by the unitary Spin(6) lift
\[
U_H=\prod_{i=1}^3\exp\!\left(-\frac{\pi}{4}\gamma_i\gamma_{i+3}\right)
=\prod_{i=1}^3\frac{I-\gamma_i\gamma_{i+3}}{\sqrt2}.
\]
It satisfies
\[
U_H\gamma_iU_H^\dagger=\gamma_{i+3},\qquad
U_H\gamma_{i+3}U_H^\dagger=-\gamma_i.
\]
It preserves total fermion parity and is an exact unitary on the existing 64D Q6 source space (identity on the spectator coordinates). With the convention (P_f=i^3gamma_1cdotsgamma_6), the lift also obeys the exact spin-cover identities
\[
U_H^2=iP_f,\qquad U_H^4=-I.
\]
Thus the order-four Hodge action on the six-dimensional Majorana vector lifts to an order-eight operator on the spinor space.

## B.3 The observer spatial \(SU(2)\) action

The diagonal spatial rotations act identically on the two Majorana triplets. A Hermitian Lie-algebra basis is
\[
\begin{aligned}
L_1&=-\frac{i}{2}(\gamma_2\gamma_3+\gamma_5\gamma_6),\\
L_2&=-\frac{i}{2}(\gamma_3\gamma_1+\gamma_6\gamma_4),\\
L_3&=-\frac{i}{2}(\gamma_1\gamma_2+\gamma_4\gamma_5).
\end{aligned}
\]
The exact matrix audit verifies
\[
[L_a,L_b]=i\epsilon_{abc}L_c,\qquad [U_H,L_a]=0.
\]
Thus the observer rotation algebra and the Hodge-duality \(U(1)\) are compatible: at the Lie-algebra level they sit in the \(\mathfrak u(3)\) centralizer of \(J_H\).

On the 8D active spinor factor, the Casimir \(C=L_1^2+L_2^2+L_3^2\) has eigenvalues \(2\) (multiplicity 6) and \(0\) (multiplicity 2). The representation therefore decomposes as
\[
\mathcal H_{\rm spinor}\cong 2\,V_{j=1}\oplus2\,V_{j=0}.
\]
The 64D Q6 source space adds the eightfold spectator multiplicity. This is an exact representation decomposition, not a claim about a physical particle multiplet.

## B.4 Exact transport through the existing CSS isometry — and its obstruction

The PR #1522 isometry uses
\[
X_j\mapsto E_j,\quad Z_j\mapsto S_j\quad(j=1,\ldots,5),
\qquad X_0\mapsto X_L,\quad Z_0\mapsto Z_L.
\]
Because the six \(\gamma_i\) are already transported as explicit Pauli words by the existing Q6 Majorana audit, \(U_H\) and the \(L_a\) transport to exact operators on the 192-edge isometry image. They preserve that 64D image. \(U_H\) also preserves total fermion parity.

However, this is **not** a symmetry of the zero-syndrome \([[192,1,6]]\) code space, nor of each selected two-dimensional parity-fixed sector fibre. The exact conjugations include
\[
U_H Z_4U_H^\dagger=X_5X_0
\quad\longmapsto\quad E_5X_L,
\]
which anticommutes with \(S_5\), and
\[
U_H Z_0U_H^\dagger=X_4X_5
\quad\longmapsto\quad E_4E_5,
\]
which changes the \(S_4,S_5\) syndromes. Thus the Hodge lift preserves the larger 64D isometry image while moving between its syndrome sectors.

The already defined parity-fixed fibre Pauli pair
\[
X_M=i\gamma_4\gamma_5=-X_5X_0,\qquad
Z_M=i\gamma_5\gamma_6=-Z_0
\]
is transformed as
\[
U_H X_M U_H^\dagger=-Z_4\mapsto-S_4,\qquad
U_H Z_M U_H^\dagger=-X_4X_5\mapsto-E_4E_5.
\]
So it does not preserve the same two-dimensional fibre qubit. It transports that Pauli pair into a stabilizer observable and a syndrome-changing operator. The anticommutation algebra remains exact, but the fibre interpretation changes.

This is a useful exact obstruction, not a failure of the Hodge–Majorana intertwiner. It says that the electromagnetic duality is represented on the larger Q6/CSS isometry image, not as a protected logical symmetry of the selected CSS code space.

## B.5 Spatial \(SU(2)\) also mixes the selected syndrome/logical labels

The transported \(L_a\) are sums of products of the physical 192-edge Majorana Pauli words. The audit verifies their \(\mathfrak{su}(2)\) commutators and parity preservation. It also checks that the generators do not all commute with the selected \(S_4,S_5\) checks or with both original CSS logical Pauli operators. Therefore the full observer \(SU(2)\) action is a representation on the 64D isometry image, not a symmetry of the zero-syndrome code or of each fixed two-dimensional sector fibre.

The exact finite-dimensional representation exists; the stronger code-preserving equivariance does not hold for this particular noncanonical \((v,\chi)=(e_0,x_0)\) splitting and selected syndrome frame.

## B.6 Validation

Run:
\`\`\`bash
python scripts/audit_q6_hodge_spin_q6_css.py
python -m unittest tests.test_q6_hodge_spin_q6_css -v
\`\`\`
The audit uses only the Python standard library for the Hodge/Spin/SU(2) matrices and reuses the already-certified PR #1522 source-to-CSS isometry dictionary for the physical syndrome calculation.

**Epistemic status**
- **EXACT_CERTIFICATE:** Hodge complex structure, its Spin lift on the actual Q6 Jordan–Wigner frame, the diagonal \(\mathfrak{su}(2)\) algebra, commutation of spatial rotations with Hodge duality, and the spinor Casimir decomposition.
- **EXACT_TRANSPORT:** the induced operators act on the 64D Q6-to-CSS isometry image and preserve total fermion parity.
- **EXACT_OBSTRUCTION:** the Hodge lift and full diagonal spatial \(SU(2)\) do not preserve the selected zero-syndrome CSS code/fixed sector fibres.
- **OPEN:** a different symmetry-adapted CSS splitting or a larger stabilizer family on which the full observer group acts; geometric locality of the transported generators; connection compatibility for varying observers.
- **NOT CLAIMED:** a protected logical symmetry, physical Majorana zero modes, or a full Lorentz action by Euclidean Clifford automorphisms.
