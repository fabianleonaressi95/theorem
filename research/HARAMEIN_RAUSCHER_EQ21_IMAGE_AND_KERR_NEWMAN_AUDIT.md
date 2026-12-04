# Haramein–Rauscher: image-checked eqs. (21), (24)–(26), and Kerr–Newman modification (50)–(54)

Date: 2026-12-04  
Source: N. Haramein & E.A. Rauscher, “The Origin of Spin: A Consideration of Torque and Coriolis Forces in Einstein’s Field Equations and Grand Unification Theory”, *Beyond the Standard Model: Searching for Unity in Physics* (2005), pp. 153–168. Primary PDF: https://www.spirit-science.fr/ArchivesScientifiques/HARAMEINtorque.pdf

This is an image-level supplement to:
- `audits/haramein_equations_14_38_44_dimensional_audit.md` (merged through PR #860);
- `research/HARAMEIN_RAUSCHER_EQ20_29_RECONSTRUCTION.md` (merged through PR #870).

It corrects the evidentiary status of the earlier text-layer transcription. It does not claim that the proposed field equations have been solved or validated.

## 1. Image-checked transcription: pp. 158–159

### Equation (20)

The page image reads
[
\delta\int \sqrt{-\eta}\,(R+L)\,d^4x=0.
]
The square-root density is visible in the source image. A plain-text transcription that omits it is incomplete.

### Equation (21)

The page image reads
[
-\eta^{\mu\nu}
+\nabla_{\sigma}\tau^{\mu\nu\sigma}
+2\tau^{\mu}{}_{\sigma\beta}\tau^{\sigma\beta\nu}=0.
\tag{21}
]

The prose immediately following calls \(\eta^{\mu\nu}\) “the Einsteinian tensor of U4 space time”. Earlier, however, the text defines \(\eta_{\mu\nu}\) as \(g_{\mu\nu}\) expressed in U4. This is a notation collision that must be resolved: the same eta symbol appears to denote both a metric and an Einstein-like tensor (possibly with index placement being used inconsistently).

**Correction to the previous reconstruction:** equation (21) cannot safely be classified as a pure teleparallel flatness equation \(R(\Gamma)=0\) from its displayed form. Its first term is explicitly described by the authors as an Einsteinian tensor, and the remaining terms are a divergence and a quadratic torsion contraction. The strongest defensible reading is an Einstein-like equation with torsion corrections, while the precise connection and curvature entering \(\nabla\) remain undefined. “Absolute parallelism” is asserted elsewhere in the paper, but does not by itself prove that (21) is equivalent to the Weitzenböck condition.

### Equations (22)–(24)

The page image reads
[
\delta\int (R_{\rho}+\kappa L_{\rho}+K L_{\alpha})\,d^4x=0,
\tag{22}
]
[
\delta L_{\rho}=T_{\rho}{}^{\mu\nu}\,\delta g_{\mu\nu},
\qquad
\delta L_{\alpha}=j_{\alpha}{}^{\mu\nu}\,\delta\psi_{\mu\nu},
\tag{23a,b}
]
and
[
J^{\mu\nu}=\kappa T^{\mu\nu}-\frac K2j^{\mu\nu}.
\tag{24}
]

The exact placement of indices in (23a,b) is transcribed from the scan; the paper does not provide enough definitions in this passage to determine whether these are tensor densities, whether the metric variation is with respect to \(g_{\mu\nu}\) or its inverse in the convention used elsewhere, or what field space \(\psi_{\mu\nu}\) belongs to. The action in (22) is not a fully specified functional until \(L_{\alpha}\), its arguments, and the boundary conditions are supplied.

### Equations (25)–(26)

The scan gives the following legible structure:
[
\eta^{\mu\nu}
-2\tau^{\mu}{}_{\alpha\beta}\tau^{\nu\alpha\beta}
=J^{\mu\nu}.
\tag{25}
]
The source image makes the contraction legible; the text layer was too corrupted to establish it. The left-hand side is symmetric in \(\mu,\nu\) when the contraction is performed with a symmetric metric. Therefore (25) requires the symmetric part of \(J^{\mu\nu}\) to match it. But (24) includes \(j^{\mu\nu}\), whose symmetry is not specified. If \(j^{\mu\nu}\) is antisymmetric, (24) and (25) force an additional constraint (or a projection) that the paper does not state.

Equation (26) is printed as a divergence of the torsion-like object equal to a product of the torsion-like object and \(j\):
[
\tau^{\mu\nu,\sigma}{}_{;\sigma}
=\frac{3K}{s\kappa}\,
\tau^{\mu\nu}{}_{\alpha\beta}\,
j^{\alpha\beta\sigma}.
\tag{26, provisional transcription}
]
The denominator is visually read as \(s\kappa\) in the scan, but the symbol \(s\) is not defined in the surrounding passage and the index placement on the right-hand side is not fully unambiguous. Treat the coefficient and final free-index structure as **[OPEN: source notation unresolved]**, not as a cleanly established equation.

**Consequence:** equation (26) is not a simple homogeneous conservation law. Even on the provisional reading, it is a sourced, nonlinear divergence equation. It therefore cannot be used to assert \(\nabla_{\mu}\tau^{\mu\nu}=0\) without an additional argument.

## 2. Standard consistency requirements for (24)–(29)

Equation (29) is presented as an Einstein-like metric equation with a source containing both the ordinary stress-energy term and the torque/torsion term. If its left-hand side is the Einstein tensor of a metric-compatible Levi-Civita derivative, the contracted Bianchi identity requires
[
\nabla^{\mu}\bigl(KT_{\mu\nu}+\kappa\tau_{\mu\nu}\bigr)=0.
\tag{C}
]
This is a necessary compatibility condition, not an optional constitutive assumption.

The paper's statement \(\partial_{\nu}T^{\mu\nu}=0\) for the ordinary stress-energy part does not establish (C): it is a partial-derivative statement, and it does not determine the divergence of the added \(\tau_{\mu\nu}\) source. Equation (26), as printed, concerns a higher-rank torsion-like object and contains a source product; a contraction and derivation are required before it can imply (C).

The variational route also remains incomplete:
1. specify all independent fields (at least metric/coframe, affine or spin connection, \(\psi\), and electromagnetic potential);
2. specify \(L_{\rho}\) and \(L_{\alpha}\), including all index symmetries and density weights;
3. vary each field independently;
4. derive the diffeomorphism and local Lorentz/gauge Noether identities;
5. show that those identities imply (C), including boundary terms.

Until then the conservation status is **OPEN / not derived**, rather than a proven contradiction.

## 3. Kerr–Newman baseline: equations (50)–(52), p. 162

The source image gives
[
ds^2=-\frac{\Delta}{\rho^2}
\bigl(dt-a\sin^2\theta\,d\phi\bigr)^2
+\frac{\sin^2\theta}{\rho^2}
\bigl((r^2+a^2)d\phi-a\,dt\bigr)^2
+\frac{\rho^2}{\Delta}dr^2+\rho^2d\theta^2,
\tag{50}
]
[
\rho^2=r^2+a^2\cos^2\theta,
\qquad
\Delta=r^2-2mr+a^2+q^2.
\tag{51–52}
]
This is the Kerr–Newman form in the paper's stated \(G=c=1\) convention. The paper defines \(a=s/M\) (angular momentum per mass). The standard Einstein–Maxwell verification requires not just this metric but also an electromagnetic potential \(A_\mu\), \(F=dA\), and the corresponding Maxwell stress tensor. Those data are not supplied alongside (50)–(52) in this passage.

## 4. Modified line element: equation (54), p. 163

The scan displays
[
\begin{aligned}
ds^2={}&-\frac{\Delta}{\rho^2}
\bigl(dt-2\sin^2\theta\,d\phi\bigr)^2
+\frac{\sin^2\theta}{\rho^2}
\bigl((r^2+a^2)d\phi-a\,dt\bigr)^2
+\frac{\rho^2}{\Delta}dr^2+\rho^2d\theta^2\\
&+\frac{\pi\ell^2Wr^4\Theta\cos^2\theta}{2mR}\,dr^2.
\end{aligned}
\tag{54, source-image transcription}
]
The first bracket appears in the image as \(dt-2\sin^2\theta d\phi\), whereas equation (50) has \(dt-a\sin^2\theta d\phi\). This may be a typographical/OCR/source-printing error, but it must not be silently repaired. If the printed coefficient really is the numeral 2, the expression is not the general Kerr–Newman bracket and has a dimensional problem when \(t,r,a\) carry length units and \(\phi\) is dimensionless. A source-image recheck at higher resolution is required before classifying it as a definite typo.

The added radial coefficient is
[
\delta g_{rr}
=\frac{\pi\ell^2Wr^4\Theta\cos^2\theta}{2mR}.
\]
This is a modification of one metric component, not yet a demonstrated solution. To establish a solution, the authors would need to insert the full metric into the stated field equations and show the residual vanishes for a specified source, connection, and parameter regime.

### Dimensional gate for the added term

In geometric units with length-valued \(r,m,R,\ell\), and with shear modulus/energy density \([W]=L^{-2}\), the displayed correction has
[
[\delta g_{rr}]
=L^2\,L^{-2}\,L^4/(L\,L)=L^2,
]
whereas \(g_{rr}=\rho^2/\Delta\) is dimensionless in length coordinates. This is a **conditional dimensional mismatch** under those standard geometric-unit assignments. It can only be removed by an explicitly stated alternative normalization/dimension for \(W\), \(R\), or the coordinates; “Planck units” alone do not define those assignments. The paper says \(E\) and \(m\) are in Planck units, but does not give a complete dimensional dictionary for every factor in (54).

## 5. What can and cannot currently be claimed

| Claim | Status | Reason |
|---|---|---|
| (50) is the Kerr–Newman baseline form | **RECONSTRUCTED** | Image transcription agrees with the standard line element |
| (54) adds a torque-dependent \(dr^2\) term | **SOURCE-REPORTED** | Explicit in the page image |
| (54) solves the modified equations (29)/(44) | **OPEN** | No substitution/residual calculation; source tensors and connection are not fixed |
| (54) solves coupled Einstein–Maxwell | **OPEN** | No accompanying \(A_\mu\), \(F_{\mu\nu}\), or Maxwell residual in this section |
| Added \(g_{rr}\) term is dimensionless | **CONDITIONAL / FAILS under standard geometric units** | The displayed factors give \(L^2\) if \(W\) is an energy density and \(m,R,r,\ell\) are lengths |
| First bracket of (54) is exactly the same Kerr–Newman structure as (50) | **OPEN** | Scan appears to show 2 where (50) has \(a\); requires source erratum or author clarification |
| The torque parameter vanishes to recover Kerr–Newman | **CANDIDATE TEST, NOT SHOWN** | Setting \(W\Theta=0\) removes the extra radial term, but the first-bracket discrepancy must also be resolved |

## 6. Reproducible falsification programme

A genuine verification should be implemented in this order:

1. **Freeze the exact printed metric.** Keep both interpretations of the first bracket (literal numeral 2 and hypothesized \(a\)) as separate branches; do not overwrite the source transcription.
2. **Define the source model.** Give \(T_{\mu\nu}\), \(\tau_{\mu\nu}\), the higher-rank torsion field, its potential, and the affine/spin connection, with dimensions and symmetries.
3. **Compute geometric residuals.** Symbolically or with validated tensor algebra, calculate \(G_{\mu\nu}[g]\), the torsion/contorsion contributions, and the residual of (29) for the declared source. Report componentwise residuals, not visual similarity to Kerr–Newman.
4. **Check Maxwell independently.** Supply \(A_\mu\), calculate \(F=dA\), test \(dF=0\), \(\nabla_\mu F^{\mu\nu}=J^\nu\), and verify that the electromagnetic stress tensor used in the metric equation is the one derived from that same field.
5. **Check the Bianchi/Noether constraint.** Verify (C) and the local Lorentz/diffeomorphism identities with the same connection convention.
6. **Take limits.** With the new coupling set to zero, recover Kerr–Newman; then \(q\to0\) gives Kerr; then \(a\to0\) gives Reissner–Nordström; \(q,a\to0\) gives Schwarzschild. Check regularity away from the standard ring singularity and horizon coordinate singularities.
7. **Only then** compare any discrete Q6/Cartan implementation. A Q6 plaquette holonomy or cubical torsion cochain is a discretization candidate, not evidence that the continuum metric solves the field equations.

## 7. Epistemic summary

- **[SOURCE-TRANSCRIBED]** equations and claims read from page images 158, 162, 163.
- **[CHECKED]** equation (21) contains an Einstein-like term plus torsion divergence/quadratic terms; the earlier pure-Weitzenböck interpretation is too strong.
- **[CONDITIONAL]** dimensional mismatch in the extra \(g_{rr}\) term under standard geometric-unit assignments.
- **[OPEN]** exact interpretation of eta, coefficient in (26), first bracket in (54), full action/source definitions, Bianchi compatibility, Maxwell potential, and field-equation residual.
- **[NOT CLAIMED]** no validation or refutation of the complete Haramein–Rauscher model, and no numerical or symbolic solution residual has yet been computed.

