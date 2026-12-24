# PSU–Anti-Twin: corrected scalar–torsion minisuperspace reduction

Date: 2026-12-10

**Status:** \`EXACT_CERTIFICATE\` for the gauge-fixed one-dimensional Euler–Lagrange equations and throat constraints of the stated ansatz. The full component audit additionally supplies the radial Hamiltonian constraint; see the covariant field-equations document. The full covariant tetrad and spin-connection equations are documented separately in [PSU_COVARIANT_SCALAR_TORSION_FIELD_EQUATIONS.md](PSU_COVARIANT_SCALAR_TORSION_FIELD_EQUATIONS.md).

## 1. Convention and action

Use signature \((-+++)\), \(T^\rho{}_{\mu\nu}=\Gamma^\rho{}_{\nu\mu}-\Gamma^\rho{}_{\mu\nu}\), and
\[
\mathbb T=\frac12T^\rho{}_{\mu\nu}S_\rho{}^{\mu\nu}.
\]
For
\[
ds^2=-N(l)^2dt^2+dl^2+H_1(l)^2dx^2+H_2(l)^2dy^2,
\]
the covariant superpotential contraction gives
\[
\boxed{\mathbb T=-2[ab+A(a+b)]},
\quad A=N'/N,\quad a=H_1'/H_1,\quad b=H_2'/H_2.
\]
The action reduced on this ansatz is
\[
S_{\rm red}=\frac1{2\kappa_g}\int dl\,dt\,dx\,dy\,
NH_1H_2\left[
(M^2+2F(\phi))\mathbb T-(\phi')^2-2V(\phi)
\right].
\]
This is the covariant scalar–torsion convention; the earlier trial with \(+2[ab+A(a+b)]\) had the opposite sign and has been superseded.

## 2. Exact reduced Euler–Lagrange equations

Varying independently with respect to \(N,H_1,H_2,\phi\) gives
\[
\boxed{\begin{aligned}
0={}&(M^2+2F)(a'+a^2+b'+b^2+ab)
+2F_{,\phi}\phi'(a+b)-V-\tfrac12\phi'^2,\\
0={}&(M^2+2F)(A'+A^2+b'+b^2+Ab)
+2F_{,\phi}\phi'(A+b)-V-\tfrac12\phi'^2,\\
0={}&(M^2+2F)(A'+A^2+a'+a^2+Aa)
+2F_{,\phi}\phi'(A+a)-V-\tfrac12\phi'^2,\\
0={}&\phi''+(A+a+b)\phi'-V_{,\phi}
-2F_{,\phi}[ab+A(a+b)].
\end{aligned}}
\]
The last equation is \(\Box\phi-V_{,\phi}+F_{,\phi}\mathbb T=0\). The first three are the reduced lapse and two scale-factor equations. They reproduce (E^t{}_t=0), (E^x{}_x=0), and (E^y{}_y=0) in the full tetrad system. Because (g_{ll}=1) was fixed before variation, this reduced action omits the radial Hamiltonian constraint (E^l{}_l=C[A(a+b)+ab]-V+\tfrac12\phi'^2=0). The six off-diagonal symmetric equations vanish identically on this ansatz. The constraint is a first integral under the scalar equation and the other three metric equations, but its integration constant must still be fixed.

## 3. Throat constraints

For smooth even \(N,H_1,H_2,\phi\),
\[
A(0)=a(0)=b(0)=\phi'(0)=\mathbb T(0)=0.
\]
Writing \(F_0=F(\phi(0))\) and \(V_0=V(\phi(0))\), the first three
gauge-fixed equations become
\[
\begin{aligned}
(M^2+2F_0)(a'_0+b'_0)-V_0&=0,\\
(M^2+2F_0)(A'_0+b'_0)-V_0&=0,\\
(M^2+2F_0)(A'_0+a'_0)-V_0&=0.
\end{aligned}
\]
The scalar equation is
\[
\phi''_0-V_{,\phi}(\phi_0)=0.
\]

The full tetrad system also imposes the radial Hamiltonian constraint
\[
E^l{}_l(0)=-V_0=0.
\]
Thus \(V_0=0\). If \(M^2+2F_0\ne0\), the three remaining throat equations
then imply the stronger result
\[
\boxed{A'_0=a'_0=b'_0=0.}
\]
This supersedes the weaker equality \(a'_0=b'_0=A'_0\) obtained before
the radial constraint was restored.

For the fixed profile
\[
H_1=c_1\sqrt{r_0^2+l^2},\qquad
H_2=c_2(R+\sqrt{r_0^2+l^2}),
\]
one has
\[
a'_0=\frac1{r_0^2}>0,\qquad
b'_0=\frac1{r_0(R+r_0)}>0.
\]
Hence the source-free scalar–torsion model excludes a smooth-even throat
on this geometry whenever \(M^2+2F_0\ne0\). The remaining branch
\(M^2+2F_0=0\) is degenerate. The full component audit excludes its
subbranch with \(V_{,\phi}(\phi_0)\ne0\) on the fixed anisotropic T²
profile at order \(l^2\). The residual case
\(C_0=V_0=V_{,\phi0}=0\) remains OPEN and has a vanishing local
quadratic tensor kinetic coefficient at the throat.

## 4. Limits

- This is an exact variational reduction for the specified static diagonal ansatz.
- The independent flat-spin-connection variation gives the antisymmetric condition \(\partial_{[\rho}f_{\mathbb T}T^\rho{}_{\mu\nu]}=0\); it vanishes identically for the radial scalar and this diagonal coframe. The full derivation is in the covariant field-equations document.
- The full component reduction is now certified separately; the radial Hamiltonian constraint must be imposed in addition to the three gauge-fixed metric equations.
- PROVED under the stated smooth-even, source-free, nondegenerate assumptions: the fixed T² throat profile is excluded by the radial Hamiltonian constraint. The degenerate branch remains OPEN.
- No perturbation/kinetic-matrix analysis has been performed. The sign of \(M^2+2F\) alone is not a stability proof.
- No microscopic PSU–Anti-Twin interpretation or Q6 coupling is established.

## 5. Reproducibility

\`\`\`bash
python scripts/audit_psu_scalar_torsion_minisuperspace.py
python -m unittest tests.test_psu_scalar_torsion_minisuperspace
\`\`\`
