# PEL-04 — Golden Resonance Operator: well-posed realizations and missing physical data

**Date:** 30 November 2026  
**Classification:** standard operator-theoretic constructions established conditionally; identification of a unique physical Golden Resonance Operator **OPEN**.  
**Parent register:** [PELLIS_GSR_OPEN_PROBLEMS.md](PELLIS_GSR_OPEN_PROBLEMS.md)  
**Related work:** [PEL-05 — Independent spectral-state selection](PEL05_INDEPENDENT_SPECTRAL_STATE_SELECTION.md); [T151 — Spectral expectation weights and state selection](../theorems/T151-spectral-expectation-weights-state-selection.md); [Fibonacci–Fricke/Q6 two-sheet bridge](../docs/PELLIS_FIBONACCI_Q6_TWO_SHEET_BRIDGE.md).

## 1. Result of the audit

The Golden Resonance Operator cannot yet be uniquely reconstructed from the currently documented Pellis model. The required data are not jointly fixed: the physical Hilbert space and measure, the differential or integral expression, the operator domain, boundary/matching conditions, and the rule selecting the operator rather than another operator with the same symmetries.

This is not a technicality. A formal list of modes or a resonance-weight formula does not determine a self-adjoint operator. Nor does specifying the quotient geometry (S^3/2I) uniquely select a resonance operator: it supplies a canonical Laplace–Beltrami operator once the metric is fixed, but many other self-adjoint operators can be built from the same geometry.

**Therefore PEL-04 remains OPEN.** This note gives (i) the exact abstract realization theorem, (ii) a canonical geometric baseline that can be audited, (iii) the additional data needed for a genuine nested-shell operator, and (iv) the non-uniqueness obstruction. It does not label the baseline Laplacian as Pellis's physical operator.

## 2. Abstract spectral realization: what a mode list does and does not provide

Let (I) be a finite or countable index set and let ((e_i)_{i\in I}) be an orthonormal basis of a Hilbert space (mathcal H=\ell^2(I)). Suppose real numbers (lambda_i\in\mathbb R) are specified. Define
\[
\mathcal D(R)=\left\{c=(c_i)\in\ell^2(I):
\sum_{i\in I}|\lambda_i|^2|c_i|^2<\infty\right\},
\qquad
(Rc)_i=\lambda_i c_i.
\]
Then (R) is self-adjoint. Its spectral projections are
\[
E_R(B)c=\big(\mathbf 1_{\{i:\lambda_i\in B\}}c_i\big)_{i\in I},
\]
and its spectrum is the closure of the set of diagonal values, with the usual distinction between eigenvalues and limit points. The multiplicity of an eigenvalue (lambda) is the cardinality/dimension of the corresponding index subspace.

This is a rigorous way to realize already-specified real mode values. It does **not** derive the (lambda_i), the mode labels, or the Hilbert-space measure from the Golden Spheres geometry. Using this construction with fitted (lambda_i) would simply encode the target data into the operator.

## 3. Canonical geometric baseline on (S^3/2I)

Let (2I\subset SU(2)) act freely on the unit round three-sphere by the standard deck action, and set
\[
M=S^3/2I,\qquad
\mathcal H=L^2(M,d\mathrm{vol}_g).
\]
The quotient inherits the unit-round metric (g). Define the nonnegative Laplace–Beltrami operator
\[
A=-\Delta_g,\qquad \mathcal D(A)=H^2(M).
\]
Since (M) is compact, smooth, and without boundary, (A) is self-adjoint and nonnegative on this domain and has compact resolvent. Its eigenvalues are drawn from the round-sphere levels
\[
\lambda_\ell=\ell(\ell+2),\qquad \ell=0,1,2,\ldots,
\]
with multiplicity
\[
m_\ell=\dim\big(\mathcal H_\ell(S^3)^{2I}\big),
\]
where (mathcal H_\ell(S^3)) is the degree-(\ell) spherical-harmonic eigenspace and the superscript denotes invariants under the chosen deck action. The quotient spectrum is obtained by retaining precisely these invariant modes.

For every (s>0), functional calculus defines
\[
R_s=e^{-s\sqrt A}.
\]
This is a bounded, positive, self-adjoint, injective compact operator. Its eigenvalues are
\[
\rho_\ell(s)=e^{-s\sqrt{\ell(\ell+2)}}
\]
with multiplicities (m_\ell). If one **assumes** (s=2\ln\varphi), then
\[
\rho_\ell=\varphi^{-2\sqrt{\ell(\ell+2)}}.
\]

All statements in this section are standard consequences of the compact quotient geometry and the spectral theorem. The scale (s=2\ln\varphi) is still an input here, not a result. More importantly, (R_s) is a canonical spectral semigroup operator on the quotient; no evidence presently identifies it with the full Golden Resonance Operator involving nested golden spheres, shell modes, or Pellis's three-term functional.

## 4. What a genuine nested-shell operator would require

If the physical configuration is a family of shells, the model must first specify the shell space. One possible *template*, not a selected model, is
\[
\mathcal H_{\rm sh}=\bigoplus_{n\in\mathcal N}
L^2(\Sigma_n,d\mu_n),
\]
where every shell (\Sigma_n), measure (d\mu_n), index set (\mathcal N), and identification between shells is explicitly given.

A shell operator could then be defined by a closed, lower-bounded quadratic form
\[
q[\Psi]=\sum_n q_n[\psi_n]
+\sum_{n\sim n'}q_{nn'}[\psi_n,\psi_{n'}],
\qquad \Psi=(\psi_n)_n.
\]
To turn this into a self-adjoint operator, the construction must state:
- the form domain (\mathcal Q(q)\), its density and completeness in the form norm;
- lower boundedness and closedness of (q);
- the exact intra-shell forms (q_n);
- the exact inter-shell coupling forms (q_{nn'}), including their coefficients and geometric origin;
- whether the shell index is finite, one-sided infinite, or two-sided infinite, and the endpoint conditions where relevant;
- the induced self-adjoint operator (R_{\rm sh}) from the representation theorem for closed semibounded forms.

If a radial differential expression is intended, the corresponding Sturm–Liouville data must instead be specified, for example
\[
\tau u=\frac1{w(r)}
\left[-\frac{d}{dr}\!\left(p(r)\frac{du}{dr}\right)
+V(r)w(r)u\right],
\]
with real coefficient functions, positive weights, interval, endpoint classification, and self-adjoint boundary conditions. These coefficients and conditions cannot be inferred merely from the phrase “nested golden spheres”.

No shell coupling, potential, radial measure, or boundary condition is introduced in this note: choosing one without an independent physical/geometric derivation would create a new model rather than reconstruct Pellis's.

## 5. Non-uniqueness: geometry and symmetry do not fix the operator

Even after fixing (M) and its metric, the operators
\[
A,\qquad A+cI,\qquad f(A)
\]
are distinct self-adjoint operators for suitable real (c) and real Borel functions (f) on the spectrum (with the appropriate domains). They share the eigenvectors of (A), and many choices preserve every isometry symmetry of the metric, while their eigenvalues and semigroups differ.

Thus:
1. the geometry plus an explicitly chosen kinetic-energy principle can motivate (A=-\Delta_g);
2. the geometry alone does not prove that the resonance operator must be (A), (e^{-s\sqrt A}), or a shell-coupled modification;
3. symmetry constrains admissible operators but generally leaves functions of invariant operators and coupling constants undetermined;
4. a target expectation value cannot be used to choose among these operators without circularity.

The operator-selection principle must therefore be stated independently of the fine-structure expression and the desired Pellis coefficients.

## 6. Required operator specification (acceptance checklist)

A PEL-04 solution must provide all of the following before any physical interpretation:

| Item | Required statement | Current status |
|---|---|---|
| Configuration space | Exact manifold/graph/shell space, topology and geometric data | **Partial:** (S^3/2I) is a candidate spectral space; nested-shell space not fixed |
| Hilbert space | Exact field/state space and inner product | **Partial:** (L^2(S^3/2I,d\mathrm{vol})) for the canonical baseline only |
| Operator expression | Differential, integral, matrix, or form definition with all coefficients | **Missing for the GSR operator** |
| Dense domain | Explicit operator domain or closed quadratic-form domain | **Baseline specified; GSR missing** |
| Boundary/matching data | Endpoint, shell, throat, and inter-sheet conditions | **Missing for the GSR operator** |
| Self-adjointness | Proof for the stated realization | **Baseline established; GSR missing** |
| Spectrum | Eigenvalues, continuous spectrum if any, multiplicities | **Baseline characterized; GSR spectrum missing** |
| Operator-selection principle | Why this operator, rather than another symmetry-compatible one | **Missing** |
| Relation to Pellis functional | Derive the three contributions and coefficients from this operator | **OPEN (PEL-01–PEL-03)** |

## 7. Relationship to PEL-05 and PEL-06

The dependency is now explicit:
- PEL-04 must first define the operator and its spectral projections.
- PEL-05 must then select a state independently and prove existence/uniqueness or controlled degeneracy. Even a fully specified self-adjoint operator does not determine the state-dependent measure (\mu_\Psi(B)=\langle\Psi,E_R(B)\Psi\rangle).
- PEL-06 must derive the semigroup scale (s), rather than inserting (2\ln\varphi) by convention.

The canonical quotient semigroup in §3 supplies a reproducible baseline for comparing proposed shell models; it does not close any of these three problems.

## 8. Conclusion and status

**PEL-04 remains OPEN.** We now have a precise mathematical distinction between:
- an abstract diagonal self-adjoint realization of a prescribed mode list;
- the canonical Laplacian and its spectral semigroup on (S^3/2I);
- the still-undefined physical Golden Resonance Operator on nested shells.

The first two are well-defined mathematical constructions under their stated hypotheses. The third requires additional geometric and physical input that is not currently fixed. No spectrum, multiplicity table, golden scale, or fine-structure coefficient is claimed for the missing operator.
