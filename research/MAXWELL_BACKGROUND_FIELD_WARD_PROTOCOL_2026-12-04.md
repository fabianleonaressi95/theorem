# Finite background-field protocol for an induced Maxwell term

**Status:** exact general framework and acceptance criteria; no Q6-specific auxiliary operator is proposed or claimed here. The explicit \(K_{Q6}[A]\) construction and its first numerical test are assigned separately. This note specifies what that construction must satisfy before any induced electromagnetic coupling can be claimed.

## 1. Data and conventions

Let \(X=(V,E,F)\) be a finite oriented 2-complex with boundary maps
\[
B_1:C_1(X;\mathbb R)\to C_0(X;\mathbb R),\qquad
B_2:C_2(X;\mathbb R)\to C_1(X;\mathbb R),
\qquad B_1B_2=0.
\]
An edge cochain \(a\in C^1(X;\mathbb R)\) is a dimensionless U(1) link angle. Its linearized gauge transformation is
\[
a\longmapsto a+B_1^T\lambda,
\]
and its face curvature is \(f=B_2^Ta\). For a finite complex with nontrivial first cohomology,
\[
\ker B_2^T=\operatorname{im}B_1^T\oplus\mathcal H^1
\]
after choosing compatible inner products. Gauge directions and harmonic/holonomy directions are different: removing gauge modes does not remove physical flat holonomies.

For the 256-edge D4-orbit complex audited in the main bridge document, \(\dim\mathcal H^1=3\). This means a primed determinant or inverse must state separately how these three flat sectors are treated. It is not legitimate to silently include them in a gauge fixing.

## 2. Minimal gauge-covariance test for any proposed auxiliary operator

A concrete charged auxiliary field can be represented on vertices by \(\phi\in\mathbb C^{|V|}\), with vertex gauge transformation
\[
\phi\mapsto G\phi,\qquad G=\operatorname{diag}(e^{i\lambda_v}).
\]
For an oriented edge \(e:s(e)\to t(e)\), let \(U_e=e^{ia_e}\). The link transforms as
\[
U_e\mapsto U'_e=e^{i\lambda_{t(e)}}U_e e^{-i\lambda_{s(e)}}.
\]
A candidate covariant difference is
\[
(D_a\phi)_e=\phi_{t(e)}-U_e\phi_{s(e)}.
\]
It obeys \(D_{a'}G=\mathsf G_1D_a\), where \(\mathsf G_1\) multiplies each edge component by the phase at its target. With positive edge and vertex weight matrices \(W_1,W_0\), a standard positive scalar operator is
\[
K[a]=D_a^\dagger W_1D_a+m^2W_0.
\]
This is a **generic test template**, not the asserted Q6 operator. Any Q6-specific construction may differ, but it must provide its own exact transformation law and positivity/ellipticity domain.

For the displayed template,
\[
K[a']=G K[a]G^{-1}
\]
when the weights commute with the corresponding gauge action (as diagonal geometric weights do). Consequently its spectrum and determinant are gauge invariant. A proposed implementation should test this identity directly for random rational/special-angle link fields and gauge phases, not infer it from a continuum analogy.

## 3. Determinant and exact second variation

For a complex bosonic Gaussian field with action \(\phi^\dagger K[a]\phi\), integration gives
\[
\Gamma_{\rm bos}[a]=\operatorname{Tr}'\log K[a].
\]
For a real Gaussian field the coefficient is \(\tfrac12\operatorname{Tr}'\log K[a]\). A Grassmann determinant contributes \(-\operatorname{Tr}'\log K[a]\), subject to the actual fermionic operator and its phase. Ghosts and multiple species must be counted with their own statistics and multiplicities.

Writing \(K_0=K[0]\), \(K_{,e}=\partial K/\partial a_e|_0\), and \(K_{,ef}=\partial^2K/(\partial a_e\partial a_f)|_0\), the real-boson contribution is
\[
\Pi_{ef}:=\frac{\partial^2\Gamma_{\rm bos}}{\partial a_e\partial a_f}\bigg|_0
=\frac12\operatorname{Tr}'\!\left[
K_0^{-1}K_{,ef}
-K_0^{-1}K_{,e}K_0^{-1}K_{,f}
\right].
\]
For a complex boson remove the factor \(\tfrac12\); for a fermion reverse the determinant sign and use its actual operator. This expression is finite-dimensional once the zero-mode prescription and operator domain are specified. The two terms must be retained together: dropping the contact/diamagnetic term generally violates the Ward identity.

If \(K[a]\) is independent of \(a\), then \(K_{,e}=K_{,ef}=0\), so the determinant induces no gauge kinetic term. A field-independent inverse trace cannot substitute for this calculation.

## 4. Ward identity: mandatory finite test

Gauge invariance of \(\Gamma[a]\) implies, at a background where the first derivative vanishes, that the Hessian annihilates infinitesimal gauge directions:
\[
\boxed{\Pi B_1^T=0,\qquad B_1\Pi=0}
\]
for a symmetric Hessian. If the background has a nonzero current, the corresponding identity includes the usual derivative of the current; the zero-background formula above is the test for the symmetric vacuum used in a Maxwell expansion.

Required implementation checks:

1. Build \(K[a]\) and its derivatives using one fixed edge orientation convention.
2. Check gauge covariance \(K[a+B_1^T\lambda]\) against conjugation by \(G\).
3. Compute \(\Pi\) both from analytic derivatives and from an independent finite-difference/Hessian check.
4. Verify \(\|\Pi B_1^T\|\) against a declared numerical tolerance.
5. Check symmetry of \(\Pi\), Hermiticity/positivity of \(K_0\), and stability under the declared zero-mode projection.
6. Report separately the action of \(\Pi\) on \(\mathcal H^1\). Gauge invariance alone does **not** force \(\Pi\mathcal H^1=0\): a determinant may depend on noncontractible Wilson loops.

A local plaquette Maxwell term has the stronger factorization
\[
\Pi=B_2 C B_2^T
\]
for a symmetric positive semidefinite face kernel \(C\). This entails both \(\Pi B_1^T=0\) and \(\Pi\mathcal H^1=0\). If the Hessian has a nonzero harmonic block, report it as global holonomy dependence; do not relabel it as a local \(F^2\) term. On a complex with \(\beta_1>0\), the distinction is essential.

## 5. What would count as an induced Maxwell coefficient

The finite Hessian \(\Pi\) is not yet a number \(g_R^{-2}\). The conversion requires all of the following:

- a sequence of complexes/refinements or a justified cut-and-project map into a four-dimensional geometry;
- a physical metric, edge lengths, face areas, and weighted inner products (discrete Hodge stars);
- a declared normalization of the link variable as the line integral of a continuum connection;
- a proof or controlled convergence study showing that the transverse low-momentum kernel approaches the Maxwell tensor structure, rather than a general anisotropic or nonlocal quadratic form;
- a regulator and renormalization prescription at a stated scale \(\mu\);
- a field-content/statistics count and a consistent treatment of gauge, harmonic, and possible matter zero modes.

Only after matching the quadratic effective action to
\[
\Gamma[A]\supset\frac{1}{4g_R^2(\mu)}
\int d^4x\sqrt{|g|}\,
F_{\mu\nu}F^{\mu\nu}
\]
may one define \(\alpha(\mu)=g_R^2(\mu)/(4\pi)\). The coefficient must be extracted from the computed low-energy kernel; it must not be inserted as a target or inferred from a finite inverse trace.

## 6. Deliverable checklist for the Q6-specific construction

The separate Q6 operator implementation should publish:

- the exact definition of its degrees of freedom, orientation, weights, and boundary conditions;
- the explicit link/background dependence and gauge transformation law;
- the operator's Hermiticity and positivity domain;
- exact or independently checked first and second derivatives at zero background;
- determinant statistics and multiplicities;
- zero-mode and harmonic-sector prescription;
- the Ward residual \(\|\Pi B_1^T\|\), harmonic block, and face-factorization residual for \(\Pi-B_2CB_2^T\), if local plaquette dependence is claimed;
- a clear epistemic label: finite gauge-covariant operator, finite induced Hessian, continuum Maxwell limit, and renormalized coupling are four separate milestones.

**Current conclusion:** this protocol supplies falsifiable acceptance tests for a background-field calculation. It does not construct the Q6-specific \(K[a]\), does not establish a continuum limit, and does not derive a numerical electromagnetic coupling.
