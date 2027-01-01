# Q6 Majorana local spin-connection transport

## Scope and relation to Dossier 23

This note closes one geometric gap left open by the observer-\(SO(3)\) construction: how the already-defined diagonal spatial rotation acts when the observer's orthonormal spatial triad varies over spacetime.

It is stacked on the observer-\(SO(3)\) work (PR #2017), which itself builds on the vierbein/spinor bridge (PR #2015). It does not duplicate the tetrad formalism, and it does not identify the finite Fano group with a spacetime gauge group.

The six Hermitian Majorana generators are arranged as two spatial triplets
\[
\Gamma=(\gamma_1,\gamma_2,\gamma_3;\gamma_4,\gamma_5,\gamma_6),
\qquad \{\gamma_A,\gamma_B\}=2\delta_{AB}I.
\]
The observer generators are
\[
L_x=-\tfrac12(\gamma_2\gamma_3+\gamma_5\gamma_6),\quad
L_y=-\tfrac12(\gamma_3\gamma_1+\gamma_6\gamma_4),\quad
L_z=-\tfrac12(\gamma_1\gamma_2+\gamma_4\gamma_5),
\]
with \([L_i,L_j]=\epsilon_{ij}{}^kL_k\) in the convention of PR #2017.

## 1. The diagonal spatial representation

For each \(i=x,y,z\), define the real \(3\times3\) infinitesimal rotation matrix \(A_i\) by
\[
[L_i,\gamma_j]=\sum_{k=1}^3(A_i)_{kj}\gamma_k,\qquad
[L_i,\gamma_{j+3}]=\sum_{k=1}^3(A_i)_{kj}\gamma_{k+3}.
\]
The matrices are
\[
A_x=\begin{pmatrix}0&0&0\\0&0&-1\\0&1&0\end{pmatrix},\quad
A_y=\begin{pmatrix}0&0&1\\0&0&0\\-1&0&0\end{pmatrix},\quad
A_z=\begin{pmatrix}0&-1&0\\1&0&0\\0&0&0\end{pmatrix}.
\]
Thus the six-dimensional real representation is
\[
\rho_6(R)=R\oplus R,\qquad R\in SO(3).
\]
This is not an arbitrary pair of triplets: it is exactly the adjoint action of the three bivector generators already fixed in PR #2017.

## 2. Why the global spin lift descends to SO(3)

The Lie-algebra representation integrates uniquely to a representation of the simply connected group \(SU(2)\) on the Q6 Fock space. We must check whether its central element \(-1\in SU(2)\) acts trivially.

For a rotation by angle \(\theta\) about the \(z\)-axis, the spin lift is
\[
U_z(\theta)=
\exp\!\left[-\frac{\theta}{2}\gamma_1\gamma_2\right]
\exp\!\left[-\frac{\theta}{2}\gamma_4\gamma_5\right].
\]
The two bivectors commute and square to \(-I\). Consequently each factor at \(\theta=2\pi\) is \(-I\), while their product is \(+I\):
\[
U_z(2\pi)=(-I)(-I)=I.
\]
The same argument applies to any axis after conjugation. Hence the \(SU(2)\) representation has trivial action of its central element and factors through \(SO(3)=SU(2)/\{\pm1\}\).

**Conclusion:** the diagonal two-triplet action has a global \(SO(3)\) lift to the Q6 spinor/Fock space. This is not in conflict with the separate \(GL(3,2)\to SO(6)\) non-lift result: these are different groups and different representations. The cancellation here depends on the two identical vector triplets.

## 3. Vierbein and induced spatial connection

Let \(e^a{}_\mu\) be a Lorentzian vierbein, with internal metric
\(\eta_{ab}=\mathrm{diag}(-1,1,1,1)\). A chosen unit timelike observer field \(u^a\) selects its orthogonal spatial three-plane. After fixing the observer/time gauge, the residual frame gauge group is \(SO(3)\).

Write the induced spatial connection as \(\omega_\mu{}^{ij}=-\omega_\mu{}^{ji}\), \(i,j=1,2,3\), and define
\[
\varpi_\mu^k=-\tfrac12\epsilon^k{}_{ij}\omega_\mu{}^{ij}.
\]
The Q6 connection in the representation already established is
\[
\boxed{\ \Omega_\mu^{Q6}=\varpi_\mu^xL_x+
\varpi_\mu^yL_y+\varpi_\mu^zL_z\ }.
\]
For a Fock-space section \(\Psi\), set
\[
\mathcal D_\mu\Psi=(\partial_\mu+\Omega_\mu^{Q6})\Psi.
\]
For the Majorana operator-valued frame, the induced derivative is
\[
\mathcal D_\mu\gamma_A
=\partial_\mu\gamma_A+[\Omega_\mu^{Q6},\gamma_A].
\]
Because the commutator action is \(A_i\oplus A_i\), this is exactly the same spatial covariant derivative on each of the two triplets. The minus sign in the dualization is chosen so that the standard vector derivative \(D_\mu v^i=\partial_\mu v^i+\omega_\mu{}^i{}_jv^j\) agrees with the commutator convention \([L_i,\gamma_j]=(A_i)^k{}_j\gamma_k\) used above. If the opposite convention for the spin connection is adopted, both signs must be reversed together.

The formula is **observer/spatial \(SO(3)\) covariant**. It is not, by itself, a representation of the full Lorentz algebra.

## 4. Curvature and holonomy

The induced curvature is
\[
\mathcal R_{\mu\nu}^{Q6}
=\partial_\mu\Omega_\nu^{Q6}-\partial_\nu\Omega_\mu^{Q6}
+[\Omega_\mu^{Q6},\Omega_\nu^{Q6}]
=\mathcal R_{\mu\nu}^iL_i.
\]
It is the image of the spatial \(SO(3)\) curvature under the same Lie-algebra representation. Parallel transport along a path \(c\) is
\[
U_c=\mathcal P\exp\!\left(-\int_c\Omega_\mu^{Q6}\,dx^\mu\right).
\]
For a closed loop, the holonomy is an \(SO(3)\)-represented Q6 spin transport. It is generally nontrivial when the spatial connection has curvature; no flatness claim is made.

## 5. What this does not establish

1. **No full Lorentz lift is claimed.** The six Euclidean Majoranas carry the compact diagonal spatial \(SO(3)\) representation. The boost components \(\omega_\mu{}^{0i}\) are not represented by the \(L_i\). A full \(Spin^+(1,3)\) action requires additional generators and a compatible real/complex structure; it cannot be inferred from the three \(L_i\).
2. **Observer choice matters.** A spatial \(SO(3)\) connection requires a chosen timelike observer field (or time gauge). Changing observer by a boost changes the splitting into time plus space and introduces Wigner/Thomas rotation in the spatial comparison.
3. **No CSS protection follows.** PR #2017 already establishes that the infinitesimal action mixes the selected syndrome sectors and leaks from the zero-syndrome \([[192,1,6]]\) code space. Covariantizing the same generators does not remove that leakage.
4. **No continuum-to-Q6 discretization is proved.** A discrete connection on the Q6 complex, its edge parallel transports, and a comparison of discrete holonomy with continuum holonomy remain open.
5. **No Fano/Singer compatibility is inferred.** The finite \(GL(3,2)\) action and the local continuous observer \(SO(3)\) action remain distinct until an explicit common bundle/commuting-action construction is supplied.

## 6. Epistemic status

- **PROVED (representation theory):** the six Majoranas transform as \(R\oplus R\), with the same \(R\in SO(3)\) on both triplets.
- **PROVED (global lift):** the corresponding \(SU(2)\) spinor action has trivial central element and descends to \(SO(3)\).
- **EXACT_TRANSPORT (conditional geometric input):** given a chosen observer field and its induced spatial \(SO(3)\) connection, \(\Omega_\mu^{Q6}=\varpi_\mu^iL_i\) defines the associated covariant derivative and curvature.
- **OPEN:** deriving the observer field and spatial connection from a specific physical spacetime/coframe model; boost-sector extension; discrete Q6 connection/holonomy; CSS code-space-preserving redesign; compatibility with Fano/Singer and full BBGN torsion data.

## References

- S. M. Carroll, *Lecture Notes on General Relativity*, tetrads, spin connection and tetrad postulate, [online notes](https://ned.ipac.caltech.edu/level5/March01/Carroll3/Carroll3.html).
- M. Fecko, *Differential Geometry and Lie Groups for Physicists*, Chapter 15, connection forms and Cartan structure equations, [Chapter 15 PDF](https://davinci.fmph.uniba.sk/~fecko1/book/chapter15.pdf).
- *Covariant Derivative of Fermions and All That*, Universe 8 (2022), 586, [DOI 10.3390/universe8110586](https://doi.org/10.3390/universe8110586).
- PR #2015, [Dossier 23: vierbein, spinors and Q6 bridge](https://github.com/fabianleonaressi95/theorem/pull/2015).
- PR #2017, [observer SO(3) action on the six Q6 Majoranas](https://github.com/fabianleonaressi95/theorem/pull/2017).
