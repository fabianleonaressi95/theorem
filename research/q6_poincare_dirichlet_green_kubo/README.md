# Poincaré–Dirichlet–Green–Kubo bridge on Q6

**Status:** RESEARCH NOTE / EXACT IDENTITIES WITH EXPLICIT HYPOTHESES. Documentation-only. No new Lean compilation, numerical run, or CI result is claimed.

## 1. Purpose

This note records a precise operator-level connection between:

1. the continuous Dirichlet energy used in potential theory and in Poincaré's treatment of the Dirichlet problem;
2. the existing Q6 cross Green–Kubo law and its causal-resolvent representation;
3. the finite Q6 graph Dirichlet form and its Walsh spectral decomposition;
4. the previously recorded Q6 commutator-energy identity.

The connection is not an identification of all these operators. It is a comparison of their energy and response forms, with a common inverse-operator structure only under additional hypotheses.

## 2. The existing cross Green–Kubo law

For two centered current observables, retain the established notation

\[
C_{QJ}(t;a)=
\left\langle \delta I_Q(t)\,\delta I_J(0)\right\rangle_a,
\qquad
L_{QJ}(a)=\frac{1}{Vk_BT}\int_0^\infty C_{QJ}(t;a)\,dt.
\]

For a stationary dynamics with generator \(\mathscr L_a\), assume

\[
C_{QJ}(t;a)=
\left\langle \delta I_Q,
e^{t\mathscr L_a}\delta I_J
\right\rangle_{\mathrm{eq},a}.
\]

For \(\Re s>0\), the causal Laplace transform is

\[
\widehat C_{QJ}(s;a)=
\left\langle \delta I_Q,
(s-\mathscr L_a)^{-1}\delta I_J
\right\rangle_{\mathrm{eq},a}.
\]

When the zero-frequency integral exists,

\[
\boxed{
L_{QJ}(a)=\frac{1}{Vk_BT}
\lim_{s\downarrow0}
\left\langle \delta I_Q,
(s-\mathscr L_a)^{-1}\delta I_J
\right\rangle_{\mathrm{eq},a}.
}
\]

This is the cross Green–Kubo law already recorded in the repository note
research/q6_green_kubo_triphase_h3/README.md (PR #1941), with its causal-resolvent interpretation. The Onsager–Casimir relation

\[
L_{QJ}(a)=-L_{JQ}(-a)
\]

is retained only when the time-reversal parities and the physical hypotheses for the chosen currents and field parameter are satisfied.

The resolvent is that of the **full dynamical generator**. It must not be silently replaced by the graph Laplacian of Q6.

## 3. Continuous Dirichlet energy

Let \(\Omega\) be a sufficiently regular domain and impose boundary conditions for which the positive Laplacian \(A=-\Delta\) is self-adjoint and nonnegative (for example, Dirichlet boundary conditions). Its quadratic form is

\[
\mathcal E_\Omega(u,v)
=\int_\Omega \nabla u\cdot\nabla v\,dx,
\qquad
\mathcal E_\Omega(u,u)=\int_\Omega|\nabla u|^2\,dx.
\]

For functions in the operator domain,

\[
\mathcal E_\Omega(u,v)=\langle u,Av\rangle_{L^2(\Omega)}.
\]

The weak Dirichlet problem is characterized by this form together with the prescribed trace on the boundary. Constants and nullspaces must be treated separately for Neumann or closed settings.

Poincaré's paper *La méthode de Neumann et le problème de Dirichlet*, Acta Mathematica 20 (1896), 59–142, develops the potential-theoretic problem through layer potentials, boundary relations, and energy integrals. The present comparison uses the Dirichlet form/operator framework; it does not attribute the later Q6 construction to Poincaré.

## 4. The finite Q6 Dirichlet form

On the six-dimensional hypercube graph, let

\[
L_{Q_6}=6I-A(Q_6)
\]

be the positive combinatorial graph Laplacian. For a real function \(f:V(Q_6)\to\mathbb R\),

\[
\langle f,L_{Q_6}f\rangle
=\sum_{\{x,y\}\in E(Q_6)}(f(x)-f(y))^2.
\]

Equivalently, using the six coordinate directions and counting each undirected edge once,

\[
\mathcal E_{Q_6}(f)
=\frac12\sum_{x\in\{0,1\}^6}\sum_{i=1}^6
(f(x\oplus e_i)-f(x))^2
=\langle f,L_{Q_6}f\rangle.
\]

The Walsh characters

\[
\chi_S(x)=(-1)^{\sum_{i\in S}x_i},
\qquad S\subseteq\{1,\ldots,6\},
\]

diagonalize \(L_{Q_6}\):

\[
L_{Q_6}\chi_S=2|S|\chi_S.
\]

Thus the eigenvalues \(2k\) have multiplicities \(\binom 6k\), for \(k=0,\ldots,6\). The constant mode \(k=0\) is the kernel. On the mean-zero subspace, the Moore–Penrose inverse is well-defined and has eigenvalues \(1/(2k)\).

For \(f=\sum_{S\ne\varnothing}\widehat f(S)\chi_S\), with an orthonormal Walsh convention,

\[
\mathcal E_{Q_6}(f)=
\sum_{S\ne\varnothing}2|S|\,|\widehat f(S)|^2,
\]

whereas the inverse-Laplacian quadratic form is

\[
\langle f,L_{Q_6}^{\dagger}f\rangle
=
\sum_{S\ne\varnothing}
\frac{|\widehat f(S)|^2}{2|S|}.
\]

These are complementary spectral weights of the same positive operator: the Dirichlet form weights high-frequency modes more strongly; its Green operator weights low-frequency modes more strongly.

## 5. When the Green–Kubo resolvent becomes an inverse Dirichlet operator

There is a rigorous special case in which the two constructions share exactly the same operator.

Assume that, on a centered Hilbert space, the dynamical generator is

\[
\mathscr L=-\gamma A,
\qquad \gamma>0,
\]

where \(A\) is a positive self-adjoint operator with a spectral gap on that space. Then

\[
(s-\mathscr L)^{-1}=(s+\gamma A)^{-1}
\]

and, in the strong/resolvent sense on the centered space,

\[
\lim_{s\downarrow0}(s+\gamma A)^{-1}
=\frac1\gamma A^{-1}.
\]

Consequently,

\[
\int_0^\infty
\langle J_Q,e^{-\gamma At}J_J\rangle\,dt
=
\frac1\gamma\langle J_Q,A^{-1}J_J\rangle,
\]

provided the observables belong to the relevant form/dual spaces so that the pairing is finite.

For the finite Q6 graph, taking \(A=L_{Q_6}\) on the mean-zero vertex space gives the exact specialization

\[
\int_0^\infty
\langle J_Q,e^{-\gamma L_{Q_6}t}J_J\rangle\,dt
=
\frac1\gamma
\langle J_Q,L_{Q_6}^{\dagger}J_J\rangle.
\]

This is a **conditional reversible-relaxation specialization**, not a replacement for the existing cross-current law. In the general Q6 Green–Kubo model the generator may be non-self-adjoint, may act on a different state space, and may include coupled sectors. Then the causal resolvent \((s-\mathscr L_a)^{-1}\) must be retained.

## 6. The commutator-energy result

The existing Q6 energy audit (T144 / PR #1498) records, for the positive scalar Q6 graph Laplacian and multiplication operator \(M_f\),

\[
\boxed{
\|[L_{Q_6},M_f]\|_F^2
=\mathcal E_{Q_6}(f)
=2\langle f,L_{Q_6}f\rangle
}
\]

with the factor convention used in that audit. This is a finite exact identity linking a commutator norm to the graph Dirichlet energy.

It supplies a second route to the same direct energy form, but it does not by itself identify the commutator with a microscopic stress observable or prove a Green–Kubo constitutive law.

## 7. The resulting operator diagram

The justified comparison is

\[
\begin{array}{ccc}
\text{continuous potential theory}
&\xrightarrow{\quad -\Delta\quad}&
\text{Dirichlet energy}\\[2mm]
&&\downarrow\ \text{Green operator / inverse}\\[2mm]
\text{stationary dynamics}
&\xrightarrow{\quad (s-\mathscr L)^{-1}\quad}&
\text{causal response}\\[2mm]
&&\downarrow\ s\downarrow0\\[2mm]
&&\text{Green--Kubo integral}.
\end{array}
\]

On Q6, the graph Laplacian gives an exact finite Dirichlet form and an exact finite Green operator. The Green–Kubo law uses that same inverse only if the generator is the corresponding reversible Laplacian relaxation (or if a separately proved intertwining/reduction identifies the relevant operators).

## 8. Relation to the Fano and triphase sectors

The existing Fano incidence and Q6 product decompositions can be used to block-decompose an operator only after invariance has been proved. In particular, the C3/triphase note #1941 establishes abstract idempotent and commutation facts, but explicitly leaves open commutation of the **complete coupled Q6 generator** with the C3 action.

Therefore no blockwise Green–Kubo formula is asserted here for the Fano or triphase sectors. A valid sector formula requires:
1. a specified current vector in each sector;
2. invariance of the full generator and equilibrium inner product;
3. control of zero modes and convergence of the time integral;
4. verification of the relevant time-reversal parities.

## 9. Epistemic ledger

- **PROVED / EXACT_FINITE_GRAPH:** Walsh diagonalization of \(L_{Q_6}\), eigenvalues \(2k\), multiplicities \(\binom 6k\), and the graph Dirichlet form.
- **EXACT_IDENTITY (existing result):** the T144 commutator-energy identity, with its stated normalization.
- **EXACT_WITH_HYPOTHESES:** the resolvent-to-inverse identity for \(\mathscr L=-\gamma A\) on a centered space with a spectral gap.
- **EXISTING_MODEL LAW:** the cross Green–Kubo formula and causal-resolvent representation recorded in PR #1941; physical validity remains subject to its equilibrium, current, and convergence assumptions.
- **CONDITIONAL:** identifying the full Q6 dynamical generator with a graph-Laplacian relaxation, or reducing it to one by an intertwiner.
- **OPEN:** a continuum limit connecting the Q6 graph Dirichlet forms to the sphere's Dirichlet form (including a precise interpolation, measure, boundary conditions, and Mosco liminf/recovery arguments).
- **OPEN:** physical identification/calibration of the currents, stress tensor, time scale, and viscosity.
- **OPEN:** Green–Kubo-to-Stokes equality and any unconditional continuum transport theorem.

## 10. References and repository cross-links

- H. Poincaré, “La méthode de Neumann et le problème de Dirichlet,” *Acta Mathematica* 20 (1896), 59–142.
- Repository note research/q6_green_kubo_triphase_h3/README.md (PR #1941): cross Green–Kubo law, causal resolvent, C3/triphase decomposition, and explicit open conditions.
- PR #647: exact two-factor product-Walsh Q6 Green–Kubo benchmark.
- PR #419: Q6 Dirichlet gradients, Green operators, and the distinction among graph Green, Neumann, and Stokes response operators.
- PR #629: Q6 Green–Kubo viscous protocol and physical data requirements.
- PR #1498 (T144): Q6 Dirichlet energy and Laplacian commutator identity.

This note is a structural bridge and a research specification. It does not claim that the continuous spherical Dirichlet problem, the finite graph Laplacian, and the physical Green–Kubo generator are already one and the same operator.
