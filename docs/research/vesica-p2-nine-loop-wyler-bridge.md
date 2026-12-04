# Vesica P2 spectrum, Jitterbug nine-current circuit, and Wyler's factor 9

**Status:** exact local P2 finite-element algebra and T068 quadratic moment identity; conditional numerical circuit cross-check; proposed physical identification remains OPEN.

## 1. Exact P2 triangle operator

Use the quadratic Lagrange basis on an equilateral triangle of side \(r\), ordered as the three vertices followed by edge midpoints \((12),(23),(31)\). Direct integration gives
\[
M=\frac{\sqrt3 r^2}{720}M_0,\qquad K=\frac{\sqrt3}{18}K_0,
\]
with the exact integer matrices \(M_0,K_0\) and characteristic polynomial recorded by the executable audit. The mass leading principal minors are
\[
6,\ 35,\ 196,\ 5712,\ 119808,\ 2211840,
\]
so \(M\) is positive definite. Exact rational arithmetic gives
\[
\det(\mu I-M_0^{-1}K_0)=
\mu(\mu-\tfrac12)^2(\mu-2)(\mu-3)^2.
\]
Hence
\[
L_{P_2}=M^{-1}K=\frac{40}{r^2}M_0^{-1}K_0
\]
has spectrum
\[
\{0,\ 20/r^2,\ 20/r^2,\ 80/r^2,\ 120/r^2,\ 120/r^2\}.
\]
For two uncoupled reflected sheets the multiplicities double:
\[
\{0^{(2)},(20/r^2)^{(4)},(80/r^2)^{(2)},(120/r^2)^{(4)}\}.
\]

The scale-free positive-level ratios are \(1:4:6\). Under the comparison normalization \(Y=(r^2/20)L_{P_2}\), the paired spectrum is
\[
\{0^{(2)},1^{(4)},4^{(2)},6^{(4)}\}.
\]
This is an exact appearance of the ratio \(4:6\), but a level-1 sector remains. No quotient, constraint or physical selection rule removing it has been established. This is **not** yet a derivation of the reduced \(\{0,4,6\}\) spectrum; \(1/20\) is only a comparison normalization.

## 2. T068 covariance on P2 observables

For a uniform equilateral triangle,
\[
\Sigma_F=\frac{r^2}{24}P_{\parallel}.
\]
For a quadratic scalar observable \(g\in P_2(F)\), the Hessian is constant and the third-order remainder vanishes:
\[
\mathbb E_F[g(X)]
=g(c_F)+\frac12D^2g:\Sigma_F
=g(c_F)+\frac{r^2}{48}\Delta_F g.
\]
Unlike the affine P1 case, this correction is generally nonzero. It is an exact quadrature identity, not a spectral operator until a bilinear form, domain, measure and assembly rule are specified.

## 3. What the Jitterbug “nine loops” actually are

The existing circuit model in the repository defines:
- one fixed circular, voltage-driven primary;
- eight moving receiver windings, each following the perimeter of one actual rigid triangular Jitterbug panel;
- a coupled \(9\times9\) inductance matrix and nine current coordinates.

It uses a regularized polygonal Neumann kernel and midpoint quadrature. Its discrete energy balance is checked. The Gray/Jitterbug motion is prescribed at constant speed, not solved as actuator dynamics. Finite conductor cross-section, insulation, leads, crossovers, wire-derived resistance and experimental calibration remain outside the model.

There is therefore a concrete nine-current Jitterbug construction. It is **not** a nine-cycle in the panel-contact graph \(Q_3\), which has only eight vertices and no simple 9-cycle. “Nine-loop circuit” and “nine-cycle in the panel graph” are distinct mathematical objects.

## 4. Comparison with Wyler's numerator

The expression audited in the repository is
\[
\alpha_W=\frac{9}{8\pi^4}
\left(\frac{\pi^5}{2^4\,5!}\right)^{1/4},
\qquad \alpha_W^{-1}\simeq137.0360824481643.
\]
The numerator \(9\) is explicit, and
\[
2^4\,5!=1920=|W(D_5)|.
\]
The Jitterbug circuit also has a count \(9\), but the meanings differ: the circuit's 9 is the dimension/count of electrical current paths (one primary plus eight receivers), while Wyler's 9 is a scalar prefactor. No trace formula, quotient, invariant measure, representation map or variational identity currently identifies the circuit count with that prefactor. Their equality is an exact numerical coincidence between two declared constructions, not a derivation of the fine-structure constant. The \(1920=|W(D_5)|\) identity is independent of the circuit count.

## 5. Falsifiable next tests

1. Derive a geometrically selected P2 subspace or quotient, independently of the desired eigenvalues, and test whether it removes level 1 while retaining the \(4:6\) ratio.
2. Assemble a covariance/transport bilinear form from actual panel-frame or mechanical hinge transport. A point-joint shortest-ray convention is not automatically a physical hinge law.
3. Prove mass self-adjointness, positivity (if claimed), sheet-swap covariance and refinement behaviour for that form.
4. Refine source/receiver quadrature, core radius and Gray-path sampling independently in the nine-current circuit.
5. Define a map from the nine current coordinates to a representation/trace or measure entering Wyler's expression. Without that map the relation remains OPEN.

## 6. Reproduction

\`\`\`bash
python scripts/audit_vesica_p2_nine_loop_wyler_bridge.py
\`\`\`

The audit uses exact rational arithmetic for the P2 algebra and runs a reduced instance of the existing NumPy-based nine-current circuit model. It does not fit the P2 normalization to the target spectrum.
