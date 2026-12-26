# Bergman–Liouville–Sturm–Liouville Quantization on a Single Shell

**Status:** DERIVATION (regular Sturm–Liouville theorem); CONDITIONAL (geometric shell coefficients); OPEN (identification of a specific Q6 shell and its effective coefficients).

## Abstract

The relation
\[
k_{n,q}=\frac{q\pi}{d_n},\qquad q\in\mathbb N^+,
\]
is not an independent quantization postulate. It is the exact spectrum of the one-dimensional constant-coefficient Dirichlet problem on an interval of length \(d_n\). For a geometrically weighted shell, the correct starting point is a self-adjoint Sturm–Liouville problem whose weight and principal coefficient must be derived from the shell reduction. The Bergman–Liouville measure supplies the ambient geometric density, while the reduced Dirichlet form supplies the principal coefficient. These two roles must not be conflated.

This note states the exact theorem, the weighted generalization, and the precise missing step needed to identify the coefficients of a particular Q6 shell.

## 1. Ambient Bergman–Liouville data

Let \(T^*\mathbb R^5\) have canonical coordinates \((q,p)\), symplectic form
\[
\omega_L=\sum_{j=1}^5 dq_j\wedge dp_j,
\qquad
d\mu_L=\frac{\omega_L^5}{5!}
       =\prod_{j=1}^5dq_j\,dp_j.
\]

For the oscillator normalization used in the five-mode construction, put
\[
\Omega=\sqrt{\lambda_{\rm eff}}=\frac{\sqrt{12}}{a_s},\qquad
\kappa=\beta_{\rm eff}\Omega,\qquad
z=\Phi(q,p)=\frac{\sqrt{\kappa}\,q+i\,p/\sqrt{\kappa}}{\sqrt{20}},
\]
with the effective parameters understood in the corresponding five-mode reduction. On the Cartan-IV chart \(D_5\), define
\[
N(z)=1-2z^\dagger z+|z^Tz|^2.
\]
The linear oscillator chart has Jacobian \(d^{10}z=20^{-5}d\mu_L\), equivalently \(d\mu_L=20^5d^{10}z\). In the chosen Bergman normalization, write \(dV_{B,D_5}=C_{D_5}N(z)^{-5}d^{10}z\); hence
\[
\Phi^*dV_{B,D_5}=C_{D_5}20^{-5}N(\Phi(q,p))^{-5}\,d\mu_L.
\tag{1}
\]
The constant depends on the fixed metric/volume normalization and must not be silently dropped.
Equation (1) is a density identity in the stated chart. It does **not** assert that \(\Phi\) is a global symplectomorphism; the previously established symplectic identification is local at the origin.

## 2. A necessary reduction step: a shell is not a curve restriction of a volume form

A ten-dimensional volume form cannot be pulled back directly to a one-dimensional curve to produce a nonzero line density. Thus one must not write
\[
d\mu_n(s)=\left.\Phi^*dV_B\right|_{\text{curve}}
\]
as though this restriction were a one-dimensional measure.

Instead, specify a shell/tube parametrization with longitudinal coordinate \(s\in[0,d_n]\) and transverse variables \(\xi\in F_{n,s}\). The effective longitudinal density \(w_n(s)\) must be obtained by a legitimate reduction, for example a coarea formula or integration over the transverse fibre, including the parametrization Jacobian:
\[
w_n(s)\,ds
=
\left[
\int_{F_{n,s}}
N(\Phi(s,\xi))^{-5}\,J_n(s,\xi)\,
d\nu_{n,s}(\xi)
\right]ds.
\tag{2}
\]
Here \(J_n\) and \(d\nu_{n,s}\) depend on the chosen shell/tube geometry and reduction prescription. Formula (2) defines the required task; it does not assign an uncomputed value to \(w_n\).

Independently, the reduced quadratic energy determines a positive principal coefficient \(p_n(s)\), and any reduced zeroth-order contribution determines \(Q_n(s)\). These must be derived from the same reduction, not chosen to force the desired spectrum.

## 3. Weighted Sturm–Liouville problem

Assume, for a fixed shell, that
\[
p_n,w_n\in C^1([0,d_n]),\quad
p_n(s)>0,\quad w_n(s)>0,
\]
and \(Q_n\in C([0,d_n])\) is real. Define
\[
\mathcal H_n=L^2([0,d_n],w_n(s)\,ds)
\]
and the differential expression
\[
\mathcal L_nu
=
\frac1{w_n(s)}
\left[-\frac{d}{ds}\left(p_n(s)u'(s)\right)
      +Q_n(s)u(s)\right].
\tag{3}
\]
Use homogeneous Dirichlet conditions
\[
u(0)=u(d_n)=0.
\tag{4}
\]
For the regular problem, the operator domain can be stated as
\[
D(\mathcal L_n)=H^2(0,d_n)\cap H_0^1(0,d_n)
\]
when the coefficients have the additional regularity needed for this realization (for example \(p_n\in C^1\), \(p_n'\) sufficiently regular and bounded away from singular behaviour). More generally, use the standard maximal Sturm–Liouville domain: \(u\) and \(p_nu'\) absolutely continuous, \(\mathcal L_nu\in L^2(w_n ds)\), together with (4).

The eigenvalue problem is
\[
-(p_nu')'+Q_nu=\lambda_{n,q}w_nu,
\qquad u(0)=u(d_n)=0.
\tag{5}
\]
Its quadratic form is
\[
\mathfrak a_n[u]
=
\int_0^{d_n}\left(p_n|u'|^2+Q_n|u|^2\right)ds,
\quad
D(\mathfrak a_n)=H_0^1(0,d_n),
\tag{6}
\]
and its Hilbert norm is \(\|u\|^2_{\mathcal H_n}=\int w_n|u|^2ds\). Integration by parts gives (6) with no boundary term because of (4). The regular separated problem has a discrete real spectrum, with eigenvalues counted with multiplicity.

## 4. Liouville normal form and the optical length

Introduce the Liouville coordinate
\[
x(s)=\int_0^s\sqrt{\frac{w_n(t)}{p_n(t)}}\,dt,
\qquad
L_n^{\rm opt}=x(d_n)
=\int_0^{d_n}\sqrt{\frac{w_n(s)}{p_n(s)}}\,ds,
\tag{7}
\]
and set
\[
r_n(s)=(p_n(s)w_n(s))^{1/4},
\qquad y(x(s))=r_n(s)u(s).
\tag{8}
\]
With the usual differentiability assumptions that make the transformed potential well-defined, (5) becomes
\[
-\frac{d^2y}{dx^2}+V_{L,n}(x)y=\lambda_{n,q}y,
\tag{9}
\]
where
\[
V_{L,n}(x(s))
=
\frac{Q_n(s)}{w_n(s)}
+\frac{1}{r_n(s)}\frac{d^2r_n}{dx^2}(s).
\tag{10}
\]
The endpoint conditions remain \(y(0)=y(L_n^{\rm opt})=0\), since \(r_n>0\).

Consequently, the high-frequency eigenvalue asymptotics are
\[
\sqrt{\lambda_{n,q}}
=
\frac{q\pi}{L_n^{\rm opt}}+o(1)
\quad(q\to\infty),
\tag{11}
\]
under the standard regularity hypotheses. The potential in (10) affects the finite-frequency spectrum; (11) is an asymptotic statement, not an exact formula for a general weighted shell.

## 5. Exact constant-coefficient theorem

If
\[
p_n(s)=p_0>0,\quad w_n(s)=w_0>0,\quad Q_n(s)=0,
\]
then (5) reduces to
\[
-u''=k^2u,\qquad
u(0)=u(d_n)=0,
\]
where \(k^2=\lambda w_0/p_0\). Nonzero solutions are
\[
u_q(s)=A\sin\left(\frac{q\pi s}{d_n}\right),
\quad q=1,2,\ldots,
\]
and the physical longitudinal wavenumbers are exactly
\[
\boxed{k_{n,q}=\frac{q\pi}{d_n}}.
\tag{12}
\]
Equivalently, the eigenvalues of (3) are
\[
\lambda_{n,q}=\frac{p_0}{w_0}
\left(\frac{q\pi}{d_n}\right)^2.
\]
For \(p_0=w_0=1\), this is the familiar unit-coefficient Dirichlet Laplacian. Thus (12) follows from the operator, its domain and both endpoint conditions; it is not an independent quantization assumption.

## 6. Discrete Q6 counterpart

For a finite shell graph with interior vertices \(V_n^\circ\) and Dirichlet boundary vertices \(B_n\), set \(f|_{B_n}=0\). Let \(D_n\) be the incidence/gradient matrix on the retained edges, \(P_n\) the positive edge-conductance matrix, and \(M_n\) a positive vertex-mass matrix. The discrete energy and generalized eigenproblem are
\[
E_n(f)=\langle D_nf,P_nD_nf\rangle,
\qquad
D_n^TP_nD_nf=\lambda M_nf.
\tag{13}
\]
This is the finite-dimensional weighted analogue of (5). In a continuum-limit theorem, one must specify the graph-to-shell interpolation, scaling of \(P_n\) and \(M_n\), boundary identification, and convergence of the quadratic forms. The unweighted Q6 Kirchhoff identity alone does not establish a particular shell's continuum Sturm–Liouville coefficients.

## 7. What is proved, conditional, and still open

| Claim | Status |
|---|---|
| Ambient chart density (1), with the stated normalization | **EXACT_CERTIFICATE** (existing Bergman–Liouville result) |
| Dirichlet spectrum (12) for the constant-coefficient interval | **PROVED** (elementary Sturm–Liouville derivation) |
| Weighted normal form (7)–(10) | **PROVED** under stated regularity assumptions |
| High-frequency law (11) | **PROVED** under standard regular Sturm–Liouville hypotheses |
| Effective shell density \(w_n\) from the Bergman density | **OPEN** until a shell/tube map and transverse reduction are specified |
| Effective stiffness \(p_n\), potential \(Q_n\), and their relation to Q6 | **OPEN** until derived from the reduced energy |
| Exact \(q\pi/d_n\) law for a nonconstant Bergman-weighted shell | **NOT CLAIMED** |

## 8. Required data to close the geometric shell theorem

A complete application to a specific shell must provide:

1. The shell/tube embedding \((s,\xi)\mapsto(q,p)\) or \((s,\xi)\mapsto z\), with \(s\in[0,d_n]\).
2. The transverse measure and Jacobian defining (2).
3. The reduced quadratic energy defining \(p_n\) and \(Q_n\).
4. The boundary vertices/surfaces and the precise Dirichlet operator domain.
5. A proof that \(p_n,w_n\) are positive and satisfy the regularity assumptions.

Until these are supplied, the exact formula (12) is a theorem for the uniform reference shell, while the Bergman–Liouville-weighted shell spectrum is a well-posed programme rather than an already established Q6 result.

## References to existing project work

- \`src/rgs_q6_d5_liouville_measure.py\`
- \`tests/test_rgs_q6_d5_liouville_measure.py\`
- \`docs/Q6_D5_BERGMAN_LIOUVILLE_MEASURE_LAW.md\` (historical path recorded in project context; verify current tree location before linking)
