# PSU–Q6 two-sheet throat model: finite construction and audit

**Date:** 8 December 2026  
**Status:** finite-dimensional numerical model; not a continuum theorem and not a particle-identification result.

## 1. Scope and preserved architecture

This implementation combines existing Q6 and PSU/Anti-Twin work without replacing the established operators:

- Q6 is the hexagram carrier \(T\times T\), with 64 vertices, 192 edges and 240 square faces.
- The reference partition remains \(64=1+7+7+49\). The 49 mixed modes are retained; none of these four counts is assigned to a particle species.
- PSU and Anti-Twin are two sheets, with \(l<0\) and \(l>0\), joined at the throat \(l=0\).
- The spinor sector retains conjugate sheet links \(U_- = U_+^*\), sheet exchange \(\tau_1\), charge reversal \(\tau_3\), and the locked chirality operator \(C_{\rm lock}=\tau_3\otimes\Gamma_*\).

The model is deliberately split into a cochain/Hodge sector and a spinor/Clifford sector. They are not identified by dimension or notation.

## 2. PSU length normalization

Use the existing model normalization

\[
\ell_{\rm PSU}=\lambda_{\rm PSU}\ell_P,\qquad
r_{\rm PSU}=\ell_{\rm PSU}/2,
\]

with representative sheet locations in a minimal two-site truncation of the signed sheet coordinate (not a resolved radial profile):

\[
l_-=-\ell_{\rm PSU}/2,\qquad l_+=+\ell_{\rm PSU}/2,
\qquad l_{\rm throat}=0.
\]

The corresponding geometric bookkeeping quantities are

\[
A_{\rm eq}=\frac{\pi\ell_{\rm PSU}^2}{4},\qquad
V_{\rm PSU}=\frac{\pi\ell_{\rm PSU}^3}{6}.
\]

This is only a two-site truncation of the (l)-direction: it does not resolve the radial interiors of either sheet or solve the throat junction. The following are stipulated equivalent area and volume normalizations of this model, not derived areas/volumes of a solved Lorentzian metric. The scale parameter \(\lambda_{\rm PSU}>0\) remains free. No Planck-scale value is imposed by the audit.

The natural energy unit is

\[
E_{\rm PSU}=\frac{\hbar c}{\ell_{\rm PSU}}
=\frac{1}{\lambda_{\rm PSU}}\frac{\hbar c}{\ell_P}.
\]

A dimensionless throat coupling \(\kappa\) therefore corresponds to the bookkeeping scale
\(E_{\rm throat}=|\kappa|E_{\rm PSU}\). This is not a measured particle mass.

## 3. Q6 cochain and Hodge–Dirac sector

The canonical cubical incidence matrices are

\[
d_0\in\mathbb R^{192\times64},\qquad
d_1\in\mathbb R^{240\times192},
\]

with edge orientation \(0\to1\) along each bit axis and square orientation \(e_i\wedge e_j\), \(i<j\). The finite boundary identity is

\[
\boxed{d_1d_0=0}.
\]

On the two-skeleton \(C^0\oplus C^1\oplus C^2\), use the transparent unit-cochain-mass baseline

\[
D_H=
\begin{pmatrix}
0&d_0^\top&0\\
d_0&0&d_1^\top\\
0&d_1&0
\end{pmatrix},
\qquad
\Gamma_{\rm deg}=\operatorname{diag}(I_{64},-I_{192},I_{240}).
\]

Then \(D_H^\top=D_H\) and \(\{\Gamma_{\rm deg},D_H\}=0\) exactly. This is the unweighted combinatorial baseline. It does not replace the repository's Whitney/FEEC mass matrices, and the two-skeleton alone is not a full 3-dimensional cubical de Rham complex.

The two-sheet operator with throat bridge is

\[
D_H^{(2)}=I_2\otimes D_H+\kappa\,\tau_1\otimes I_{496}.
\]

The sheet exchange \(J_{\rm sheet}=\tau_1\otimes I\) commutes with this operator. The throat term is mass-like and breaks the degree anticommutation by the predictable amount

\[
\left\|\{\ I_2\otimes\Gamma_{\rm deg},D_H^{(2)}\ \}\right\|_F
=2|\kappa|\sqrt{2\cdot496}.
\]

The audit checks this identity rather than incorrectly requiring the massive operator to remain degree-chiral.

## 4. Spinor/Clifford sector

The existing finite Q6 Clifford graph operator is reused, with 8 spinor components per vertex and dimension 512 per sheet. For a fixed link background \(U_+\), the Anti-Twin sheet uses its conjugate \(U_-=U_+^*\). In the \(U(1)\) test background this is implemented by reversing link phases.

Let \(H_\pm=iD_\pm\) be the Hermitian finite operators. The two-sheet operator is

\[
H_{\rm spin}^{(2)}=
\begin{pmatrix}
H_+&\kappa I_{512}\\
\kappa I_{512}&H_-
\end{pmatrix}.
\]

The locked chirality is

\[
C_{\rm lock}=\tau_3\otimes\Gamma_*.
\]

Because the kinetic blocks anticommute with \(\Gamma_*\), while the bridge flips the sheet label, the complete finite operator satisfies

\[
\boxed{\{C_{\rm lock},H_{\rm spin}^{(2)}\}=0}.
\]

The exchange flips the sheet charge \(Q=\tau_3\otimes I\). It also maps the operator with ordered backgrounds \((U_+,U_-)\) to the exchanged operator \((U_-,U_+)\). These are finite matrix identities; they do not prove a Lorentzian Dirac equation or an interacting continuum fermion theory.

## 5. Audit outcomes and epistemic boundaries

Run:

\`\`\`bash
python scripts/audit_psu_q6_two_sheet_throat.py
\`\`\`

Optional parameter scan:

\`\`\`bash
python scripts/audit_psu_q6_two_sheet_throat.py --lambda-psu 2.5 --throat-coupling 0.1
\`\`\`

The JSON report checks:

1. Q6 cell counts and \(d_1d_0=0\);
2. Hermiticity and sheet-exchange symmetry of the two-sheet Hodge operator;
3. the exact predicted degree-chirality breaking from the Hodge throat mass;
4. Hermiticity of the two-sheet spinor operator;
5. locked spinor chiral anticommutation;
6. conjugate-link sheet exchange and charge reversal.

The following remain **open** and are not claimed by this audit:

- deriving \(\lambda_{\rm PSU}\) or \(\kappa\) from a solved PSU metric/action;
- constructing a Lorentzian coframe, lapse, shift, causal structure and throat junction conditions;
- replacing the unit-mass Hodge baseline with the correct stratified Whitney/FEEC inner products and proving compatibility of the throat map;
- obtaining a refinement-consistent physical \(3+1\)-dimensional Dirac operator;
- proving a low-energy particle spectrum, boson/fermion statistics, QCD confinement, glueball/instanton masses, or phonon dispersion;
- deriving an energy difference \(E[g^+]-E[g^-]\) from a well-posed gravitational Hamiltonian or quasi-local energy.

In particular, the scale \(\ell_P\) is used only as a unit in the parameterization \(\ell_{\rm PSU}=\lambda_{\rm PSU}\ell_P\). The audit does not conclude that the PSU itself has Planck size.

## 6. Interpretation

This is the first executable two-sheet throat *operator model* on the existing Q6 carrier. It establishes a controlled finite algebraic interface between:

\[
\text{Q6 cochains/Hodge}
\quad+\quad
\text{Q6 Clifford spinors}
\quad+\quad
\text{PSU/Anti-Twin exchange}
\quad+\quad
\text{inter-sheet throat bridge}.
\]

It does not yet establish the proposed physical emergence map

\[
\text{PSU geometry}\to\text{gravitational energy}\to
\text{Q6 spectrum}\to\text{particle scales}.
\]

That map now has explicit parameters and finite tests, so the next work can target the missing metric/action and refinement theorems instead of relying on dimensional analogies.
