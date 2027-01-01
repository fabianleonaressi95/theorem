# Q6 observer SO(3), six Majoranas and the CSS lift

**Dossier 23 — Supplement B**  
**Branch:** \`research/q6-observer-so3-majorana-v01\`  
**Parent:** PR #2015, Dossier 23  
**Status:** exact finite-dimensional Lie-algebra and Pauli-intertwiner certificate; not a symmetry of the zero-syndrome CSS code.

## 1. The actual Q6 Majorana frame

Use source tensor order \`(x1,x2,x3,x4,x5,x0)\` and the six Jordan–Wigner generators already audited in PR #2011, supported on \`(x4,x5,x0)\):
\[
\begin{aligned}
\gamma_1&=X_4,&\gamma_2&=Y_4,\\
\gamma_3&=Z_4X_5,&\gamma_4&=Z_4Y_5,\\
\gamma_5&=Z_4Z_5X_0,&\gamma_6&=Z_4Z_5Y_0.
\end{aligned}
\]
They are Hermitian and obey
\[
\{\gamma_a,\gamma_b\}=2\delta_{ab}I.
\]
The complex structure used in Dossier 23 is
\[
J_M\gamma_j=\gamma_{j+3},\qquad
J_M\gamma_{j+3}=-\gamma_j,\qquad j=1,2,3,
\]
and the three annihilation operators are
\[
c_j=\frac{\gamma_j+i\gamma_{j+3}}2.
\]

## 2. Simultaneous vector rotations

Let \(R\in SO(3)\) act on both ordered triples by the same real matrix:
\[
\begin{pmatrix}\gamma_1'\\\gamma_2'\\\gamma_3'\end{pmatrix}
=R\begin{pmatrix}\gamma_1\\\gamma_2\\\gamma_3\end{pmatrix},
\qquad
\begin{pmatrix}\gamma_4'\\\gamma_5'\\\gamma_6'\end{pmatrix}
=R\begin{pmatrix}\gamma_4\\\gamma_5\\\gamma_6\end{pmatrix}.
\]
This preserves the Clifford relations and commutes with \(J_M\). In complex-mode coordinates it is simply
\[
c'=Rc.
\]
Since \(R\) is real orthogonal and \(\det R=1\), this is the real \(SO(3)\) subgroup of the existing \(SU(3)\) action on the three modes. It is not a new independent colour assignment.

With the anti-Hermitian convention that yields the standard cyclic brackets, the spin-lift generators are
\[
\boxed{
\begin{aligned}
L_x&=-\tfrac12(\gamma_2\gamma_3+\gamma_5\gamma_6),\\
L_y&=-\tfrac12(\gamma_3\gamma_1+\gamma_6\gamma_4),\\
L_z&=-\tfrac12(\gamma_1\gamma_2+\gamma_4\gamma_5).
\end{aligned}}
\]
The exact source-matrix audit gives
\[
[L_x,L_y]=L_z,\quad [L_y,L_z]=L_x,\quad [L_z,L_x]=L_y,
\]
with zero residual. Each \(L_i\) is anti-Hermitian, its induced real \(6\times6\) matrix is traceless and commutes with \(J_M\), and
\[
[L_i,c_j]=\sum_k (A_i)_{kj}c_k.
\]
Thus the action is number-conserving. It preserves the total Majorana parity
\[
P_f=i^3\gamma_1\cdots\gamma_6=-Z_4Z_5Z_0.
\]

### The exact \(3\oplus1\) decomposition

Define the quadratic Casimir
\[
C=-(L_x^2+L_y^2+L_z^2).
\]
The audit verifies \(C^2=2C\), so \(C/2\) is the projector onto the spin-one part. In each of the two four-dimensional total-parity eigenspaces, the triplet projector has rank three and its complementary singlet projector has rank one. Therefore
\[
\mathcal H_{P_f=+1}\simeq\mathbf3\oplus\mathbf1,\qquad
\mathcal H_{P_f=-1}\simeq\mathbf3\oplus\mathbf1
\]
as \(SO(3)\)-representations. This recovers, now for the concrete real \(SO(3)\subset SU(3)\), the \(3+1\) chiral-spinor decomposition of the six-Majorana/Spin(6) representation. The generator polynomial \(L_i^3=-L_i\) is also checked exactly; the representation has integer spin and a \(2\pi\) rotation acts trivially.

The vector action on the six-dimensional Majorana space is \(SO(3)\). Its unitary implementation on the finite Fock space is the corresponding lift; the adjoint action on the Majorana generators is the stated vector rotation.

## 3. Exact transport to the 192-edge CSS representation

PR #2011 supplies the source-to-CSS Pauli dictionary for all six \(\gamma_a\). Each \(L_i\) is a sum of two bivectors, and each bivector is the product of two already-transported 192-edge Pauli words. The new audit expands all six terms, including phases and complete physical \(X/Z\) supports.

It then multiplies the Pauli sums in the full 192-qubit symplectic algebra and checks the three \(\mathfrak{so}(3)\) commutators exactly: every residual dictionary is empty. Therefore this is not merely a source-space Lie algebra: it has an exact Pauli-operator lift to the full 192-qubit Hilbert space.

Every generator commutes with the transported total parity. Since the six transported Majorana words preserve the 64-dimensional isometry image, their even products and the \(L_i\) preserve that same image.

## 4. The decisive limitation: not a symmetry of the protected CSS code

The parity-fixed 32-dimensional subspace is the direct sum of sixteen rank-two fibers labelled by \((x_1,x_2,x_3,x_4)\). The \(SO(3)\) action commutes with the spectator observables \(Z_1,Z_2,Z_3\) and with \(P_f\), but it does not commute with the active sector observables \(Z_4,Z_5\).

The exact source audit finds:
- all three \(L_i\) commute with \(P_f\);
- \(L_x,L_y\) do not commute with \(Z_4\), and none of the three commute with \(Z_5\);
- the leakage operator \((I-P_{\rm code})L_iP_{\rm code}\), with \(P_{\rm code}=\frac14(I+Z_4)(I+Z_5)\) on the active coordinates, is nonzero for every generator;
- the generators do not all commute with the CSS logical pair \((X_L,Z_L)\);
- they do not preserve the individual Majorana fiber pair \((X_M,Z_M)\).

Consequently:
1. the full parity-fixed direct sum is invariant;
2. individual rank-two fibers are not invariant;
3. the zero-syndrome \([[192,1,6]]\) CSS code space is not invariant;
4. this is not a transversal, local, or stabilizer-preserving logical gate of the protected CSS code.

The action mixes syndrome and logical coordinates while preserving the larger 64-dimensional isometry image. This distinction is essential: a Pauli representation on the isometry image is not the same thing as a symmetry of the zero-syndrome code space.

## 5. Epistemic status

| Claim | Status |
|---|---|
| Six Q6 Jordan–Wigner Majoranas satisfy \(Cl(6)\) | EXACT_CERTIFICATE (PR #2011) |
| The simultaneous triplet action preserves \(J_M\) | EXACT |
| The \(L_i\) satisfy \(\mathfrak{so}(3)\) | EXACT, zero residual |
| The induced action is the real \(SO(3)\subset SU(3)\) on the three modes | EXACT |
| Each fixed-parity 4D spinor sector decomposes as \(3\oplus1\) | EXACT, Casimir projectors have ranks 3 and 1 |
| Total Majorana parity is preserved | EXACT |
| Each \(L_i\) has an explicit two-term 192-edge Pauli lift | EXACT |
| The lifted brackets hold in the full 192-qubit Pauli algebra | EXACT, zero residual |
| The 64D Q6-to-CSS isometry image is invariant | EXACT |
| The zero-syndrome CSS code space is invariant | FALSE |
| Each rank-two Majorana fiber is invariant | FALSE |
| Geometric locality / transversal implementation | OPEN |
| Connection compatibility for a varying observer field | OPEN |
| Identification with physical spatial rotations in a material | OPEN |

## 6. Reproducibility

\`\`\`bash
python scripts/audit_q6_observer_so3_majorana.py
python -m unittest tests.test_q6_observer_so3_majorana -v
\`\`\`

The dedicated GitHub Actions workflow runs both checks on pushes and pull requests. The current successful run is linked in PR #2017.
