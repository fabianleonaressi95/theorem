# Euler Gamma, Beta, zeta and special functions — consolidated research map

**Date:** 2026-12-07  
**Repository:** fabianleonaressi95/theorem  
**Status:** index and synthesis of existing theorem records, exact identities, analytic continuations, numerical audits and open bridges. This document does not replace the source records and does not promote an open cross-domain interpretation to a theorem.

> **Notation warning.** Euler's Gamma function \(\Gamma_E(z)\) is not the Dirac matrices \(\gamma^\mu\), the chirality matrix \(\gamma^5\), nor the Q6 grading operator \(\Gamma_{Q6}\). These are different objects. The Q6–Hodge–chirality note concerns the latter operators; this file records the separate, substantial special-functions programme.

## 1. The central analytic network

The basic Euler functions are linked by exact identities:
\[
\Gamma_E(z+1)=z\Gamma_E(z),\qquad
\psi(z)=\frac{\Gamma_E'(z)}{\Gamma_E(z)},
\]
\[
B(x,y)=\int_0^1t^{x-1}(1-t)^{y-1}\,dt
=\frac{\Gamma_E(x)\Gamma_E(y)}{\Gamma_E(x+y)}
\quad(\Re x,\Re y>0),
\]
\[
\Gamma_E(s)\zeta(s)
=\int_0^\infty\frac{x^{s-1}}{e^x-1}\,dx
\quad(\Re s>1),
\]
\[
\psi^{(m)}(z)=(-1)^{m+1}m!\,\zeta(m+1,z),
\]
where \(\zeta(s,z)\) is the Hurwitz zeta function. In particular,
\[
\psi(z+1)=\psi(z)+z^{-1},\qquad
\psi(1-z)-\psi(z)=\pi\cot(\pi z).
\]

The Dirichlet eta function is
\[
\eta_D(s)=(1-2^{1-s})\zeta(s),
\]
and must be kept distinct from Dedekind's modular eta function \(\eta_{\rm Ded}(\tau)\), the Dedekind zeta \(\zeta_K(s)\), and the Dirichlet beta function \(\beta_D(s)\).

For the Riemann xi function:
\[
\xi_R(s)=\frac12s(s-1)\pi^{-s/2}
\Gamma_E(s/2)\zeta(s),\qquad \xi_R(s)=\xi_R(1-s).
\]
This is the completed Riemann zeta symmetry, not a result about finite Q6 spectral zeta unless an explicit spectral identification is separately proved.

## 2. Local Gamma–Beta–zeta expansions

Euler's convergent expansion for \(|z|<1\) is
\[
\log\Gamma_E(1+z)
=-\gamma z+\sum_{k=2}^\infty
\frac{(-1)^k\zeta(k)}{k}z^k.
\]
Combining it with the Beta/Gamma quotient gives, for
\(|x|,|y|,|x+y|<1\),
\[
\boxed{
\log\left[\frac{xy}{x+y}B(x,y)\right]
=\sum_{k=2}^\infty\frac{(-1)^k\zeta(k)}{k}
\left[x^k+y^k-(x+y)^k\right].
}
\]
The right side is a convergent local expansion, not a global identity outside the stated domain.

A symmetric specialization is
\[
B(1+x,1-x)=\frac{\pi x}{\sin(\pi x)}
\]
and hence
\[
\log B(1+x,1-x)
=\sum_{n=1}^\infty\frac{\zeta(2n)}n x^{2n},
\qquad |x|<1.
\]
Differentiating the cotangent product gives
\[
\pi\cot(\pi x)=\frac1x-
2\sum_{n=1}^\infty\zeta(2n)x^{2n-1}.
\]
Even zeta values are exactly expressible through Bernoulli numbers:
\[
\zeta(2n)=(-1)^{n+1}
\frac{B_{2n}(2\pi)^{2n}}{2(2n)!}.
\]
The digamma asymptotic expansion is
\[
\psi(z)\sim\log z-\frac1{2z}
-\sum_{k=1}^\infty\frac{B_{2k}}{2kz^{2k}}.
\]
These are standard special-function identities/asymptotics; they do not automatically give an Euler–Maclaurin theorem on an arbitrary irregular mesh.

## 3. Dirichlet barycentres, moments and cumulants

For a triangle \(F\) of area \(A_F\), barycentric coordinates
\(\lambda_0,\lambda_1,\lambda_2\), positive parameters \(a_i\), and
\(S=a_0+a_1+a_2\), the Dirichlet integral is
\[
Z_F(a)=\int_F\prod_{i=0}^2\lambda_i^{a_i-1}\,dA
=2A_F\frac{\prod_i\Gamma_E(a_i)}{\Gamma_E(S)}.
\]
The normalized barycentric law has
\[
\mathbb E[\lambda_i]=\frac{a_i}{S},\qquad
\operatorname{Cov}(\lambda_i,\lambda_j)
=\frac{a_i(S\delta_{ij}-a_j)}{S^2(S+1)}.
\]
For \(V\) the matrix of triangle vertices,
\[
c_{F,a}=V^T\frac aS,\qquad
\Sigma_{F,a}=V^T\operatorname{Cov}(\lambda)V.
\]
Log-partition derivatives yield
\[
\partial_{a_i}\log Z_F=\psi(a_i)-\psi(S)
=\mathbb E[\log\lambda_i],
\]
\[
\partial_{a_i}\partial_{a_j}\log Z_F
=\delta_{ij}\psi_1(a_i)-\psi_1(S)
=\operatorname{Cov}(\log\lambda_i,\log\lambda_j).
\]
Parameter derivatives \(\partial_{a_i}\) are not spatial gradients \(\nabla_S\). Uniform parameters \(a_i=1\) recover the ordinary triangle centroid and covariance. The corrected Duffy–Gauss–Jacobi implementation and its A1–A3 regression specifications are documented in the existing synthesis; this note does not claim fresh test execution.

## 4. Supergolden constant, digamma, zeta and modular eta

Let \(s>0\) be the positive root
\[
s^3-s^2-1=0,\qquad s=1.465571231876768\ldots.
\]
Then \(r=s-1=s^{-2}\), \(0<r<1\). Use \(\Gamma_E\) for Euler Gamma and \(\psi=\Gamma_E'/\Gamma_E\) for digamma; do not use the same symbol for the algebraic constant and the function.

### 4.1 Exact zeta expansion (T083)

Euler's Taylor expansion gives
\[
\psi(1+z)=-\gamma+
\sum_{n=1}^\infty(-1)^{n+1}\zeta(n+1)z^n,
\qquad |z|<1.
\]
At \(z=r=s^{-2}\):
\[
\boxed{
\psi(s)=-\gamma+
\sum_{n=1}^\infty(-1)^{n+1}
\frac{\zeta(n+1)}{s^{2n}}.
}
\]
Integrating the same expansion:
\[
\log\Gamma_E(s)
=-\gamma r+\sum_{n=2}^\infty
\frac{(-1)^n\zeta(n)}{n\,s^{2n}}.
\]
The Dirichlet eta form follows by replacing
\(\zeta(n+1)=\eta_D(n+1)/(1-2^{-n})\).

### 4.2 Faster odd-zeta representation (T084)

The DLMF digamma expansion, evaluated at \(r=s^{-2}\), gives
\[
\begin{aligned}
\psi(s)={}&\frac{s^2}{2}
-\frac{\pi}{2}\cot\left(\frac{\pi}{s^2}\right)
+\frac{1}{s^{-4}-1}+1-\gamma\\
&-\sum_{k=1}^\infty
(\zeta(2k+1)-1)s^{-4k}.
\end{aligned}
\]
Since \(s^{-4}=0.216756\ldots\), this representation converges faster than the direct series in powers of \(s^{-2}\). The proof is substitution in the stated DLMF identity plus justified series rearrangement; numerical agreement is a check, not the proof.

### 4.3 Shift, multiplication and asymptotic scale

The Gamma recurrence and \(s^3=s^2+1\) imply
\[
\psi(s^3)-\psi(s^2)=s^{-2}.
\]
For integer \(m\), Gauss multiplication says
\[
\sum_{k=0}^{m-1}\psi\left(x+\frac{k}{m}\right)
=m\psi(mx)-m\log m.
\]
For \(m=3\), \(x=s^3/3\):
\[
\sum_{k=0}^2\psi\left(\frac{s^3+k}{3}\right)
=3\psi(s^2)+3s^{-2}-3\log3.
\]
It is invalid to substitute the noninteger \(m=s\) into Gauss multiplication. Also
\(s^{n+3}=s^{n+2}+s^n\) does not imply
\(\psi(s^{n+3})=\psi(s^{n+2})+\psi(s^n)\): digamma is not additive.
For \(d_n=\psi(s^n)\), the asymptotic expansion proves
\[
d_{n+1}-d_n\longrightarrow\log s.
\]
This is an exact analytic limit, not a derivation of a universal physical constant.

### 4.4 Weber–Dedekind eta / discriminant -31 (S009)

The project records the Weber class invariant at discriminant \(-31\):
\[
\rho^3+\rho-1=0,\qquad \rho=s^{-1},
\]
and the corresponding Weber/Dedekind eta quotient
\[
f(i\sqrt{31})=\sqrt2\,s.
\]
The quadratic field \(K=\mathbb Q(\sqrt{-31})\) has
\[
\zeta_K(s)=\zeta(s)L(s,\chi_{-31}),
\qquad
L(1,\chi_{-31})=\frac{3\pi}{\sqrt{31}}.
\]
The Dirichlet eta, Dedekind eta and Dedekind zeta meet through documented identities, but are not the same function. The modular representation of the algebraic argument does not give an elementary closed form for \(\psi(s)\).

## 5. Riemann, Dirichlet, Hurwitz and Barnes zeta; Mellin transforms

The programme contains several distinct zeta objects: Riemann zeta \(\zeta(s)\); Hurwitz zeta \(\zeta(s,a)\), which enters polygamma and arithmetic progressions; Barnes double zeta \(\zeta_2(s,a\mid\omega_1,\omega_2)\), which enters two-index boundary spectra; Dirichlet \(L(s,\chi)\), Dirichlet eta \(\eta_D(s)\), Dedekind zeta \(\zeta_K(s)\); and spectral zeta functions of a specified operator. They are not interchangeable.

The Mellin kernel identity
\[
\Gamma_E(s)\zeta(s)=\int_0^\infty
x^{s-1}(e^x-1)^{-1}\,dx
\]
is the basic thermal/Bose kernel. A heat trace \(K(t)=\operatorname{Tr}(e^{-tL})\) similarly defines, in its convergence strip,
\[
\zeta_L(s)=\frac1{\Gamma_E(s)}
\int_0^\infty t^{s-1}K(t)\,dt.
\]
For finite Q6 matrices the spectral zeta is a finite sum; a continuum determinant requires a specified operator, domain, zero-mode convention and analytic continuation. Do not identify a finite graph zeta with \(\zeta(s)\) merely because both use a Mellin transform.

### 5.1 Barnes boundary zeta (T040)

For the exceptional Rumin boundary family, the exact multiplicity generating function is
\[
M_{\mathbf1}(t)=\frac{1+t^{30}}{(1-t^{12})(1-t^{20})},
\]
and the boundary eigenvalue is \(\lambda_n=(n+1)^2/4\). The one-orientation spectral zeta is exactly
\[
Z_\partial(s)=4^s[
\zeta_2(2s,2\mid12,20)+
\zeta_2(2s,32\mid12,20)].
\]
The two boundary orientations remain distinct; the full Rumin torsion needs the complete graded spectrum and sign/zero-mode conventions.

### 5.2 Rumin/Hurwitz/Gamma chain (T021–T045)

The existing Rumin sequence proceeds from representation-theoretic multiplicities and Molien series to Hurwitz-zeta derivatives, then Gamma products, then exact cyclotomic simplification:

- T021/T022: spectral input and period-60/Molien tail data.
- T023: Euler reflection, Gamma recurrence and rational-angle sine products for all nine \(2I\) irreducible sectors; exact symbolic audit reported passing in CI run 43909122496, conditional on the cited spectral input.
- T040: exceptional boundary Barnes double-zeta representation.
- T042/T043: trivial and twisted-sector Hurwitz/Gamma reductions.
- T044: exact algebraic values of the eight nontrivial twisted torsions:
  \[
  \begin{array}{c|c}
  \rho&T_\rho\\\hline
  2&(3-\sqrt5)/4\\
  2'&(3+\sqrt5)/4\\
  3&1-\sqrt5/5\\
  3'&1+\sqrt5/5\\
  4&5/3\\
  4'&1\\
  5&3/2\\
  6&2
  \end{array}
  \]
  with trivial sector \(T_1=2\pi^2/15\). These are exact cyclotomic identities, not decimal recognition.
- T045 and its correction: analytic continuation of the separate degree zeta functions. The corrected audit moves the candidate pole to \(k=1\) and uses the exact identity \(\sum_r\alpha_r=\sum_r\beta_r=\dim(\rho)/2\) to show the candidate residue is zero in all nine sectors. Individual determinant derivatives remain uncomputed/open.

The T044 alternating torsion does not by itself determine the separate degree-zero and degree-one determinants. Keep the analytic continuation and grading conventions explicit.

## 6. Other exact function families in the repository

The function programme is broader than Euler Gamma:

- T023/T044: Gamma reflection and recurrence; exact rational-angle sine products.
- T040/T045: Barnes and Hurwitz zeta, meromorphic continuation and residue cancellation.
- T070: Dirichlet weighted barycentres and phase moments (the display ID is reused elsewhere; use the full filename).
- T078: Phase–Theta–Zeta–Barycentric Spectral Bridge; exact Dirichlet-to-Gamma/Beta moment identities and phase/gauge statements, with theta from a standard lattice; determinant eta on the ball and PRISM coupling remain open.
- T081: Morandotti Gamma–Euler barycentric energy.
- T083–T085: supergolden digamma/zeta/Gamma, odd-zeta acceleration, Weber/Hurwitz bridge.
- S009/S010: Weber–Dedekind eta, Dirichlet eta/Lambert series and quadratic zeta relations.
- T068/T070/S.3: Gamma/Dirichlet normalizers, barycentric moments and log-cumulants.
- Golden-zeta programme: regular-polygon cotangent identities, even zeta values and a Fibonacci transfer model. Only the polygon/cotangent/zeta stage is an exact analytic identity; the Maxwell/fullerenes interpretation requires independent operators and convergence.
- Möbius/dilation/Mellin Q6 work: finite graph heat/zeta objects and their relation to refinement; distinguish them from Riemann zeta.

Pellis-specific work is indexed separately in docs/PELLIS_CONSTANT_AUDITS.md, docs/PELLIS_GSR_REGISTER_AUDIT_2026-11-27.md, research/PELLIS_UNIFIED_BIBLIOGRAPHY_AUDIT.md, and open-problems/PELLIS_GSR_OPEN_PROBLEMS.md. The audits preserve the distinction between exact algebraic substitutions, numerical checks, inverse-design choices and unproved physical claims. Do not promote a Pellis constant or GSR physical interpretation on the strength of a Gamma/zeta identity alone.

## 7. Distinguish the three meanings of beta and the multiple etas

Use explicit names in all future documents:

| Name | Symbol | Meaning |
|---|---|---|
| Euler Beta | \(B(x,y)\) | Integral of \(t^{x-1}(1-t)^{y-1}\); Gamma quotient |
| Dirichlet beta | \(\beta_D(s)=L(s,\chi_{-4})\) | Dirichlet L-function |
| project parameter beta | \(\beta_{\rm model}\) | Model-specific parameter; never silently identify with either function |
| Dirichlet eta | \(\eta_D(s)\) | \((1-2^{1-s})\zeta(s)\) |
| Dedekind eta | \(\eta_{\rm Ded}(\tau)\) | Modular form |
| Dedekind zeta | \(\zeta_K(s)\) | Zeta of a number field |
| Hurwitz zeta | \(\zeta(s,a)\) | Shifted sum |
| Barnes zeta | \(\zeta_2(s,a\mid\omega_1,\omega_2)\) | Multiple zeta |

The project has explicitly rejected an unformulated Beta–prime relation. No such relation is asserted here.

## 8. Connection to Q6, chirality and the current research note

The Q6–Hodge–chirality PR concerns
\[
\Gamma_{Q6}=\sigma_z^{\otimes6},\qquad
\Theta_6=(i\sigma_2K)^{\otimes6},\qquad
\mathscr C_{RL}=\gamma^5\otimes\tau_3.
\]
These are not Euler's Gamma function. The special-function programme may contribute analytic tools (Gamma normalizations, Mellin transforms, zeta determinants, heat-kernel coefficients), but no identity currently identifies \(\Gamma_E\) with the Q6 grading or the Lorentz chirality matrix.

A future spectral-action/induced-gravity bridge would require an explicitly defined Q6 operator family \(L(e,\omega)\), a heat trace, its Mellin continuation, and a controlled refinement limit. A finite list of Gamma/zeta values is not yet a Sakharov induced action. Similarly, Bekenstein/Shannon entropy is a separate information-theoretic layer, not a consequence of Euler's Gamma identities.

## 9. Canonical source index and epistemic ledger

| Source record | Main content | Status to preserve |
|---|---|---|
| theorems/T023-gamma-reflection-rumin-2I.md | Gamma reflection/recurrence and exact sine products | Exact within T022 spectral input; CI audit reported |
| theorems/T040-boundary-barnes-zeta.md | Barnes double zeta for boundary spectrum | Exact series rearrangement and standard continuation |
| theorems/T044-exact-twisted-gamma-reduction.md | Eight twisted Rumin torsions | Exact cyclotomic/algebraic identities |
| theorems/T045-individual-rumin-zeta-poles.md | Separate degree-zeta residues | Corrected exact residue cancellation; individual derivatives open |
| theorems/T070-dirichlet-barycentric-phase-moments.md | Dirichlet barycentres/moments | Proved local identities |
| theorems/T078-phase-theta-zeta-barycentric-spectral-bridge.md | Phase/theta/zeta/barycentric bridge | Mixed exact and open claims; read its ledger |
| theorems/T081-morandotti-gamma-euler-barycentric-energy.md | Gamma–Euler barycentric energy | Preserve its stated hypotheses |
| theorems/T083-supergolden-digamma-zeta-gamma-identity.md | Digamma and zeta expansion at s | Exact convergent identity |
| theorems/T084-supergolden-digamma-odd-zeta-accelerated-formula.md | Faster odd-zeta digamma formula | Exact DLMF consequence |
| theorems/T085-supergolden-weber-hurwitz-digamma-bridge.md | Weber/Hurwitz/digamma bridge | Use source status ledger |
| docs/DIGAMMA_SUPERGOLDEN_Q6_PROGRAM_2026-11-10.md | Shift, Gauss multiplication, asymptotic sampling | Exact identities; Q6 derivation open |
| docs/SYNTHESIS_MOMENTS_BARYCENTRES_GAMMA_BETA_ZETA_MORANDOTTI_2026-11-10.md | Integrated moment and special-function synthesis | Index/synthesis, not every bridge proved |
| docs/UNITARY_DEDEKIND_DIRICHLET_ETA_BARYCENTRIC_RGS_MORANDOTTI_2026-11-10.md | Modular eta, Dirichlet eta/L, Gamma/Beta/zeta | Mixed exact identities and open bridges |
| docs/GOLDEN_ZETA_MAXWELL_FULLERENE_PROGRAM.md | Cotangent/zeta and golden/Fibonacci programme | Exact analytic front end; physical links open |
| docs/PELLIS_CONSTANT_AUDITS.md | Pellis GSR and Unity arithmetic audits | Conditional numerical/algebraic audit |
| docs/PELLIS_GSR_REGISTER_AUDIT_2026-11-27.md | PEL-01–PEL-11 source audit | No Pellis item promoted to solved |

### Reproducibility entry points already present

- bibliography/spin-geometry-quaternionic/RUMIN_2I_T023_GAMMA_SINE_IDENTITIES.py
- src/t040_boundary_barnes_zeta.py, tests/test_t040_boundary_barnes_zeta.py, data/t040_boundary_barnes_zeta.json
- src/t044_exact_twisted_gamma_reduction.py, tests/test_t044_exact_twisted_gamma_reduction.py, data/t044_exact_twisted_gamma_reduction.json
- src/t045_individual_rumin_zeta_poles.py, tests/test_t045_individual_rumin_zeta_poles.py
- audits/pellis_constant_audits.py, tests/test_pellis_constant_audits.py
- audits/pellis_gsr_exact_audit.py, tests/test_pellis_gsr_exact_audit.py

This index does not claim that these tests were run in this PR. Use the repository's CI and source-record ledgers for their actual execution state.

## 10. Explicit open problems

1. Compute the individual Rumin degree determinants/derivatives, not only the alternating torsion combination.
2. Finish the analytic and operator-level convention comparison between the modified Rumin Laplacians and the Rumin–Seshadri contact complex.
3. Evaluate the T078 eta determinant on the ball and close the PRISM coupling only with an explicit operator and boundary conditions.
4. Prove any proposed map from finite Q6 heat/zeta data to a continuum spectral zeta by a controlled refinement/strong-resolvent or heat-kernel argument.
5. Derive, rather than fit, any Q6/PSU operator whose characteristic polynomial or transfer law is the supergolden cubic.
6. Keep Pellis/GSR inverse-design and physical-selection problems open until the state, operator, domain, variational principle and independent predictions are fixed.
7. Do not identify the Riemann zeta, Hurwitz zeta, Barnes zeta, spectral zeta, Dirichlet eta, Dedekind eta or Dedekind zeta without an explicit theorem.

**Conclusion.** The repository already contains a substantial, multi-branch study of Euler Gamma, Beta, digamma/polygamma, Riemann/Hurwitz/Barnes zeta, Dirichlet eta/L-functions, Dedekind eta, Bernoulli expansions, Mellin transforms and Rumin spectral torsion. This document makes that work visible beside the Q6–Hodge–chirality synthesis, while preserving the exact theorem records as the authoritative sources and keeping the cross-domain physical bridges explicitly open.
