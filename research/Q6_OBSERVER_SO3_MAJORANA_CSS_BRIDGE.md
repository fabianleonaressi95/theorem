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


## 7. Spherical frame, polar singularity and the 2π holonomy ambiguity

This subsection records the observer-frame qualification needed before identifying the internal SO(3) action with spatial parallel transport.

### 7.1 The orthonormal frame is local, not global

On a round sphere of radius \(R\), the usual spherical orthonormal coframe is
\[
e^1=R\,d\theta,\qquad e^2=R\sin\theta\,d\phi.
\]
The azimuthal leg degenerates at the poles, where \(\sin\theta=0\). This is a frame singularity, not a curvature singularity. There is no globally smooth orthonormal frame on \(S^2\), consistently with the non-triviality of its tangent bundle (equivalently, the hairy-ball obstruction). One must use local frames and their transition rotations on overlaps.

### 7.2 Latitude holonomy and sign conventions

For the latitude \(\theta=\theta_0\), the oriented spherical-cap area is
\[
\mathcal A(\theta_0)=2\pi R^2(1-\cos\theta_0),
\qquad
\frac{\mathcal A}{R^2}=2\pi(1-\cos\theta_0).
\]
Gauss--Bonnet gives the Levi-Civita parallel-transport angle modulo \(2\pi\). In a chosen spherical frame, the connection integral is represented by an angle proportional to \(2\pi\cos\theta_0\), with its sign depending on the orientation of the loop, the ordering of the frame legs, and the convention for the connection one-form.

To make the full-turn comparison unambiguous, choose the paired signed conventions
\[
\Omega_{\rm frame}=2\pi\cos\theta_0,
\qquad
\Omega_{\rm geom}=-2\pi(1-\cos\theta_0).
\]
Then
\[
\Omega_{\rm frame}-\Omega_{\rm geom}=2\pi.
\]
Equivalently, reversing both orientations gives a difference of \(-2\pi\). The often-written positive cap angle \(2\pi(1-\cos\theta_0)\) and the positive frame expression \(2\pi\cos\theta_0\) must **not** be subtracted as if they used the same signed convention: their raw difference is not generally \(2\pi\). The invariant statement is equality of the corresponding holonomies modulo a full turn, after the orientation convention is fixed.

### 7.3 Why the Majorana representation gives the same operator

The generators \(L_i\) used in this dossier are anti-Hermitian. Thus the eigenvalues of \(L_z\) in a fixed-parity four-dimensional sector are
\[
\operatorname{spec}(L_z)=\{-i,0,+i,0\}.
\]
Equivalently, the Hermitian angular-momentum generator \(J_z=-iL_z\) has weights \(\{-1,0,+1,0\}\). This is the integer-spin \(\mathbf3\oplus\mathbf1\) representation certified by the Casimir.

Consequently,
\[
\exp(\pm2\pi L_z)=I
\]
on each fixed-parity sector, and hence on their direct sum. The two frame descriptions whose signed angles differ by one full turn therefore induce the same operator on the six-Majorana representation. A half-integer-spin representation would not have this property: a \(2\pi\) turn acts as \(-I\) there.

### 7.4 Scope of the robustness statement

This establishes robustness under the specific full-turn ambiguity between the local spherical-frame connection integral and the geometric parallel-transport angle. It does not say that the connection one-forms are identical, that the frame is globally regular, or that arbitrary changes of local frame leave a connection matrix unchanged. Under a general local frame rotation, the connection transforms by its gauge-transformation law and the parallel-transport operator is compared with the appropriate endpoint-frame transformations.

It also does not yet identify the internal SO(3) with the full spacetime spin connection, nor establish boost covariance, non-inertial compatibility, or preservation of the protected CSS code. Those remain separate open obligations.

**Epistemic status:** the frame obstruction and Gauss--Bonnet full-turn comparison are standard differential geometry; the identity \(\exp(\pm2\pi L_z)=I\) is an exact consequence of the already audited integer-spin Majorana representation. The identification with a physical observer connection remains **OPEN**.
