# Haramein–Rauscher (2005): exact torque equations and dimensional audit

**Status:** source equations transcribed from the PDF image and searchable text; dimensional conclusion is conditional on the paper's stated identification of T_mu_nu as the ordinary stress-energy tensor. This is an independent audit, not a rewrite of the source.

**Primary source:** Haramein & Rauscher (2005), pp. 156, 158–161. PDF: https://www.spirit-science.fr/ArchivesScientifiques/HARAMEINtorque.pdf

## 1. Equation (14): the proposed torque tensor

The page-156 source image gives
\[
\tau_{\mu\nu}=\frac{\pi W r^4\Theta_{\mu\nu}}{2R}.
\tag{HR14}
\]
The accompanying text identifies W as a generalized modulus related to a shear tensor, r as a twist radius, R as a scalar curvature path in U4, and Theta_mu_nu as a rotation tensor. The preceding mechanical formula (12) is
\[
\tau=\frac{\pi M r^4\Theta}{2d},
\]
and the paper explicitly assigns it units dyne·cm.

If W has the stated shear-modulus units force/area, r,R are lengths, and Theta_mu_nu is dimensionless, then
\[
[W r^4/R]= (F L^{-2})L^4L^{-1}=FL,
\]
so (14) has torque dimensions. This dimensional check is internally compatible with the mechanical formula provided R is a length. It does not, by itself, make tau_mu_nu a stress-energy density. The paper does not fully specify the tensorial transformation law, symmetry, or frame-independent construction of Theta_mu_nu; those remain open.

## 2. Equations (38)–(43): Planck rescaling

The page-160 image gives:
\[
\mathbf T^{\mu\nu}
=\frac{8\pi c^4}{G}T^{\mu\nu}
+\frac{8\pi G}{c^4}\,\ell\,\tau^{\mu\nu}.
\tag{HR38}
\]
\[
F=\frac{c^4}{G},\qquad
\ell=\left(\frac{G\hbar}{c^3}\right)^{1/2}
=\left(\frac{c\hbar}{F}\right)^{1/2}.
\tag{HR39-41}
\]
\[
\frac{8\pi}{F}\left(\frac{c\hbar}{F}\right)^{1/2}\tau^{\mu\nu}
=\frac{8\pi(c\hbar)^{1/2}}{F^{3/2}}\tau^{\mu\nu}.
\tag{HR42}
\]
\[
\mathbf T^{\mu\nu}
=8\pi F T^{\mu\nu}
+\frac{8\pi(c\hbar)^{1/2}}{F^{3/2}}\tau^{\mu\nu}
=8\pi F\left[
T^{\mu\nu}+\frac{(c\hbar)^{1/2}}{F^{5/2}}\tau^{\mu\nu}
\right].
\tag{HR43}
\]

The page-161 image gives
\[
R_{\mu\nu}-\frac12 R\eta_{\mu\nu}-\Lambda\eta_{\mu\nu}
=\frac{8\pi c^4}{G}T_{\mu\nu}
+\frac{8\pi G}{c^4}\,\ell\,\tau_{\mu\nu}.
\tag{HR44}
\]
The source text says the left side has units cm² and that ell is in cm. The standard Ricci/Einstein tensor, for coordinates with dimensions of length and a dimensionless metric, has units cm^-2, not cm².

## 3. Dimensional audit against the standard meaning of stress-energy

Use the paper's own stated assignments:
- F=c^4/G: force;
- ell: length;
- tau_mu_nu: torque, force × length (as explicitly stated for the torque term);
- T_mu_nu: ordinary stress-energy density, energy/volume = force/area;
- R_mu_nu: curvature, length^-2.

Then the two terms on the right of (HR44) do not have curvature dimensions:

1. The first coefficient in (HR44) is c^4/G=F, not the standard Einstein coupling G/c^4=1/F. Multiplying a force by an energy density does not produce inverse length squared.
2. The second term (G/c^4) ell tau=(1/F) L (F L) has dimensions L^2, not L^-2.

Thus, under the ordinary stress-energy and curvature conventions that the paper names, (HR44) is dimensionally inconsistent as printed. The statement in the paper that the left side has units cm² compounds the issue: standard curvature has units cm^-2. This is stronger than the initial memo's open label, but the conclusion remains conditional on the paper's definitions of T_mu_nu, tau_mu_nu, coordinates and geometric units. To rescue the equation, the authors' T_mu_nu and/or tau_mu_nu would need nonstandard dimensions explicitly defined; a simple verbal appeal to Planck rescaling is not enough.

There is also an internal bookkeeping issue to resolve: (HR38) and (HR43) use the same coefficient 8 pi c^4/G=8 pi F on T_mu_nu, while the standard Einstein equation uses 8 pi G/c^4=8 pi/F. The reciprocal cannot be changed without redefining the source tensor and documenting that redefinition.

## 4. Consequence for the proposed Cartan action

The variational benchmark in the companion audit uses the standard convention
\[
G_{\mu\nu}+\Lambda g_{\mu\nu}=\frac{8\pi G}{c^4}T_{\mu\nu}
\]
in the torsion-free limit. Therefore the source term in (HR44) cannot be inserted into that action as-is.

There are only legitimate next moves:
1. derive a complete nonstandard unit convention and source normalization from the paper's definitions, then check every equation consistently; or
2. classify (HR44) as dimensionally inconsistent under standard physical definitions and construct a new, explicitly modified action whose sources have correct dimensions, labelling it as a repair/reformulation rather than as the original Haramein equation.

Do not silently replace c^4/G by G/c^4, nor rescale tau by hand, and then claim to have reproduced the 2005 model.

## 5. What remains to transcribe

The next source-level tasks are:
- reproduce the full right-hand side and conventions of (21), (24)–(29), including the exact definition of the antisymmetric source and the coupling K;
- inspect the page-161 image for every symbol in (44) (completed for the displayed equation above);
- transcribe the modified Kerr–Newman metric and test all field equations, not only the metric residual;
- derive the local Lorentz/diffeomorphism Noether identities for the proposed source and compare them with the standard Cartan spin-current identity.

## 6. Source-image checkpoints

- Equation (14), printed p. 156: PDF page image 4 (page-156 image).
- Equations (36)–(43), printed p. 160: PDF page image 8 (page-160 image).
- Equation (44), printed p. 161: PDF page image 9 (page-161 image).

The image transcriptions are more reliable than OCR ordering for the displayed equations. Any later code should use this transcription only after a second independent check.
