# PSU–Anti-Twin covariant action reconstruction: what is and is not determined

**Status:** STRUCTURAL_CLASSIFICATION / CONDITIONAL_NO_GO; no PSU action has been derived.
**Parent:** PR #1541, stacked on the Ellis–Bronnikov control geometry.

## 1. Available variables and the missing data

The presently explicit macroscopic variables are
\[
g_+=g_c+g_r,\qquad g_-=g_c-g_r,
\]
together with a finite cubical Q6 connection/cochain and its signed antipodal pullback. This is not yet a covariant field theory.

Before writing an action one must specify: (i) whether $g_\pm$ are two Lorentzian metrics on one identified manifold or metrics on distinct sheets; (ii) the map identifying points/tensors across sheets; (iii) the continuum field, bundle and gauge group to which the finite edge cochain is to converge; (iv) the transformation laws and constraints; (v) which metric matter sees. The existing discrete connection certificate supplies none of (i)–(v). In particular, a finite edge cochain is not automatically a continuum one-form $A_\mu$.

Therefore no unique $S_{PSU}$, $T_{\mu\nu}^{PSU}$, or sign of $T_{kk}$ follows from the present data. Assigning a phantom kinetic term would simply insert the desired NEC violation by hand.

## 2. Minimal covariant two-metric test class (an ansatz, not the PSU action)

If and only if both sheets can be identified on a common four-manifold and $g_\pm$ are nondegenerate Lorentzian metrics, a controlled starting class is the ghost-free Hassan–Rosen bimetric form:
\[
\begin{aligned}
S_{bi}={}&\frac{M_+^2}{2}\int\!\sqrt{-g_+}\,R[g_+]\,d^4x
+\frac{M_-^2}{2}\int\!\sqrt{-g_-}\,R[g_-],d^4x\\
&-m^2M_{eff}^2\int\!\sqrt{-g_+}
\sum_{n=0}^4\beta_n e_n(X)\,d^4x
+S_{m,+}[g_+,\Psi_+]+S_{m,-}[g_-,\Psi_-],
\end{aligned}
\]
where $X=\sqrt{g_+^{-1}g_-}$ and $e_n$ are the elementary symmetric polynomials. This is a *candidate test class* chosen because it gives a known covariant interaction between two metrics; it is not derived from PSU microphysics.

An exact sheet-exchange symmetry requires equal Einstein–Hilbert normalizations and a potential invariant under $g_+\leftrightarrow g_-$ (using $\sqrt{-g_+}e_n(X)=\sqrt{-g_-}e_{4-n}(X^{-1})$, this entails the corresponding reflected coefficient condition $\beta_n=\beta_{4-n}$, up to the common normalization). Matter couplings must also be exchanged. The map between sheets is part of the definition, not an optional notation.

The field equations and interaction stress tensors must be obtained by independent variations:
\[
\frac{2}{\sqrt{-g_\pm}}\frac{\delta S_{bi}}{\delta g_\pm^{\mu\nu}}=0,
\qquad
T^{(int,\pm)}_{\mu\nu}:=-\frac{2}{\sqrt{-g_\pm}}
\frac{\delta S_{int}}{\delta g_\pm^{\mu\nu}}.
\]
The physically measured metric has to be declared before comparing any effective source with the Ellis tensor.

## 3. Exact obstruction on the proportional branch

On the proportional branch $g_+=g_-=g$, one has $X=I$. The bimetric interaction potential then reduces, in each metric equation, to a term proportional to $\delta^\mu{}_\nu$; equivalently its effective stress is proportional to $g_{\mu\nu}$. Consequently, for every null vector $k$,
\[
T^{(int)}_{\mu\nu}k^\mu k^\nu\propto
g_{\mu\nu}k^\mu k^\nu=0.
\]
Thus the algebraic bimetric potential on the proportional branch cannot provide the strictly negative radial null contraction required by the fixed Ellis geometry. It can shift a cosmological-constant-like term, but it cannot replace the phantom source there.

This is a conditional exact no-go for that branch, not a no-go for all bimetric dynamics. A non-proportional solution or derivative dynamics for the relative mode would require a separate analysis of the full equations, constraints, perturbative spectrum and stability.

## 4. Where the discrete Anti-Twin connection could enter

The existing Q6 object is a finite 1-cochain with a certified signed antipodal pullback. It can enter a continuum action only after constructing and validating an interpolation/reconstruction map
\[
I_h:C^1(Q_6)\longrightarrow\Omega^1(\mathcal M,\mathfrak g)
\]
for a specified continuum manifold $\mathcal M$ and Lie algebra $\mathfrak g$, together with convergence, gauge covariance and compatibility with sheet exchange. Neither $\mathcal M$, $\mathfrak g$, nor $I_h$ is currently fixed by the certificate.

Only after that step could one test a gauge kinetic term such as
\[
S_A=-\frac{1}{4g_A^2}\int\sqrt{-g}\,
\mathrm{tr}(F_{\mu\nu}F^{\mu\nu})\,d^4x.
\]
For an ordinary positive-sign Yang–Mills kinetic term, the classical stress tensor obeys the null energy condition; it does not by itself supply the negative Ellis radial $T_{kk}$. Couplings to the relative metric or modified gravitational terms would have to be explicitly specified and varied.

## 5. Required next derivation

1. Decide whether $g_\pm$ are two metrics on a common manifold or two pullbacks related by a specified sheet map.
2. Declare the physical metric and the matter coupling.
3. Derive the exact Anti-Twin action on every field and impose exchange invariance.
4. Either derive a continuum connection from the finite Q6 cochain, or keep the connection out of the continuum action for now.
5. Vary the complete action with respect to both metrics and all fields; verify the Bianchi/conservation identities.
6. Solve the coupled field equations with two asymptotically flat ends and a regular throat. Evaluate the derived radial null contraction, not a fitted target.
7. Compute the quadratic perturbation action and test for ghosts, gradient instabilities and strong coupling.

## 6. Epistemic ledger

- **EXACT_INPUT:** $g_\pm=g_c\pm g_r$ notation and finite Q6 signed antipodal cochain certificate.
- **CONDITIONAL_STANDARD_ANSATZ:** Hassan–Rosen two-metric action, conditional on a common manifold and two Lorentzian metrics.
- **EXACT_CONDITIONAL_NO_GO:** the algebraic bimetric potential on the proportional branch has zero null contraction and cannot source the Ellis negative $T_{kk}$.
- **OPEN:** whether $g_\pm$ are actual dynamical metrics; continuum lift of the Q6 connection; PSU-derived interaction coefficients; a non-proportional throat solution; stability; physical PSU interpretation.

No phantom field or negative kinetic coefficient is introduced as a PSU assumption. No claim is made that the bimetric ansatz is the PSU action.
