# T113-J — Icosahedral phonon–phason symbol and anisotropic Green operator

**Classification:** explicit linear-elastic operator construction from the published icosahedral invariant tensors. The Fourier symbol, Schur reduction, and divergence-response operator are derived here. The nonlinear source tensor and the gravitational packet mass remain open; this is not yet a quasicrystal mass theorem.

**Parent chain:** T113 → T113-A (metric-coupled action and spectral sensitivity) → T113-B/T113-I (EKN controls) → T113-J (icosahedral elastic operator).

## J.1 Constitutive input and symmetry

For a three-dimensional icosahedral quasicrystal, use physical phonon displacement \(u_i\) and perpendicular-space phason displacement \(w_A\), with \(i,A=1,2,3\):
\[
\varepsilon_{ij}=\tfrac12(\partial_i u_j+\partial_j u_i),
\qquad
\chi_{iA}=\partial_i w_A.
\]
The phason strain is not symmetrized. The quadratic elastic density is
\[
W=\tfrac12
\begin{pmatrix}\varepsilon\\ \chi\end{pmatrix}^{T}
\begin{pmatrix}C&R\\R^T&K\end{pmatrix}
\begin{pmatrix}\varepsilon\\ \chi\end{pmatrix}.
\]
The blocks are invariant under the icosahedral point-group action. In the International Tables convention, the invariant phonon, phason, and mixed blocks have respectively two, two, and one independent constants: write them as \(x,y,z,u,v\). The source gives the explicit matrices \(c^{ee}(x,y)\), \(c^{ff}(z,u)\), and \(c^{ef}(v)\), including the golden-ratio factors and the strain-component ordering. This five-constant statement is specific to the stated icosahedral symmetry and convention; it is not a license to replace a different point group or a lower-symmetry specimen by the same tensors.

**Primary tensor source:** T. Janssen, “Elasticity tensor for an icosahedral quasicrystal,” *International Tables for Crystallography*, Vol. D (2006), §1.10.4.6.5, pp. 255. [IUCr online section](https://onlinelibrary.wiley.com/iucr/itc/Da/ch1o10v0001/sec1o10o4o6o5/). The published strain bases are \((11,12,13,22,23,33)\) for phonons and \((14,15,16,24,25,26,34,35,36)\) for phasons. Implementations must preserve the source's shear-component convention; engineering-shear rescalings change the displayed matrix entries.

## J.2 Fourier strain maps

For a plane wave with convention \(q(x,t)=q_0 e^{i(k\cdot x-\omega t)}\), define the \(6\times3\) phonon strain map \(E(k)\) and \(9\times3\) phason strain map \(F(k)\) by
\[
E(k)u=
\begin{pmatrix}
k_1u_1\\
(k_1u_2+k_2u_1)/2\\
(k_1u_3+k_3u_1)/2\\
k_2u_2\\
(k_2u_3+k_3u_2)/2\\
k_3u_3
\end{pmatrix},
\qquad
F(k)w=
\begin{pmatrix}
k_1w_1\\k_1w_2\\k_1w_3\\
k_2w_1\\k_2w_2\\k_2w_3\\
k_3w_1\\k_3w_2\\k_3w_3
\end{pmatrix}.
\]
The common factor \(i\) from the Fourier derivative cancels in the quadratic energy. Let \(C_6\), \(K_9\), and \(R_{6\times9}\) denote the published invariant matrices in those bases. The \(6\times6\) Fourier stiffness is
\[
\boxed{
\mathcal K(k)=
\begin{pmatrix}
E(k)^T C_6 E(k)&E(k)^T R_{6\times9}F(k)\\
F(k)^T R_{6\times9}^{T}E(k)&F(k)^T K_9F(k)
\end{pmatrix}.}
\]
It is Hermitian for real \(k\) and reciprocal constitutive blocks. It is homogeneous of degree two in \(k\). This is the anisotropic analogue of the isotropic longitudinal/transverse elastic symbol; in general it has no direction-independent pair of sound speeds and no canonical scalar longitudinal denominator.

For a conservative model with positive kinetic matrix \(\mathcal M\), the normal modes solve
\[
\mathcal K(k)q_\alpha=\omega_\alpha^2(k)\mathcal M q_\alpha,
\qquad q_\alpha=(u_\alpha,w_\alpha).
\]
A minimal diagonal inertia \(\mathcal M=\mathrm{diag}(\rho I_3,\mu_{\rm ph}I_3)\) is an optional constitutive specialization, not fixed by icosahedral spatial symmetry. If phasons are relaxational, replace this conservative eigenproblem by the specified frequency-dependent/dissipative operator; do not assign a real normal-mode energy to a diffusive pole.

## J.3 Phason elimination and effective phonon symbol

Write the blocks of \(\mathcal K\) as \(\mathcal K_{uu},\mathcal K_{uw},\mathcal K_{wu},\mathcal K_{ww}\). Whenever \(\mathcal K_{ww}(k)\) is invertible for \(k\ne0\), eliminating the phason amplitude in the static linear problem gives
\[
w=-\mathcal K_{ww}^{-1}\mathcal K_{wu}u,
\qquad
\boxed{\mathcal K_{\rm eff}(k)=
\mathcal K_{uu}-\mathcal K_{uw}\mathcal K_{ww}^{-1}\mathcal K_{wu}.}
\]
This is a Schur complement, not a new constitutive ansatz. It shows explicitly how the mixed block \(R\) changes the phonon operator even when the phason field is not externally forced. If \(\mathcal K_{ww}\) has a null direction, the elimination is invalid and the constrained/null sector must be treated directly.

For the dynamic problem, the corresponding reduction must be made on
\(\mathcal D(\omega,k)=\mathcal K(k)-\omega^2\mathcal M\), not on the static stiffness alone. In particular, static elimination and dynamic mode elimination need not agree.

## J.4 The divergence-response Green operator

The EKN mass calculation is controlled by the nonlinear correction to the displacement, not just by the linear mode energy. For a coupled quasicrystal, denote the as-yet-to-be-derived quadratic phonon and phason stresses by \(A_{ij}\) and \(B_{jA}\). The second-order static response has the schematic Fourier form
\[
\mathcal K(k)
\begin{pmatrix}u^{(2)}\\w^{(2)}\end{pmatrix}
=
i\begin{pmatrix}k_j A_{ij}\\ k_j B_{jA}\end{pmatrix}.
\]
The phonon divergence is therefore
\[
\boxed{
\widehat{\Psi}(k)=ik_i u_i^{(2)}(k)
=-k_i\,[I_3\;0]_{iI}
[\mathcal K(k)^{-1}]_{IJ}
\begin{pmatrix}k_j A_{\,\cdot j}\\k_j B_{j\,\cdot}\end{pmatrix}_{J}.}
\]
Equivalently, the row selector is \(d(k)=(ik_1,ik_2,ik_3,0,0,0)\), and
\(\widehat\Psi=d(k)\mathcal K(k)^{-1}\widehat S^{(2)}(k)\).
The displayed sign follows the stated Fourier convention and source definition; changing the sign used to define \(A,B\) changes the source sign accordingly.

Since \(\mathcal K(k)\) is degree two, \(\mathcal K(k)^{-1}\) is degree minus two away from singular directions. The two external wavevectors in the divergence/source contraction make the angular kernel degree zero. Its inverse Fourier transform can contain a contact term and an anisotropic \(r^{-3}\) principal-value tail; the corresponding displacement response can have an \(r^{-2}\) tail. This scaling statement assumes a strongly elliptic symbol with a bounded inverse on the unit sphere. It does **not** determine the angular coefficient, its spherical average, or the integrated mass. Those depend on the actual five elastic constants, the nonlinear source \(A,B\), and the boundary prescription.

In the isotropic EKN control, the divergence equation reduces to a scalar longitudinal Green operator and yields the common \(c_L^2\) denominator for both isolated L and T packets. In the icosahedral case, the object replacing that scalar denominator is the full directional matrix contraction
\[
\mathscr G_{iI j}(\hat k)=
\hat k_i\,[\mathcal K(\hat k)^{-1}]_{u_i,I}\,\hat k_j,
\qquad I=1,\ldots,6
\]
where \(I\) labels the six-component generalized displacement source (three phonon and three phason components). There is no justified replacement by \(c_\alpha(\hat k)^2\) until this contraction and the nonlinear source have been evaluated.

## J.5 Falsifiable calculation sequence

1. Transcribe Janssen's \(C_6,K_9,R_{6\times9}\) matrices exactly, including the basis and shear convention; test their invariance under the published icosahedral generators.
2. Check strong ellipticity/positive energy on the unit sphere for a declared admissible region of \((x,y,z,u,v)\). Do not choose numerical constants merely to obtain a desired spectrum.
3. Build \(\mathcal K(\hat k)\) and compute its six acoustic eigenbranches over symmetry-inequivalent directions. Verify the \(R=0\) decoupling and the \(R\ne0\) hybridization.
4. Specify the kinetic/inertial or relaxational phason law and identify which poles are propagating.
5. Derive \(A_{ij}\) and \(B_{jA}\) from a nonlinear constitutive action, rather than importing the isotropic EKN source.
6. Evaluate the full anisotropic divergence Green contraction, including its contact term, angular principal value, and surface flux.
7. Only then perform the weak-field metric variation of the complete medium-plus-packet action and compare the resulting packet mass with the T113-A spectral-sensitivity candidate.
8. Recover the EKN fluid and isotropic-solid controls before interpreting any icosahedral result.

## J.6 Status and non-claims

- **Derived in this note:** the \(6\times6\) Fourier stiffness assembled from the invariant phonon/phason strain maps; the Schur-complement phonon operator; the exact formal divergence-response Green contraction; its homogeneity and conditional far-field scaling.
- **Grounded in the published symmetry table:** the five independent icosahedral elastic constants and the \(6/9\)-component strain bases.
- **Not computed:** a numerical spectrum, a stable parameter region, the nonlinear tensors \(A,B\), the angular Green coefficient, or a packet mass.
- **Open:** the full nonlinear icosahedral phonon–phason action, the metric-derived mass, the role of phason dissipation, and any universal sign.
- **Not claimed:** that the scalar EKN denominator survives unchanged; that a branch-speed derivative alone is gravitational mass; or that any golden-ratio dependence of a gravitational mass has been established.

## References

1. T. Janssen, “Elasticity tensor for an icosahedral quasicrystal,” *International Tables for Crystallography*, Vol. D (2006), §1.10.4.6.5, pp. 255. [IUCr section](https://onlinelibrary.wiley.com/iucr/itc/Da/ch1o10v0001/sec1o10o4o6o5/).
2. S. B. Rochal and V. L. Lorman, “Anisotropy of acoustic-phonon properties of an icosahedral quasicrystal at high temperature due to phonon-phason coupling,” *Phys. Rev. B* 62, 874 (2000), DOI: [10.1103/PhysRevB.62.874](https://doi.org/10.1103/PhysRevB.62.874).
3. S. B. Rochal and V. L. Lorman, “Minimal model of the phonon-phason dynamics in icosahedral quasicrystals,” *Phys. Rev. B* 66, 144204 (2002), DOI: [10.1103/PhysRevB.66.144204](https://doi.org/10.1103/PhysRevB.66.144204).
4. A. Esposito, R. Krichevsky and A. Nicolis, “Gravitational Mass Carried by Sound Waves,” *Phys. Rev. Lett.* 122, 084501 (2019), DOI: [10.1103/PhysRevLett.122.084501](https://doi.org/10.1103/PhysRevLett.122.084501); see T113-I for the isotropic-solid Green-function control.
