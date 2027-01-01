# GEOM-NARESSI-14 — Co-frame Cartan and the J-odd Green coupling

**Purpose.** Replace the ad hoc sign character in GEOM-NARESSI-13 by a scalar extracted from the already-defined position-dependent Q6 Cartan coframe T386.9. The result is an exact finite-graph construction. It derives the J-odd *character* from the coframe; the use of that scalar to modulate conductances in the other 3-block remains an explicit constitutive ansatz.

## 1. The coframe already contains the required character

Use the ordered split
\[
x=(x_0,x_1,x_2\mid x_3,x_4,x_5)\in\{0,1\}^6.
\]
The T386.9 affine-teleparallel coframe is
\[
b_{x,k}=e_k+\tau s_a x_{3a+(r-1\bmod 3)}e_{3a+(r+1\bmod 3)},
\quad a=\lfloor k/3\rfloor,\quad r=k\bmod3,
\]
with \(s_0=+1\), \(s_1=-1\).

For the first block and direction \(k=1\), we have \(a=0,r=1\), hence
\[
b_{x,1}=e_1+\tau x_0e_2,
\qquad
\|b_{x,1}\|^2=1+\tau^2x_0.
\]
For \(\tau\ne0\), the centered normalized coframe scalar is therefore
\[
\boxed{
\chi_0(x)=
\frac{2\|b_{x,1}\|^2-(2+\tau^2)}{\tau^2}
=2x_0-1.}
\]

The anti-twin involution of dossiers 10–13 is
\[
J(x_0,x_1,x_2\mid x_3,x_4,x_5)
=(1-x_0,1-x_1,1-x_2\mid x_3,x_4,x_5).
\]
It follows exactly that
\[
\boxed{\chi_0(Jx)=-\chi_0(x).}
\]
Thus the required J-odd sign is not inserted by hand: it is the centered squared norm of a specific coframe edge.

## 2. Product-coupled conductance operator

Retain the product Laplacian
\[
L=L_A\otimes I+I\otimes L_B.
\]
Use the coframe scalar from the A-block to modulate the B-block conductances:
\[
c_{(a,b)\leftrightarrow(a,b+e_j)}
=1+\varepsilon\chi_0(a),\quad j=0,1,2,
\]
and leave all A-block conductances equal to one. The associated quadratic form is
\[
\mathcal E_\varepsilon(f)=
\sum_{\text{A-edges}}(df)^2+
\sum_{\text{B-edges}}(1+\varepsilon\chi_0(a))(df)^2.
\]
Its Laplacian is
\[
\boxed{L_\varepsilon=L+\varepsilon V_\chi,}
\]
where, on the mean-zero subspace, \(V_\chi\) is the symmetric edge-energy operator with coefficient \(\chi_0(a)\) on B-edges.

Since \(\chi_0\in\{-1,+1\}\), all conductances are positive for
\[
|\varepsilon|<1.
\]
Constants remain the kernel, and the graph remains connected. Moreover,
\[
U_JV_\chi U_J=-V_\chi,
\qquad U_JL_\varepsilon U_J=L_{-\varepsilon}.
\]

The coframe therefore supplies the J-odd character and the product decomposition supplies a positive weighted-Laplacian realization.

## 3. Exact Green cross-response

Let \(G_\varepsilon=L_\varepsilon^\dagger\) on the mean-zero subspace. At zero deformation,
\[
\left.\frac{dG_\varepsilon}{d\varepsilon}\right|_0
=-GV_\chi G.
\]
For each of the 32 J-pairs, with lexicographic representative \(p\) satisfying \(p_0=0\), set
\[
\rho_- =\delta_p-\delta_{Jp},\qquad
\rho_+ =\delta_p+\delta_{Jp}-\frac1{32}\mathbf1.
\]
The exact rational audit gives
\[
\boxed{
\left.\frac{d}{d\varepsilon}
\langle\rho_+,G_\varepsilon\rho_-\rangle
\right|_{0}
=+\frac{57}{320}
}
\]
for every one of the 32 pairs.

This is the sign-reversed counterpart of dossier 13:
\[
\chi_0(x)=2x_0-1=-(-1)^{x_0},
\qquad V_\chi=-V_{13}.
\]
The magnitude \(57/320\) is unchanged. The symmetry relation under J makes the cross-response odd in \(\varepsilon\), so
\[
\langle\rho_+,G_\varepsilon\rho_-\rangle
=\frac{57}{320}\varepsilon+O(\varepsilon^3).
\]
In the same OU benchmark as dossier 13, the Green–Kubo cross coefficient has derivative
\[
+\frac{57\sigma^2}{320\gamma}.
\]
This last statement is conditional on that OU generator and covariance; it is not a universal physical law.

## 4. What is now derived, and what is not

- **EXACT_COFRAME_IDENTITY:** the T386.9 coframe norm yields \(\chi_0=2x_0-1\).
- **EXACT_EQUIVARIANCE:** \(\chi_0\) is J-odd; the induced weighted-Laplacian variation is J-odd.
- **EXACT_POSITIVITY:** conductances remain positive for \(|\varepsilon|<1\).
- **EXACT_RATIONAL_FIRST_VARIATION:** the Green cross-response is \(+57/320\) for all 32 J-pairs.
- **OPEN — constitutive selection:** T386.9 does not itself state that an A-block coframe norm must modulate B-block conductances. That cross-block coupling is the remaining modelling postulate.
- **OPEN — full canonicality:** direction \(k=1\) selects the coordinate \(x_0\). The ordered coframe provides a reproducible choice, but invariance under the full internal permutation group of the A-triple has not been established.
- **OPEN — physical dynamics:** no physical generator has yet been identified with \(L_\varepsilon\); the OU Green–Kubo formula remains a benchmark specialization.

## 5. Do not conflate the two exchanges

The block exchange \(S:(A,B)\mapsto(B,A)\) in T386.9 changes the sign of the torsion parameter and is a different operation from the vertex translation \(J:(a,b)\mapsto(a+(1,1,1),b)\). Likewise, the BBGN exterior torsion \(K_T\) is odd under block exchange, while the scalar \(\chi_0\) is odd under J. These are compatible parity facts, not an already-proved identification of the two operators.

The new result closes the specific gap in dossier 13 at the level of the *source character*. It does not yet identify the complete BBGN torsion operator with \(V_\chi\).

## 6. Reproduction

\x60\x60\x60bash
python scripts/audit_naressi_14_q6_coframe_green_coupling.py
\x60\x60\x60

The script uses rational arithmetic for the Green kernel and checks all 32 pairs.
