# Aquarius A6–A8 with Ohm and Kirchhoff on the Q6 cubical complex

**Date:** 2026-12-04  
**Status:** exact incidence identities; finite resistor-network equations and numerical regression; physical Aquarius force interpretation remains model-dependent.  
**Predecessor:** [PR #701](https://github.com/fabianleonaressi95/theorem/pull/701), merged. That PR already audited A6 exact-gradient circulation, A7's cubical Whitney wedge, and the Kirchhoff divergence-free face-current sector of A8. This note extends it with explicit Ohm branch laws, KCL, KVL, nodal analysis and power balance; it does not duplicate or replace #701.

## 1. Incidence conventions

Use the cubical six-cube with 64 vertices, 192 oriented edges and 240 oriented square faces. Let
\[
D_0\in\mathbb Z^{192\times64},\qquad
D_1\in\mathbb Z^{240\times192},\qquad D_1D_0=0.
\]
The boundary operators are \(B_1=D_0^T\) and \(B_2=D_1^T\), so \(B_1B_2=0\).

For an oriented edge-current vector \(i\in\mathbb R^{192}\), define the signed nodal balance
\[
b=B_1i=D_0^Ti.
\]
Here \(b_v\) is the net current entering vertex \(v\) under the chosen edge orientation. Kirchhoff's current law (KCL) is \(D_0^Ti=b_{\rm ext}\); for a source-free interior network, \(D_0^Ti=0\). A face-generated current \(i=D_1^T\psi=B_2\psi\) is automatically divergence-free because \(D_0^TD_1^T=(D_1D_0)^T=0\). This is the exact discrete circulation sector already present in #701. Moreover, for this particular cubical Q6 complex, the previously certified exact ranks are rank(D0)=63 and rank(D1)=129 (#813). Hence dim ker(D0.T)=192-63=129=rank(D1.T); together with D0.T D1.T=0, this proves ker(D0.T)=im(D1.T) over the reals. Thus every divergence-free 1-current on this finite Q6 complex is a face boundary; there is no residual harmonic 1-current because beta_1=0. This converse is specific to Q6 and should not be generalized to an arbitrary graph or cell complex.

## 2. Ohm's law as an edge constitutive relation

Assign a strictly positive resistance \(r_e>0\) to each oriented edge and let
\[
R=\operatorname{diag}(r_e),\qquad G=R^{-1}.
\]
For a passive resistor network, the oriented branch voltage is
\[
v=Ri.
\]
This is Ohm's law edge by edge. If an oriented electromotive source \(\mathcal E\) is present, one convenient sign convention is
\[
v=Ri-\mathcal E.
\]
The sign of \(\mathcal E\) is fixed by the chosen edge orientation; reversing an edge reverses its current, voltage and source components together.

For a source-free electrostatic network, a node potential \(\varphi\) induces the edge voltage
\[
v=D_0\varphi.
\]
Combining with Ohm gives
\[
i=R^{-1}D_0\varphi,
\qquad
D_0^TR^{-1}D_0\varphi=b_{\rm ext}.
\]
The matrix
\[
L_R=D_0^TR^{-1}D_0
\]
is the weighted graph Laplacian. For a connected graph and positive resistances, its kernel is exactly the constant potentials; a solution exists precisely when \(\sum_v(b_{\rm ext})_v=0\), and is unique after fixing one reference potential (or imposing zero mean).

## 3. Kirchhoff's voltage law and Faraday's correction

In a cell complex, the oriented sum of edge voltages around every square is
\[
D_1v=0
\]
for a static, source-free, zero-flux circuit. With a time-dependent magnetic flux 2-cochain \(\Phi\), the correct law is the discrete Faraday form
\[
D_1v=-\partial_t\Phi.
\]
Thus KVL is not an independent arbitrary rule added to incidence: it is the zero-flux/static special case of the face-circulation equation. In a network with impressed edge sources, use \(v=Ri-\mathcal E\) and impose the appropriate loop equation on that total branch voltage. Do not set \(D_1Ri=0\) when a nonzero source or changing magnetic flux is present.

For the source-free Ohmic solution above,
\[
D_1v=D_1D_0\varphi=0
\]
holds exactly by the chain-complex identity. The same identity is the discrete analogue of “the circulation of a gradient around a contractible face is zero.”

## 4. Joule dissipation and network energy identity

For \(R>0\), the dissipated power is
\[
P_J=i^TRi=\sum_e r_e i_e^2\geq0.
\]
Using KCL and \(v=D_0\varphi=Ri\),
\[
P_J=i^TD_0\varphi
=\varphi^TD_0^Ti
=\varphi^Tb_{\rm ext}.
\]
This is the finite network power balance: source power equals Joule dissipation under the stated sign convention. It is also the Euler–Lagrange condition for minimizing
\[
\mathcal P(i)=\tfrac12 i^TRi
\]
over currents satisfying \(D_0^Ti=b_{\rm ext}\). Strict positivity of \(R\) gives a unique minimizing current, although the potential is defined only up to an additive constant.

## 5. Relation to Aquarius A6–A8

The earlier merged Aquarius bridge #701 established the following finite statements:

- **A6 (Kelvin-force analogue):** for constant susceptibility, the force-like 1-cochain is an exact gradient, so its circulation on each square vanishes by \(D_1D_0=0\). The identification of the scalar potential with \(|B|^2\) is still a modelling choice.
- **A7 (variable susceptibility):** the discrete cubical Whitney wedge \(d\chi\wedge_Wd\phi\) reproduces the affine Jacobian on every coordinate square. In the continuum 3D interpretation, the corresponding expression is proportional to \(\nabla\chi_m\times\nabla\phi\). On Q6 it remains a 2-cochain until a metric and a 3D projection are specified.
- **A8 (Lorentz sector):** #701 proved the Kirchhoff conservation statement for face-generated currents, not the full Lorentz force. A discrete \(j\times B\) still requires a metric/Hodge star or compatible cross product, field placement, units and an energy balance.

The Aquarius field
\[
f_L=B_0j_e(u,z)(y,-x,0)
\]
has zero divergence when \(j_e\) depends only on \((u,z)\), and is tangent to radial level sets in the \((x,y)\)-plane:
\[
\nabla\cdot f_L=0,\qquad
(x,y,0)\cdot f_L=0.
\]
These are continuum identities for that specific ansatz. They do not follow from KCL alone and should be tested separately from the graph-incidence statement.

## 6. What this says about rotating magnetic fields

A rotating magnetic field changes the loop equation through Faraday induction:
\[
D_1v=-\partial_t\Phi.
\]
For a three-phase Ferraris field, the rotating space vector determines the time-dependent magnetic flux through a chosen circuit face; induced edge voltages then drive Ohmic currents, and KCL constrains their nodal balance. This gives a clean causal sequence:
\[
\text{phase currents}\to B(t)\to\Phi(t)
\to\text{induced }v(t)\to i(t)
\]
subject to the network's resistance/impedance and incidence equations.

For a time-harmonic AC network, the scalar resistance matrix must be replaced by the appropriate complex impedance operator (including inductive and mutual-inductive terms); a static resistor-only model cannot reproduce phase lag or magnetic energy storage. The existing rotating-field module supplies the balanced three-phase field. The present note supplies the finite circuit laws it can drive. The mapping from the Kathara 45°/90° geometric steps to an actual winding, flux surface or circuit remains conditional and requires calibration.

## 7. Exact and open claims

| Claim | Status |
|---|---|
| \(D_1D_0=0\), hence exact-gradient KVL | EXACT integer incidence identity |
| \(D_0^TD_1^T=0\), hence face-current KCL | EXACT integer incidence identity |
| Ohm law \(v=Ri\), \(R>0\) | Standard constitutive model, not derived from Q6 |
| Weighted nodal equation \(D_0^TR^{-1}D_0\varphi=b\) | EXACT consequence of Ohm + KCL |
| \(P_J=i^TRi=\varphi^Tb\) | EXACT for the source-free resistive solution and stated sign convention |
| KVL with changing flux \(D_1v=-\partial_t\Phi\) | Discrete Faraday model; physical flux/metric map still required |
| Aquarius A8 force from Q6 current | OPEN beyond conservation; requires discrete metric/cross product and calibration |
| Kathara geometry determines resistance, impedance or winding | OPEN; no such constitutive map has been derived |

The important correction is that **Kirchhoff conservation is not Ohm's law**: incidence supplies KCL/KVL constraints, while Ohm's law supplies the material/branch constitutive relation. A physical electromagnetic model needs both, plus Faraday induction when the magnetic field rotates. No derivation of a new force, torsion source, QED or continuum limit is claimed.


## 8. AC impedance and mutual inductance

The resistor-only circuit layer is extended in [AQUARIUS_Q6_AC_IMPEDANCE_MUTUAL_INDUCTANCE_2026-12-04.md](AQUARIUS_Q6_AC_IMPEDANCE_MUTUAL_INDUCTANCE_2026-12-04.md). It uses the reciprocal RL edge operator \(Z_e=R+i\omega L\), reduces it to selected Q6 face-boundary loops, imposes the Faraday emf \(-i\omega\widehat\Phi\), and checks KCL, KVL, reciprocity and average Joule power. The fluxes and constitutive matrices are explicit external inputs: no physical winding, permeability, capacitance or Kathara-derived inductance is claimed.
