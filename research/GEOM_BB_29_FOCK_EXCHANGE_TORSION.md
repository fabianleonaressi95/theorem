# GEOM-BB-29 — Eye-exchange lift on the Q6 Fock bundle and the BBGN torsion obstruction

## 1. Scope and main result

GEOM-BB-28 selected the parity-even exchange representative conditionally: the chosen relative complex-structure component \(J_Q\), \(Q\in SO(3)\), and total fermion parity must be preserved. This dossier asks whether that exchange can be made into a genuine bundle lift and whether the existing BBGN torsion operator can be inserted into its connection.

The result has two parts.

1. **The exchange lift is algebraically consistent.** For a base involution \(\tau:X\to X\), the constant local-frame representative
   \[
   E=\begin{pmatrix}0&M\\-M&0\end{pmatrix},\qquad
   M=\frac19\begin{pmatrix}-1&-4&8\\-4&-7&-4\\8&-4&-1\end{pmatrix}
   \]
   satisfies \(E\in SO(6)\), \(E^2=-I_6\), and hence defines a lift with
   \(T_{\tau x}T_x=-I\). It exchanges the two rank-three channels and preserves the selected \(SO(3)\)-valued complex-structure family and total Majorana orientation. The central minus sign is not an error: the base has order two, while its fermionic lift has order four.

2. **The fixed BBGN torsion line is not equivariant under this Spin lift.** For
   \(H_-=e_{012}-e_{345}\), the exterior action induced by \(E\) gives
   \[
   \Lambda^3(E)H_- = -(e_{012}+e_{345})=-H_+,\qquad
   \Lambda^3(E)H_+=H_-.
   \]
   Thus the two-dimensional plane \(\operatorname{span}\{H_-,H_+\}\) is stable, but the one-dimensional line spanned by the fixed torsion form \(H_-\) is not. The self-adjoint operator
   \(K(H)=\varepsilon(H)+\varepsilon(H)^*\) is therefore transported to \(K(-H_+)\), not to \(K(H_-)\) or \(-K(H_-)\). This is an exact obstruction to treating the fixed \(H_-\) as an exchange-invariant torsion background.

Crucially, \(K(H)\) is a symmetric endomorphism of the 64-dimensional exterior fibre, not an \(\mathfrak{so}(6)\)-valued one-form. It cannot simply be added to the Q6 spatial connection. It may be studied as an endomorphism-valued potential, or after a separately justified construction as a one-form with anti-Hermitian coefficients; neither construction is assumed here.

## 2. The order-four lift over an order-two base involution

Let \(X\) carry an involution \(\tau\), and let \(V_L,V_R\to X\) be oriented Euclidean rank-three bundles. Put \(V=V_L\oplus V_R\). In local frames identify the eye-exchange frame map with \(M\) from GEOM-BB-25/26.

Define
\[
T_x=E:V_x\longrightarrow V_{\tau x},\qquad
E=\begin{pmatrix}0&M\\-M&0\end{pmatrix}.
\]
Since \(M^T=M\), \(M^2=I_3\), and \(\det M=1\),
\[
E^TE=I_6,\quad \det E=1,\quad E^2=-I_6.
\]
Taking the same frame convention at \(x\) and \(\tau x\),
\[
T_{\tau x}T_x=E^2=-I_6.
\]
This is a central \(\mathbb Z_4\)-type lift of the base \(\mathbb Z_2\) action. It is not an ordinary order-two linear action on \(V\). On the projectivized real channel directions the central \(-I_6\) is invisible; on Majorana vectors and the Fock module it must be retained.

The unsigned candidate
\[
E_0=\begin{pmatrix}0&M\\M&0\end{pmatrix}
\]
instead satisfies \(E_0^2=I_6\), \(\det E_0=-1\). It does not preserve the chosen \(SO(3)\)-component of \(J_Q\) and reverses the Clifford volume/parity character. Thus it is not the lift selected by the GEOM-BB-28 Fock-bundle requirements.

## 3. Relative complex structure and local connection

For \(Q\in SO(3)\), let
\[
J_Q=\begin{pmatrix}0&-Q^T\\Q&0\end{pmatrix}.
\]
Then
\[
EJ_QE^{-1}=J_{\Phi(Q)},\qquad
\Phi(Q)=MQ^TM^{-1}\in SO(3).
\]
Since \(M=M^T=M^{-1}\), \(\Phi^2(Q)=Q\). The selected complex-structure family is preserved.

For a two-channel spatial connection
\[
\Omega=\operatorname{diag}(\omega_L,\omega_R),\qquad
\omega_L,\omega_R\in\Omega^1(X,\mathfrak{so}(3)),
\]
the equivariance condition is
\[
\tau^*\Omega=E\Omega E^{-1}
=\operatorname{diag}(M\omega_RM^{-1},M\omega_LM^{-1}).
\]
This is a condition on the exchanged connection data, not a consequence of the matrix \(E\) alone. For arbitrary independent \(\omega_L,\omega_R\), it says that the left/right connection forms at \(\tau x\) must be the \(M\)-conjugates of the opposite-channel forms at \(x\).

The central square is compatible with connection transport: \(-I_6\) acts trivially by conjugation on \(\Omega\), while it remains nontrivial on the Majorana vector fibre.

## 4. Fock parity and the central lift ambiguity

Because \(\det E=+1\), \(E\) admits a Spin(6) lift. The two lifts differ by the central sign \(\pm1\), and induce the same action on the six Majorana generators. The square of a chosen lift is a lift of \(-I_6\), hence is the Clifford volume element up to convention:
\[
\widetilde E^{\,2}=\pm\omega,\qquad
\omega=\gamma_1\gamma_2\gamma_3\gamma_4\gamma_5\gamma_6,\quad
\omega^2=-1,\quad P_f=-i\omega.
\]
The sign is not fixed by the orthogonal matrix alone.

The Spin lift is even and preserves total fermion parity. This is the same conditional physical requirement used in GEOM-BB-28; the present dossier does not derive it from a microscopic model of the observer.

## 5. Exact action on the BBGN torsion 3-form

The BBGN local exterior-fibre model uses
\[
H_-=e_{012}-e_{345},\qquad
K(H)=\varepsilon(H)+\varepsilon(H)^*
\]
on \(\Lambda^*(\mathbb R^6)\), of dimension 64. Here \(\varepsilon(H)\) is left exterior multiplication by \(H\), and the adjoint is taken in the standard Euclidean exterior basis.

Write \(H_+=e_{012}+e_{345}\). The action of \(E\) on the oriented volume forms of the two rank-three blocks is determined by the determinants of its off-diagonal blocks:
- \(V_L\to V_R\) has block \(-M\), determinant \(-1\);
- \(V_R\to V_L\) has block \(M\), determinant \(+1\).

Consequently,
\[
\Lambda^3(E)e_{012}=-e_{345},\qquad
\Lambda^3(E)e_{345}=e_{012},
\]
and
\[
\boxed{\Lambda^3(E)H_-=-H_+,\qquad
\Lambda^3(E)H_+=H_-.}
\]
The plane \(\operatorname{span}\{H_-,H_+\}\) is invariant and the induced matrix on the ordered pair \((H_-,H_+)\) squares to \(-I_2\). But the line \(\mathbb RH_-\) is not invariant.

For comparison, the unsigned lift \(E_0\) has determinant \(+1\) on both block maps, so
\[
\Lambda^3(E_0)H_-=-H_-.
\]
This recovers the exchange-odd property recorded for the unsigned block swap in the BBGN torsion dossier. It does **not** transfer to the parity-even Spin lift.

Naturality of exterior multiplication gives
\[
\Lambda^*(E)\,K(H)\,\Lambda^*(E)^{-1}
=K(\Lambda^3(E)H).
\]
Therefore
\[
\boxed{\Lambda^*(E)K(H_-)\Lambda^*(E)^{-1}=K(-H_+),}
\]
not \(K(H_-)\) and not \(-K(H_-)\). The two-dimensional torsion-form plane is the minimal real representation space needed to close this exchange orbit.

A covariant torsion **section** is possible if its value is allowed to transform:
\[
H_{\tau x}=\Lambda^3(E)H_x.
\]
For a constant \(H_x=H_-\) on both exchanged points, this condition fails. A model with a two-component torsion field \((h_-,h_+)\) can satisfy the lift law, but its dynamics and physical meaning are additional data.

## 6. Why \(K_T\) is not a connection term

The existing \(K(H)\) is:
- a degree-zero endomorphism of the 64-dimensional local exterior fibre;
- real symmetric/self-adjoint;
- built from a 3-form by wedge plus its adjoint.

By contrast, the spatial Q6 connection on the Majorana vector bundle is a 1-form with coefficients in \(\mathfrak{so}(6)\) (or, in the two-channel reduction, \(\mathfrak{so}(3)\oplus\mathfrak{so}(3)\)). Thus \(K(H)\) has the wrong tensor degree, acts on a different associated fibre, and has the wrong real-adjoint symmetry to be inserted directly as a metric connection coefficient.

One could consider a separate Fock-space operator-valued potential \(\Phi(x)\), or a complex unitary connection term \(i\,a\,K(H)\) after specifying a real 1-form \(a\), a Hermitian Fock metric, and the required gauge transformation law. That is a different construction and is not certified here. In particular, this dossier does not claim that the BBGN torsion modifies the spin connection.

## 7. Exact audit and epistemic status

The companion audit uses exact rational matrices and exact exterior powers. It checks:
1. \(M^T=M\), \(M^2=I\), \(\det M=1\);
2. \(E\in SO(6)\), \(E^2=-I_6\), and \(E_0^2=I_6,\det E_0=-1\);
3. the \(J_Q\) covariance formula on an exact signed-permutation test family;
4. the two-channel connection exchange formula on all nine pairs of \(\mathfrak{so}(3)\) basis generators;
5. the exterior lift identity \((\Lambda^*E)^2|_{\Lambda^k}=(-1)^kI\);
6. \(\Lambda^3(E)H_-=-H_+\), \(\Lambda^3(E)H_+=H_-\), while \(\Lambda^3(E_0)H_-=-H_-\);
7. exact covariance of \(K(H)\) under the induced exterior action;
8. self-adjointness and nonzero symmetry type of \(K(H_-)\), showing it is not a real skew-adjoint connection coefficient.

**PROVED:** order-four lift identity; preservation of the \(SO(3)\) complex-structure family; exact torsion-form orbit under \(E\); non-invariance of the fixed torsion line; distinction between endomorphism potential and connection 1-form.

**EXACT_CERTIFICATE:** rational matrix/exterior-power audit and finite signed-permutation checks.

**CONDITIONAL:** interpreting \(E\) as the physical ocular exchange lift and requiring Fock parity/polarization preservation.

**OPEN:** deriving the lift from a microscopic observer model; constructing a two-component equivariant BBGN torsion field with dynamics; any coupling of \(K_T\) to a Q6 Dirac/Bochner operator; CSS zero-syndrome preservation; full Lorentz boosts and continuum limit.

## 8. Source relation

The torsion operator and its exchange-odd property under the unsigned exterior block swap are taken from the BBGN-Research dossiers D15/D16 and the script q6_torsion_exterior_operator.py. GEOM-BB-29 does not rewrite those results: it computes how the same 3-form transforms under the distinct parity-even Spin exchange selected in GEOM-BB-28.
