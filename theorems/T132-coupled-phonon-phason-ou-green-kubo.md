# T132 — Coupled phonon–phason stress correlations: exact OU benchmark

**Classification:** [P] exact finite-dimensional Gaussian identities under the stated reversible OU hypotheses; [N] deterministic block-sum checks and seeded exact-step Monte Carlo benchmark; [O] material Hamiltonian, Q6 calibration, physical phason kinetics, microscopic stress derivation and material transport.

**Dependencies:** T113-D, T113-G, T131. T132 is a controlled benchmark for T131's sector decomposition and Onsager–Casimir bookkeeping. It does not identify graph-internal variables with physical phasons.

## 1. Purpose and evidence boundary

This record constructs the smallest coupled two-coordinate model in which phonon, phason and interaction stress contributions can be separated and recombined exactly. It tests the algebra of the nine ordered sector-pair correlations and the zero-field reciprocal symmetry. A reversible Ornstein–Uhlenbeck (OU) process supplies a justified relaxation mechanism for this benchmark, so its finite correlation integral exists.

The OU bath is a mathematical benchmark input. It is **not** asserted to represent anharmonic relaxation, phonon scattering, phason flips, or a calibrated material. The resulting integrated response is a model coefficient in the benchmark's chosen units, not a measured or predicted material viscosity.

## 2. Coupled equilibrium model

Let \(q=(u,w)^T\), where \(u\) and \(w\) are independent model coordinates labelled phonon and phason. Set
\[
H(q)=\frac12q^TKq,\qquad
K=\begin{pmatrix}k_u&g\\g&k_w\end{pmatrix}=K^T\succ0.
\]
The nonzero off-diagonal coefficient \(g\) couples the two coordinates. At temperature \(T\), the equilibrium distribution is Gaussian with covariance
\[
\Sigma=k_BT K^{-1}.
\]
The reversible overdamped dynamics is
\[
dq=-\mu Kq\,dt+\sqrt{2\mu k_BT}\,dW_t,\qquad \mu>0.
\]
It has invariant covariance \(\Sigma\), satisfies detailed balance, and has propagator
\[
A(t)=e^{-\mu Kt},\qquad E(t)=\mathbb E[q(t)q(0)^T]=A(t)\Sigma.
\]
Because \(K\) is symmetric positive definite, the eigenvalues of the drift are positive and correlations relax exponentially.

## 3. Sector-resolved stress observables

Choose symmetric matrices \(S_{\rm ph},S_{\rm pha},S_{\rm int}\) and define centered quadratic observables
\[
\Pi_a(q)=\frac12\left(q^TS_aq-\operatorname{tr}(S_a\Sigma)\right),
\qquad a\in\{{\rm ph,pha,int}\}.
\]
They are a declared benchmark decomposition. The interaction matrix \(S_{\rm int}\) is not inferred from the coupling \(g\); in a material model all three matrices must be derived by differentiating one specified strain-dependent Hamiltonian, as required by T131.

For jointly Gaussian \(q(t),q(0)\), Wick's identity gives the exact ordered block
\[
\boxed{
C_{ab}(t)=\langle\Pi_a(t)\Pi_b(0)\rangle
=\frac12\operatorname{tr}\!\left[S_aE(t)S_bE(t)^T\right].
}
\]
Thus the total stress \(\Pi=\sum_a\Pi_a\) obeys
\[
C_{\Pi\Pi}(t)=\sum_{a,b}C_{ab}(t).
\]
There are three diagonal autocorrelations and six ordered cross-correlations. The \(({\rm int,int})\) entry is the interaction-stress autocorrelation, not a cross term.

## 4. Zero-field reciprocity and integrated response

The OU process above is reversible and has no time-reversal-odd external field. Its equilibrium cross-correlation matrix satisfies
\[
C_{ab}(t)=C_{ba}(t)
\]
for the even quadratic stress observables used here. This is the zero-field Onsager reciprocal benchmark. It does not imply that arbitrary non-equilibrium, driven, magnetic, or non-reversible models have the same symmetry; those require the full Onsager–Casimir field reversal and parity bookkeeping in T131.

The finite-window integrated block is
\[
\mathcal L_{ab}(t_{\max})=
\frac{1}{k_BT}\int_0^{t_{\max}}C_{ab}(t)\,dt.
\]
The total response is exactly the sum of all nine integrated blocks. Since the OU drift is stable, the infinite-time integral also exists in this finite model. Numerical output is nevertheless reported at finite \(t_{\max}\), with convergence checked by increasing the cutoff. No volume normalization is inserted: these \(\Pi_a\) are abstract benchmark observables, not extensive material stresses in a physical volume.

## 5. Reproducible implementation and tests

- Implementation: \`audits/phonon_phason/coupled_ou_green_kubo.py\`.
- Tests: \`tests/test_t132_coupled_ou_green_kubo.py\`.
- The exact correlation uses the matrix exponential obtained from the symmetric eigendecomposition of \(K\).
- The stochastic trajectory uses the exact finite-step OU transition and its invariant Gaussian covariance, not an Euler time-step approximation.
- Tests check zero-field reciprocity, exact recombination of all nine blocks into the total-stress correlation, block-sum consistency of the finite Green–Kubo integral, and agreement of the seeded simulation with the analytic lag-zero stress covariance within a declared Monte Carlo tolerance.

The benchmark uses synthetic \(K\) and \(S_a\) matrices. It does not contain Q6-derived force constants, a six-axis material embedding, a microscopic phason transition network, an anharmonic potential, a material strain derivative, or an independently validated bath.

## 6. Classification and next acceptance gates

- **[P]** Gaussian covariance, exact OU propagator, Wick correlation formula and nine-block recombination under the stated hypotheses.
- **[N]** Reproducible finite-dimensional computation and seeded Monte Carlo comparison. These are software/model checks, not experimental validation.
- **[O]** Derive \(K\) and all \(S_a\) from a common strain-dependent Q6/material Hamiltonian; specify physical masses and geometry; derive phason kinetics and anharmonic relaxation rather than inserting a bath by convenience; derive the microscopic momentum flux; test finite-size and long-time convergence; only then interpret an integrated response as a material transport coefficient.

No isotropic average over the six Q6 directions is introduced. A future Q6 realization must retain the six-axis anisotropy and report the full response tensor before any symmetry reduction.



## 7. Full Q6-space extension and non-arbitrary stress derivatives

The two-coordinate model above is an algebra benchmark. To connect it to the full 64-state Q6 substrate without choosing two Walsh modes by hand, let \(Q\in\mathbb R^{64}\) and use the exact product-Walsh basis from T100/T131. Its graph-only uncoupled stiffness is
\[
K_0=mI+\kappa_-L_-+\kappa_+L_+,
\]
with \(m>0\), \(\kappa_\pm\ge0\). A coupled extension is
\[
K(\varepsilon)=K_0+V_{\rm int}(\varepsilon),\qquad K(0)=K(0)^T\succ0.
\]
The matrix \(V_{\rm int}\) must be obtained from a declared interaction energy or independent calibration; it is not fixed by the graph factorization. The lower-only, upper-only and mixed Walsh subspaces have dimensions 7, 7 and 49 (plus the constant mode). They are not, without a separate material map, phonon, phason and interaction sectors.

For a single strain-dependent quadratic energy
\[
H_\varepsilon(Q)=\frac12Q^TK(\varepsilon)Q,
\]
define each conjugate observable by differentiation, not by an independently selected stress matrix:
\[
S_a=-\left.\frac{\partial K}{\partial\varepsilon_a}\right|_{\varepsilon=0},
\qquad
\Pi_a=\frac12\left(Q^TS_aQ-\operatorname{tr}(S_a\Sigma)\right).
\]
For the reversible OU process \(dQ=-\mu KQ\,dt+\sqrt{2\mu k_BT}\,dW_t\), the invariant covariance is \(\Sigma=k_BT K^{-1}\). With \(E(t)=e^{-\mu Kt}\Sigma\), the exact correlation and integrated response are
\[
C_{ab}(t)=\frac12\operatorname{tr}[S_aE(t)S_bE(t)^T],
\qquad
L_{ab}=\frac1{k_BT}\int_0^\infty C_{ab}(t)\,dt.
\]
The integral converges for finite-dimensional \(K\succ0\), \(\mu>0\). In an eigenbasis \(K=U\operatorname{diag}(\lambda_i)U^T\), it can be evaluated without time discretization:
\[
L_{ab}=\frac{k_BT}{2\mu}\sum_{i,j=1}^{64}
\frac{(U^TS_aU)_{ij}(U^TS_bU)_{ji}}
{\lambda_i\lambda_j(\lambda_i+\lambda_j)}.
\]
This formula is the exact 64-dimensional Gaussian benchmark. The nine ordered sector-pair blocks of the three declared channels still sum bilinearly to the total-stress response, but the channel definitions must all come from the same \(K(\varepsilon)\). A nonzero off-diagonal entry is not guaranteed merely by writing \(V_{\rm int}\ne0\); it must be calculated, and symmetry may force selected entries to vanish.

The graph-only limit \(V_{\rm int}=0\) is the null/control model. In that limit the Walsh basis diagonalizes \(K_0\), so all two-point correlations between distinct Walsh coordinates vanish. Comparing the coupled calculation with this control isolates effects of the specified interaction. This does not by itself establish material phonon–phason coupling: that interpretation still requires the microscopic displacement/internal-variable map and calibrated constitutive energy required by T131.

**Classification:** [P] the product-Walsh spectrum and the finite-dimensional OU/Wick/integral identities under the hypotheses above; [N] a 64-dimensional implementation and its tests; [O] physical identification of the sectors, derivation of \(V_{\rm int}\), stress calibration, and material transport.


Implementation of the full-space audit: `audits/phonon_phason/q6_green_kubo_64.py`. Tests: `tests/test_q6_green_kubo_64.py`. The script checks the product-Walsh basis, both factor Laplacians, the 1+7+7+49 projector ranks, positive stiffness, and the symmetric positive-semidefinite integrated OU response for a declared synthetic cross-factor perturbation. The perturbation is a reproducibility fixture, not a fitted or material-derived interaction.
