# GEOM-BB-28 — Local Q6 connection, complex-structure bundle, and the parity-even exchange lift

## 1. Question

GEOM-BB-27 established two linear maps covering the same exchange of the two three-dimensional channel subspaces:
\[
E_0=\begin{pmatrix}0&M\\M&0\end{pmatrix},
\qquad
E=\begin{pmatrix}0&M\\-M&0\end{pmatrix},
\]
where
\[
M=\frac19\begin{pmatrix}-1&-4&8\\-4&-7&-4\\8&-4&-1\end{pmatrix},
\quad M^T=M,\quad M^2=I,\quad\det M=1.
\]
The first is in O(6) with determinant -1; the second is in SO(6) with square -I.

The new question is whether the local Q6 spin connection can generate or select the compensating sign, and whether the fermionic complex-structure bundle and total parity provide a principled selection rule.

**Conclusion:** the local spatial connection alone does not generate or distinguish the two lifts. It takes values in the block-diagonal algebra \(\mathfrak{so}(3)\oplus\mathfrak{so}(3)\), and the one-channel reversal \(C=\operatorname{diag}(-I_3,I_3)\) is outside its connected structure group. However, if the Q6 Fock bundle is required to preserve (i) its chosen \(SO(3)\)-valued relative complex-structure family \(J_Q\), and (ii) total fermion parity, then the admissible exchange is the Spin branch \(E\), not \(E_0\). This is a conditional, mathematically precise selection principle: the extra sign is a discrete equivariant lift datum fixed by the Fock-bundle requirements, not a holonomy produced by the spatial connection.

## 2. Local connection on the two channels

Write the two local spatial connections as
\[
\omega_L\in\Omega^1(X,\mathfrak{so}(3)),\qquad
\omega_R\in\Omega^1(X,\mathfrak{so}(3)),
\]
and the six-dimensional connection as
\[
\boxed{\Omega=\begin{pmatrix}\omega_L&0\\0&\omega_R\end{pmatrix}
\in\Omega^1(X,\mathfrak{so}(3)\oplus\mathfrak{so}(3)).}
\]
For a path \(c\), its parallel transport is
\[
D_c=\operatorname{diag}(R_L(c),R_R(c)),\qquad R_L,R_R\in SO(3).
\]
Consequently \(\det D_c=+1\). The connection preserves the orientation of each channel separately.

Let
\[
C=\operatorname{diag}(-I_3,I_3).
\]
Then
\[
C^2=I_6,\qquad \det C=-1,
\qquad C\Omega C^{-1}=\Omega.
\]
But \(-I_3\notin SO(3)\), so \(C\notin SO(3)\times SO(3)\). No path-ordered exponential of this block-diagonal spatial connection can equal \(C\), or generate it continuously. In particular, adding curvature or changing the path cannot produce the missing channel-orientation reversal.

The two exchange candidates nevertheless act identically by conjugation on this connection:
\[
E_0\Omega E_0^{-1}
=E\Omega E^{-1}
=\begin{pmatrix}M\omega_RM^{-1}&0\\0&M\omega_LM^{-1}\end{pmatrix}.
\]
The same identity holds for curvature. Thus **connection covariance by itself cannot distinguish Pin from Spin**.

## 3. The relative complex-structure bundle does distinguish them

For \(Q\in SO(3)\), set
\[
J_Q=\begin{pmatrix}0&-Q^T\\Q&0\end{pmatrix},
\qquad J_Q^2=-I_6.
\]
Under independent local rotations \(D=\operatorname{diag}(R_L,R_R)\),
\[
D J_QD^{-1}=J_{Q'},\qquad
Q'=R_R Q R_L^{-1}\in SO(3).
\]
Thus the local connection transports the family \(\mathcal J_{SO(3)}=\{J_Q:Q\in SO(3)\}\) covariantly.

For the eye-exchange frame matrix \(M\), direct block multiplication gives
\[
\boxed{EJ_QE^{-1}=J_{M Q^T M^{-1}}.}
\]
Since \(M\in SO(3)\), the transformed parameter remains in \(SO(3)\). The Spin candidate preserves the chosen complex-structure family.

For the unsigned exchange,
\[
\boxed{E_0J_QE_0^{-1}=-J_{M Q^T M^{-1}}.}
\]
Equivalently, it sends \(J_Q\) to \(J_{-Q'}\). But
\[
\det(-Q')=-1
\]
in dimension three, so \(-Q'\notin SO(3)\). The Pin candidate leaves the selected \(SO(3)\)-component of the complex-structure bundle. It would be admissible only if the theory enlarged the structure space from \(SO(3)\) to the other component of \(O(3)\), or treated \(J\) and \(-J\) as physically equivalent.

This is the first selection criterion: if the Fock polarization/annihilation-operator structure is part of the transported Q6 data, exchange must use \(E\).

## 4. Fermion parity gives the same selection

Let
\[
\omega=\gamma_1\gamma_2\gamma_3\gamma_4\gamma_5\gamma_6,
\qquad \omega^2=-1,
\qquad P_f=-i\omega.
\]
For an orthogonal transformation \(T\in O(6)\), its induced Clifford automorphism acts on the volume element by
\[
\alpha_T(\omega)=\det(T)\,\omega.
\]
Therefore:
- \(\det E_0=-1\): the Pin lift is odd and reverses \(P_f\);
- \(\det E=+1\): either Spin lift is even and commutes with \(P_f\).

More explicitly, a Pin lift of \(E_0\) is a product of three unit reflection normals. It has odd Clifford degree and conjugates \(\omega\mapsto-\omega\). A Spin lift of \(E\) has even Clifford degree and preserves \(\omega\).

Hence, under the physical requirement that an observer exchange be represented by a parity-preserving unitary on the Q6 Fock space, \(E_0\) is excluded and \(E\) is selected. This statement is conditional on total fermion parity being a superselection-preserved quantity in the model; it is not inferred merely from the classical Vesica.

For the Spin lift, the established central-extension relation remains
\[
\widetilde E^{\,2}=\pm\omega=\pm iP_f.
\]
The base eye exchange has order two, while its parity-even Spin lift has order four on the Majorana vector space. Its square is central on the Clifford algebra and is not the identity on the spinor module.

## 5. Why the sign is a discrete equivariant datum, not a connection holonomy

The compensation is
\[
E=E_0C,\qquad C=\operatorname{diag}(-I_3,I_3).
\]
Since \(C\) commutes with every block-diagonal \(\Omega\), it cannot be detected by the local connection's adjoint action. It also cannot be obtained as a parallel transport in \(SO(3)\times SO(3)\), because its left block has determinant -1.

The correct geometric structure is therefore:
1. a principal \(SO(3)\times SO(3)\) connection for the two local spatial frames;
2. a relative complex-structure section \(Q\in SO(3)\), transported by \(Q'=R_R Q R_L^{-1}\);
3. a discrete exchange equivariance \(\tau\) over the eye-swap involution;
4. a chosen lift of \(\tau\) to the Fock bundle.

Requiring the lift to preserve the \(SO(3)\)-valued complex-structure section and fermion parity forces the orientation-preserving representative. With the geometric frame map fixed to \(M\) on the first channel, the minimal compatible exchange is
\[
E=\begin{pmatrix}0&M\\-M&0\end{pmatrix},
\qquad E^2=-I_6.
\]
The remaining sign of the Spin double cover is the usual central \(\pm1\) ambiguity of the lift; it does not alter the induced Majorana transformation.

## 6. Exact algebraic audit

The companion audit uses rational arithmetic and checks:
1. \(M^T=M\), \(M^2=I\), \(\det M=1\);
2. \(E_0^2=I\), \(\det E_0=-1\), \(E^2=-I\), \(\det E=+1\);
3. \(E=E_0C\), \(\det C=-1\), and \(C\) commutes with all block-diagonal channel transports;
4. for all 24 signed-permutation rotations \(Q\in SO(3)\), the exact covariance and anti-covariance formulas for \(J_Q\);
5. for all 24×24 pairs \((R_L,R_R)\), exchange covariance of the independent-channel connection transports;
6. the same exchange covariance for the three basis generators of each local \(\mathfrak{so}(3)\) connection;
7. the determinant/volume-element sign controlling fermion parity.

The finite signed-permutation set is an exact regression family, not a substitute for the general proofs above, which follow by block multiplication and determinant identities.

## 7. Epistemic status

- **PROVED:** local Q6 spatial connection takes values in \(\mathfrak{so}(3)\oplus\mathfrak{so}(3)\); its transports preserve each channel orientation.
- **PROVED:** the connection cannot generate \(C\), and its conjugation law is identical for \(E_0\) and \(E\).
- **PROVED:** \(E\) preserves the \(SO(3)\)-valued family \(J_Q\); \(E_0\) sends it to the opposite determinant component.
- **PROVED:** the Pin lift of \(E_0\) reverses total fermion parity; the Spin lift of \(E\) preserves it.
- **EXACT_CERTIFICATE:** rational matrix and finite signed-permutation audits.
- **CONDITIONAL:** physical selection of \(E\), assuming the Q6 Fock polarization and total fermion parity are preserved by observer exchange.
- **OPEN:** deriving the exchange equivariance directly from a microscopic observer model; determining whether the relative complex structure is dynamical or fixed; coupling the discrete exchange lift to BBGN torsion; CSS zero-syndrome preservation; full Lorentz boosts and a continuum limit.

## 8. Relation to previous dossiers

GEOM-BB-27 established that the Vesica alone does not choose the channel-orientation compensation. GEOM-BB-28 refines that conclusion: the local connection still does not choose it, but the **fermionic bundle structure** supplies a testable selection principle. This does not retroactively make the sign a consequence of the Euclidean Vesica; it makes it a consequence of adding Fock parity and a chosen complex-structure component to the geometric data.

References for the Clifford/Pin/Spin conventions are those recorded in GEOM-BB-27 and in the Q6 Majorana local spin-transport note.
