# QCD vacuum topology, RGS spectral geometry, and induced gravity

**Status:** RESEARCH PROGRAM / OPEN  
**Epistemic classification:** literature result + proposed mathematical bridge; no derivation of QCD dark energy from Q6 is claimed.  
**Date:** 2026-12-02

## 1. Scope and motivation

Lee, van de Bruck, Di Valentino, Van Waerbeke and Zhitnitsky propose that a time-dependent contribution to dark energy may arise from the non-perturbative topological structure of the QCD vacuum. Their cosmological implementation compares this model with \(\Lambda\)CDM and \(w_0w_a\)CDM using CMB, DESI DR2 BAO and Type-Ia supernova data.

The proposed RGS–PRISM–PSU connection is a separate research hypothesis: investigate whether discrete geometric and spectral data can provide a controlled effective description of geometry-dependent vacuum contributions. This document does **not** identify Q6 topology with QCD topological sectors, and does **not** claim that a graph determinant derives the QCD result.

Primary references:

- D. H. Lee et al., *Evolving Dark Energy Is Vacuum Energy After All*, arXiv:2606.20036, version 3 (26 Nov 2026), published in *The Astrophysical Journal* 1012 (2026), 172. DOI: [10.3847/1538-4357/aeb9cc](https://doi.org/10.3847/1538-4357/aeb9cc).
- L. Van Waerbeke and A. Zhitnitsky, *DESI results and dark energy from QCD topological sectors*, *Physical Review D* 114, 103509 (2026), DOI: [10.1103/16mj-vjg9](https://doi.org/10.1103/16mj-vjg9).

## 2. What the QCD-DE model actually asserts

The vacuum contribution is defined schematically as a difference between the QCD vacuum energy in an expanding FLRW geometry and in Minkowski spacetime:

\[
\rho_{\rm DE}=\Delta\varepsilon_{\rm vac}
=\varepsilon_{\rm FLRW}^{\rm vac}-\varepsilon_{\rm Mink}^{\rm vac}.
\]

In the late-time, sufficiently slowly varying regime, the proposed scaling is

\[
\rho_{\rm DE}(t)\simeq c_H\,\Lambda_{\rm QCD}^{3} H(t),
\]

where \(c_H\) is a dimensionless coefficient and natural units \(c=\hbar=1\) are used. The dimensions are those of an energy density.

Crucial limitation: the authors state an adiabaticity condition for this linear-in-\(H\) behaviour. When the expansion changes too rapidly, the contribution is suppressed. Their cosmological implementation parametrizes this with

\[
\rho_{\rm DE}(z)=\beta(z)c_H\Lambda_{\rm QCD}^{3}H(z),
\qquad 0<\beta(z)<1,
\]

with \(\beta(z)\to 0\) at sufficiently high redshift and \(\beta(z)\to 1\) in the asymptotic de Sitter limit. The detailed suppression is not derived exactly for arbitrary histories; the switch function is a phenomenological implementation of the stated physical expectation.

The paper reports a favourable fit to the combined data sets it analyses. This is evidence about comparative cosmological fit, not a direct detection of QCD topology as the physical origin of dark energy.

## 3. Immediate consistency checks

### 3.1 Conservation and effective equation of state

If the dark-energy component is separately conserved in FLRW,

\[
\dot\rho_{\rm DE}+3H(\rho_{\rm DE}+p_{\rm DE})=0,
\]

then

\[
w_{\rm DE}
= -1-\frac{1}{3H}\frac{d\ln\rho_{\rm DE}}{dt}
= -1-\frac{1}{3H}
\left(\frac{\dot\beta}{\beta}+\frac{\dot H}{H}\right).
\]

This identity is a diagnostic, not an independent derivation of the authors' activation law. If energy exchange with other sectors is present, the continuity equation must instead include the corresponding source term and the above expression changes.

A valid implementation must check:
- positivity and regularity of \(\beta\);
- the early-time suppression;
- the late-time adiabatic regime;
- continuity and differentiability of \(\rho_{\rm DE}\);
- consistency with the Friedmann equations and the chosen conservation prescription.

### 3.2 Dimensional check

In natural units, \([H]=E\), \([\Lambda_{\rm QCD}]=E\), and hence
\([H\Lambda_{\rm QCD}^{3}]=E^4\), as required for an energy density. Dimensional agreement alone does not determine \(c_H\), \(\beta(z)\), or establish the mechanism.

## 4. Proposed RGS–PRISM bridge

The research question is:

> Can a controlled discrete geometric/spectral model produce a geometry-dependent effective vacuum functional whose continuum and gauge-theoretic limits can be compared with the QCD-DE mechanism?

The proposed chain is:

1. **Discrete complex:** use a finite cell complex (including Q6 where appropriate), with explicit boundary maps and cochain inner products.
2. **Discrete geometry:** define coframes, an independent connection, holonomies and torsion/curvature observables. State exactly which structures are combinatorial and which are geometric.
3. **Discrete Dirac/Hodge operators:** construct a self-adjoint operator on the chosen cochain or spinor space, with domain, inner product and boundary conditions specified.
4. **Effective action:** study a regulated determinant or heat-kernel quantity, for example
   \[
   \Gamma_{\rm eff}[g,\omega]
   =-\frac12\log\det{}'\!\left(\mathcal D^\dagger\mathcal D/\mu^2\right),
   \]
   where the prime removes zero modes and the regulator and subtraction prescription must be stated.
5. **Geometry comparison:** compare matched flat and expanding-background discretizations, holding topology, regulator, volume normalization and boundary data under control.
6. **Continuum limit:** establish convergence of operators and effective observables under a specified refinement/cut-and-project scheme before interpreting any term as a continuum vacuum-energy contribution.

This determinant is a proposed mathematical probe. It is not, by itself, the QCD partition function and cannot reproduce QCD topological susceptibility or tunnelling without additional gauge degrees of freedom and a justified mapping.

## 5. QCD topology is an additional layer, not a synonym for Q6 topology

A genuine QCD bridge must introduce gauge configurations and topological sectors. At minimum, the programme must identify:
- the gauge group and link variables on the discretization;
- a gauge-invariant lattice definition of topological charge (or a controlled continuum limit);
- the partition function resolved by topological sector;
- the observable corresponding to topological susceptibility;
- the coupling of the gauge sector to the chosen background geometry;
- the continuum and large-volume limits.

The Q6 Betti numbers, cycle spaces, graph spectra or face holonomies may be useful geometric inputs, but none is automatically the QCD topological charge. A map between these objects must be constructed and proved to preserve the relevant invariants.

## 6. Sakharov induced gravity: relation and limitation

Sakharov's induced-gravity idea motivates examining the gravitational terms generated by quantum fluctuations of matter fields. In a regulated one-loop effective action, a heat-kernel expansion can contain terms schematically of the form

\[
\Gamma_{\rm eff}[g]
\sim \int d^4x\sqrt{|g|}
\left(a_0\Lambda_{\rm UV}^4
+a_1\Lambda_{\rm UV}^2 R
+a_2\log(\Lambda_{\rm UV}/\mu)\,\mathcal R^2+\cdots\right).
\]

The coefficients depend on field content, regulator, couplings and renormalization prescription. The \(R\) term can be interpreted as an induced Einstein–Hilbert contribution under specified assumptions. The cosmological term and its renormalization remain a separate problem.

For this project:
- compute the discrete heat-kernel coefficients only after defining the operator and regulator;
- separate the induced Newton term from the vacuum-energy term;
- compare flat and FLRW effective actions with identical subtraction conventions;
- do not identify a finite graph spectral invariant with a physical cosmological constant without a scaling and renormalization argument.

## 7. Supertraces and supersymmetry: conditional extension

For a genuinely supersymmetric field content, bosonic and fermionic fluctuations can enter a supertrace,

\[
\operatorname{Str} F(\mathcal O)
=\operatorname{Tr}_{B}F(\mathcal O_B)
-\operatorname{Tr}_{F}F(\mathcal O_F).
\]

In heat-kernel language this can alter or cancel selected ultraviolet coefficients when the spectra and boundary conditions satisfy the required pairing. Such cancellations are not automatic in a nonsupersymmetric theory, and QCD in the Standard Model is not an exactly supersymmetric theory.

Therefore:
- treat SUSY/supertrace cancellation as a separate optional model extension;
- specify the bosonic and fermionic operator pair and their domains;
- prove spectral pairing or quantify its breaking;
- do not use formal supertrace notation to cancel vacuum energy without a physical field content and symmetry argument.

## 8. Falsifiable work packages

### WP1 — Reproduce the cosmological bookkeeping
Implement the published QCD-DE background equations and activation prescription from the paper. Reproduce the limiting behaviours and the effective equation-of-state relation. Record all priors, parameters and data combinations. This is a reproduction task, not a new derivation.

### WP2 — Discrete spectral prototype
On a small, exactly specified complex, construct the incidence matrices, inner products, Hodge Laplacians and a candidate Dirac operator. Verify adjointness, positivity where required, zero modes and convergence under refinement.

### WP3 — Geometry-dependent effective action
Define matched flat and FLRW discrete backgrounds. Compute regulated spectral differences and test regulator dependence. A nonzero difference is only a candidate geometric vacuum response until renormalization and continuum convergence are established.

### WP4 — Gauge-topological extension
Introduce lattice gauge variables and a defensible topological charge. Test whether the geometric discretization supports the required sector decomposition and susceptibility. No QCD claim before this work package succeeds.

### WP5 — Induced gravity and optional supertrace sector
Compute heat-kernel coefficients for the explicitly defined operators. Study boson–fermion pairing only in a specified SUSY extension. Keep induced \(R\), cosmological and higher-curvature terms separate.

### WP6 — Cosmological test
Only after deriving a controlled effective stress tensor, test the Friedmann system, conservation law, early-time suppression and late-time behaviour against independent cosmological data. Compare against \(\Lambda\)CDM and published QCD-DE implementation using matched data and likelihoods.

## 9. Acceptance criteria

A result may be upgraded from OPEN only if it supplies:
1. complete definitions of the discrete complex, operators, inner products and boundary conditions;
2. reproducible exact or numerical certificates for algebraic identities;
3. a stated regulator and subtraction scheme;
4. convergence evidence under refinement;
5. a covariantly consistent effective stress tensor;
6. an explicit map to QCD gauge topology if QCD language is used;
7. a cosmological likelihood comparison with documented data and priors.

A dimensional coincidence, a fit to a chosen curve, or a numerical spectral correlation is insufficient.

## 10. Current epistemic register

| Claim | Status |
|---|---|
| QCD-DE is a published model based on the QCD vacuum's topological structure | LITERATURE RESULT |
| Late-time scaling \(\rho_{\rm DE}\sim c_H\Lambda_{\rm QCD}^3H\) under an adiabatic condition | LITERATURE RESULT / REGIME-LIMITED |
| Early-time suppression represented by \(\beta(z)\) in the cosmological implementation | LITERATURE IMPLEMENTATION |
| Q6 topology is equivalent to QCD topological sectors | OPEN; no equivalence asserted |
| RGS discrete spectral action derives the QCD-DE scaling | OPEN |
| Sakharov induced-gravity terms can be studied through a regulated discrete effective action | RESEARCH PROGRAM |
| SUSY supertraces cancel the relevant vacuum contribution in this construction | OPEN; requires an explicit SUSY model |
| The proposed bridge explains observed dark energy | NOT ESTABLISHED |

## 11. References

1. Lee, D. H., van de Bruck, C., Di Valentino, E., Van Waerbeke, L. & Zhitnitsky, A. (2026). *Evolving Dark Energy Is Vacuum Energy After All*. arXiv:2606.20036v3. DOI: 10.3847/1538-4357/aeb9cc.
2. Van Waerbeke, L. & Zhitnitsky, A. (2026). *DESI results and dark energy from QCD topological sectors*. Phys. Rev. D 114, 103509. DOI: 10.1103/16mj-vjg9.
3. Sakharov, A. D. (1967). *Vacuum quantum fluctuations in curved space and the theory of gravitation*. Sov. Phys. Dokl. 12, 1040.

---
**Repository note:** This file defines a falsifiable research programme. It does not certify a theorem, a QCD derivation, or a validated cosmological model.
