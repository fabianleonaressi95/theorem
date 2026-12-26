# Q6–D5 Radial Shell Reduction: Coarea Formula for the Sturm–Liouville Coefficients

**Status:** PROVED (coarea reduction identities under regularity assumptions); CONDITIONAL (application to a chosen radial shell); OPEN (explicit evaluation of the angular integrals and identification with a physical shell).

## 1. Five-mode phase space and Cartan-IV chart

Use the five-dimensional Hodge-\(12\) sector of the Q6 one-form complex:
\[
B^TB=I_5,\qquad D_0^TB=0,\qquad D_1^TD_1B=12B.
\]
The reduced canonical variables are \((q,p)\in T^*\mathbb R^5\), with
\[
\omega_L=\sum_{j=1}^5dq_j\wedge dp_j,\qquad
d\mu_L=\prod_{j=1}^5dq_j\,dp_j.
\]
With
\[
\beta_{\rm eff}=\frac{a_s^4}{g_7^2},\qquad
\lambda_{\rm eff}=\frac{12}{a_s^2},\qquad
\Omega=\sqrt{\lambda_{\rm eff}}=\frac{\sqrt{12}}{a_s},
\]
put \(\kappa=\beta_{\rm eff}\Omega\). The oscillator chart is
\[
z_j=\frac{\sqrt{\kappa}\,q_j+i\,p_j/\sqrt{\kappa}}{\sqrt{20}}.
\]
Its real Jacobian is \(d^{10}z=20^{-5}d\mu_L\), or \(d\mu_L=20^5d^{10}z\).
Write
\[
N(z)=1-2z^\dagger z+|z^Tz|^2.
\]
In the fixed Cartan-IV convention, the Bergman volume density has the form
\[
dV_B=C_{D_5}N(z)^{-5}\,d^{10}z,
\tag{1}
\]
where the constant \(C_{D_5}\) is fixed by the determinant/volume normalization used in the source construction. It cancels from the optical-length ratio below if the same convention is used in both coefficients.

## 2. A concrete radial shell family

Set
\[
r=|z|,\qquad z=r\omega,\qquad \omega\in S^9\subset\mathbb C^5.
\]
Then
\[
N(r\omega)=1-2r^2+r^4|\omega^T\omega|^2.
\tag{2}
\]
For any fixed
\[
0<r_-<r_+<2^{-1/2},
\tag{3}
\]
the closed annulus \(K=\{z:r_-\le |z|\le r_+\}\) lies strictly inside \(D_5\), since (2) gives \(N(r\omega)\ge 1-2r^2>0\). This is a legitimate compact radial shell with two boundary hypersurfaces. Put \(s=r-r_-\), so \(s\in[0,d]\), \(d=r_+-r_-\), and impose
\[
u(0)=u(d)=0.
\tag{4}
\]

This radial annulus is a mathematically explicit *reference shell in the five-mode Cartan-IV phase space*. Its identification with a particular physical/Q6 shell is a separate geometric claim and is not assumed here.

## 3. Coarea reduction of the Bergman measure

Let \(g_B\) be the Riemannian metric associated with the chosen Bergman metric convention, and let \(dA_{B,r}\) be the induced hypersurface measure on
\[
\Sigma_r=\{z\in D_5:|z|=r\}.
\]
Write
\[
a(z)=|\nabla_{g_B}r|_{g_B}.
\]
On the compact annulus (3), \(r\) is smooth and \(a>0\). The coarea formula gives, for any radial test function \(F(r)\),
\[
\int_K F(r)\,dV_B
=\int_{r_-}^{r_+}F(r)
\left[\int_{\Sigma_r}\frac{1}{a(z)}\,dA_{B,r}(z)\right]dr.
\]
Therefore the exact effective Sturm–Liouville weight is
\[
\boxed{w(r)=\int_{\Sigma_r}\frac{1}{|\nabla_{g_B}r|}\,dA_{B,r}.}
\tag{5}
\]
Equivalently, using (1), it can be expressed in angular coordinates as
\[
w(r)=C_{D_5}r^9
\int_{S^9}N(r\omega)^{-5}
\,J_{\rm polar}(r,\omega)\,d\Omega_9(\omega),
\tag{6}
\]
where \(J_{\rm polar}\) is the metric/coordinate Jacobian relative to the stated angular measure. It must be computed from \(g_B\); it is not silently set to one.

## 4. Reduction of the Dirichlet energy and the principal coefficient

Take the ambient scalar Dirichlet form
\[
\mathcal E[U]=\int_K|\nabla_{g_B}U|_{g_B}^2\,dV_B
\]
and restrict to radial fields \(U(z)=u(r)\). Since
\[
\nabla_{g_B}U=u'(r)\nabla_{g_B}r,
\]
we have
\[
\mathcal E[u]
=\int_{r_-}^{r_+}|u'(r)|^2
\left[\int_{\Sigma_r}|\nabla_{g_B}r|\,dA_{B,r}\right]dr.
\]
Thus the reduced principal coefficient is
\[
\boxed{p(r)=\int_{\Sigma_r}|\nabla_{g_B}r|\,dA_{B,r}.}
\tag{7}
\]
If an ambient real potential \(\mathcal V(z)\) is included, the radial restriction contributes
\[
\boxed{Q(r)=\int_{\Sigma_r}
\frac{\mathcal V(z)}{|\nabla_{g_B}r|}\,dA_{B,r}.}
\tag{8}
\]
For the free Dirichlet problem considered here, set \(\mathcal V=0\), hence \(Q=0\).

Equations (5), (7), and (8) are not guesses: they follow directly from coarea applied to the Bergman volume and its Dirichlet form. They define positive \(w,p\) on the compact regular annulus.

## 5. The resulting single-shell Sturm–Liouville operator

In the coordinate \(s=r-r_-\), abbreviate \(w_n(s)=w(r_-+s)\), \(p_n(s)=p(r_-+s)\). The reduced Hilbert space and operator are
\[
\mathcal H=L^2([0,d],w(s)\,ds),
\]
\[
\mathcal L u=-\frac1{w(s)}\frac{d}{ds}
\left(p(s)\frac{du}{ds}\right),
\quad
u(0)=u(d)=0.
\tag{9}
\]
The quadratic form is exactly
\[
\mathfrak a[u]=\int_0^d p(s)|u'(s)|^2\,ds,
\qquad D(\mathfrak a)=H_0^1(0,d).
\tag{10}
\]
The associated eigenproblem is
\[
-(pu')'=\lambda wu.
\tag{11}
\]
The effective optical length is therefore
\[
\boxed{
L_{\rm opt}
=\int_0^d\sqrt{\frac{w(s)}{p(s)}}\,ds
=\int_{r_-}^{r_+}
\sqrt{
\frac{\int_{\Sigma_r}a^{-1}\,dA_{B,r}}
     {\int_{\Sigma_r}a\,dA_{B,r}}
}\,dr.}
\tag{12}
\]
For regular coefficients, Liouville transformation gives the standard Schrödinger form on \([0,L_{\rm opt}]\). Its high-frequency wavenumbers satisfy
\[
\sqrt{\lambda_q}=\frac{q\pi}{L_{\rm opt}}+o(1).
\tag{13}
\]
Equation (13) is asymptotic. It is not an exact finite-\(q\) formula unless the transformed Liouville potential vanishes (or a separate exact solvability argument applies).

## 6. What this does and does not establish

**Established by this reduction**
- A concrete radial reference shell exists inside \(D_5\), for every pair (3).
- The Bergman measure induces the exact weight (5).
- The ambient Bergman Dirichlet energy induces the exact stiffness (7).
- The reduced operator, Hilbert space, quadratic form, and Dirichlet endpoints are explicitly specified.
- The optical length is the geometric quantity (12), not automatically the coordinate width \(d\).

**Still to compute or prove**
- Evaluate the angular integrals in (5) and (7), analytically or with certified numerical bounds.
- Fix and document the precise Bergman metric normalization and compute \(a(z)=|\nabla_{g_B}r|\).
- Compare this radial reference shell with the intended physical Q6 shell/PSU shell. The radial annulus is not asserted to be that shell without an explicit identification map.
- Determine whether the Liouville potential vanishes. Without that result, do not replace (13) by an exact \(q\pi/d\) law.

## 7. Relation to the discrete Q6 Dirichlet operator

For a finite Q6 shell graph, the corresponding generalized eigenproblem is
\[
D_n^TP_nD_nf=\lambda M_nf,\qquad f|_{B_n}=0.
\]
A continuum convergence theorem must identify the graph conductances \(P_n\) with the discretization of the radial energy coefficient \(p\), and the vertex mass matrix \(M_n\) with the discretization of \(w\,ds\). This document supplies the continuum target coefficients; it does not claim that graph-to-continuum convergence has already been proved.

## Epistemic labels

- **PROVED:** coarea formulas (5), (7), (8) and the reduced form (9)–(11), conditional only on the stated smooth Bergman metric and regular compact annulus.
- **CONDITIONAL:** high-frequency asymptotics (13), under regular Sturm–Liouville hypotheses.
- **NUMERIC:** none reported in this document.
- **OPEN:** explicit angular evaluation, physical-shell identification, and Q6 graph-to-continuum convergence.
