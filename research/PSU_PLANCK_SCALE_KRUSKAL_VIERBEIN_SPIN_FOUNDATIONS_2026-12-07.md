# PSU at the Planck scale: Schwarzschild normalization, two-sheet geometry, vierbein and spin

**Date:** 7 December 2026  
**Status:** foundational model specification; exact dimensional identities and conditional geometric statements; PSU ontology, traversability, quantum dynamics and intrinsic-spin origin remain hypotheses/open.

## 1. Scope and epistemic convention

This note starts from the programme's defining postulate, rather than rescaling a macroscopic wormhole solution:

> **PSU postulate (working definition).** A Planck Spherical Unit is a hypothesized spherical gravitational unit whose characteristic length is of Planck order and whose gravitational radius is comparable to its characteristic radius.

The postulate is a model definition, not an experimentally established object. It does not by itself determine a unique mass, radius convention, metric, matter action, causal structure or quantum state. The Anti-Twin is the proposed second sector of the construction. The labels PSU and Anti-Twin are retained as model vocabulary; their physical realization remains open.

We distinguish:
- **Exact identity:** follows algebraically from the definitions/constants.
- **Conditional geometry:** follows if a stated metric/coordinate branch is chosen.
- **Model postulate:** defining assumption of PSU–Anti-Twin.
- **Open physical claim:** requires dynamics, quantum theory or empirical evidence.

## 2. Planck normalization and the factor of two

Use
\[
\ell_P=\sqrt{\frac{\hbar G}{c^3}},\qquad
m_P=\sqrt{\frac{\hbar c}{G}},\qquad
t_P=\frac{\ell_P}{c}.
\]
The Schwarzschild radius of a mass \(M\) is
\[
r_s(M)=\frac{2GM}{c^2}.
\]
Consequently,
\[
\boxed{r_s(m_P)=2\ell_P},\qquad
\boxed{r_s(m_P/2)=\ell_P}.
\]
These are exact dimensional identities under the conventional unreduced Planck mass definition.

There are therefore two clean normalizations:
- **Radius-normalized PSU:** set \(R_{\rm PSU}=\ell_P\) and impose \(r_s=R_{\rm PSU}\). Then \(M_{\rm PSU}=m_P/2\).
- **Mass-normalized PSU:** set \(M_{\rm PSU}=m_P\). Then \(r_s=2\ell_P\), and a characteristic radius of order \(\ell_P\) is still comparable to it.

The defining statement “comparable” does not choose between these conventions. No calculation below silently fixes that choice. A future canonical PSU specification must state whether its defining radius is the areal radius, proper radial scale, throat radius, or another invariantly defined length.

The Planck energy is \(E_P=m_Pc^2\). The compactness parameter is
\[
\mathcal C=\frac{2GM}{Rc^2}=\frac{r_s}{R}.
\]
The PSU postulate is the order-one compactness condition \(\mathcal C=O(1)\), not a claim that the classical Schwarzschild solution is valid at Planck curvature.

## 3. What Schwarzschild–Kruskal does and does not provide

For a spherical vacuum exterior,
\[
ds^2=-f(r)c^2dt^2+f(r)^{-1}dr^2+r^2d\Omega_2^2,\qquad
f(r)=1-\frac{r_s}{r}.
\]
The maximal analytic Kruskal extension contains two asymptotically flat exterior regions joined in the \(t=0\) Einstein–Rosen bridge. This is a useful exact classical template for a two-exterior topology.

However:
1. the bridge is not traversable in classical vacuum Schwarzschild;
2. the horizon is regular in Kruskal coordinates, but the \(r=0\) singularity remains;
3. a two-exterior extension does not by itself identify one exterior as PSU and the other as Anti-Twin;
4. no independent matter source, matching law or traversability mechanism follows from the coordinate extension;
5. the Planck-scale regime is precisely where a classical metric alone is not expected to settle quantum-gravitational dynamics.

Thus the valid implication is
\[
\text{Schwarzschild vacuum solution}
\Rightarrow
\text{Kruskal two-exterior analytic extension},
\]
not
\[
\text{Planck compactness}
\Rightarrow
\text{traversable PSU--Anti-Twin wormhole}.
\]

The PSU–Anti-Twin two-sheet geometry remains a model postulate to be derived from its action and boundary/matching data. The signed radial convention \(l<0\) (PSU), \(l>0\) (Anti-Twin), \(l=0\) (candidate throat) is retained as a chart convention, not a proof of a smooth solution.

## 4. First-order geometry: independent coframes and connections

On each sheet \(s\in\{-,+\}\), take an invertible coframe and an independent Lorentz connection:
\[
e_s^a=e_{s\mu}{}^a dx^\mu,\qquad
\omega_s{}^{ab}=-\omega_s{}^{ba}.
\]
With \(\eta_{ab}=\mathrm{diag}(-1,1,1,1)\),
\[
g^{(s)}_{\mu\nu}=\eta_{ab}e_{s\mu}{}^ae_{s\nu}{}^b.
\]
Define
\[
T_s^a=de_s^a+\omega_s{}^a{}_b\wedge e_s^b,
\qquad
R_s{}^{ab}=d\omega_s{}^{ab}
+\omega_s{}^a{}_c\wedge\omega_s{}^{cb}.
\]
The metric is derived from the coframe; the connection is not assumed to be Levi-Civita. This is essential if intrinsic spin is to source torsion.

For a torsion-free branch, the connection equation reduces to \(T_s^a=0\) under the usual invertibility and matter-spin assumptions, and \(\omega_s=\mathring\omega(e_s)\). In Einstein–Cartan theory with spinorial matter, variation with respect to \(\omega_s\) instead gives an algebraic relation between torsion and the spin current. Schematically,
\[
\epsilon_{abcd}\,e_s^c\wedge T_s^d
\propto \tau_{s,ab},
\]
where the proportionality depends on the normalization of the action and the definition of \(\tau\). This equation must be varied with the exact PSU matter action before any numerical torsion is asserted.

## 5. ZAMO/frame velocity is not intrinsic spin

For a stationary axisymmetric metric written locally as
\[
ds^2=-N^2dt^2+h_{ij}(dx^i+\beta^i dt)(dx^j+\beta^jdt),
\]
the unit normal to the spatial slices is
\[
n^\mu=\frac1N(1,-\beta^i).
\]
In an axisymmetric chart with shift \(\beta^\varphi=-\Omega\),
\[
u_{\rm ZAMO}=n
=\frac1N(\partial_t+\Omega\partial_\varphi).
\]
This is a timelike observer field (a quadrivelocity). It specifies a local frame and the observer's angular motion relative to the coordinates. It is not, by itself, a spin-\(\tfrac12\) degree of freedom.

A tetrad \(e_a{}^\mu\) adapted to this observer has \(e_0{}^\mu=u_{\rm ZAMO}^\mu\). Its spin connection records how the local Lorentz frame changes from point to point. In particular, derivatives of the shift/frame-dragging profile enter the connection coefficients. This gives a precise geometric bridge from rotational geometry to spin transport, but not yet a derivation of intrinsic spin.

## 6. Spin lift: \(SO(1,3)\), \(Spin(1,3)\), and Dirac fields

The coframe gauge group is locally \(SO^+(1,3)\). Spinors require its double cover:
\[
Spin^+(1,3)\simeq SL(2,\mathbb C).
\]
For a Dirac spinor,
\[
D\psi=d\psi+\frac14\omega_{ab}\gamma^{ab}\psi,
\qquad
\gamma^{ab}=\frac12[\gamma^a,\gamma^b].
\]
The spinorial covariant derivative is the lift of the Lorentz connection. A \(2\pi\) spatial rotation acts as \(-1\) on a spin-\(\tfrac12\) spinor while acting trivially on a vector/tetrad. This is the defining representation-theoretic distinction between vector rotation and spinor transformation.

A physical intrinsic-spin claim requires at least:
- a spinor or other field carrying a nontrivial representation of \(Spin(1,3)\);
- a matter action and its variation;
- the associated Lorentz/spin current;
- its coupling to the independent connection;
- a well-defined state/observable and quantization rule.

Frame dragging, Komar angular momentum and a nontrivial tetrad holonomy do not alone supply these ingredients.

## 7. Quaternionic relation and its limit

Unit quaternions \(q\in Sp(1)\simeq SU(2)\) act on imaginary quaternions \(x\in\mathbb R^3\) by
\[
x\mapsto qxq^{-1}.
\]
The map \(SU(2)\to SO(3)\) is a double cover with kernel \(\{+1,-1\}\). This is the spatial rotation subgroup relevant to Pauli spinors and the rest-frame spin representation.

But
\[
Spin^+(1,3)\simeq SL(2,\mathbb C),
\]
not \(Sp(1)\). Unit quaternions encode spatial rotations, not general Lorentz boosts. A full Lorentz-spin description needs \(SL(2,\mathbb C)\) (or an equivalent complex-biquaternion formalism with conventions stated explicitly). The quaternionic language is therefore a useful spatial substructure, not a replacement for the Lorentz spin group.

## 8. Two sheets: exchange, parity and spin are different operations

Keep distinct:
- sheet exchange \(\mathsf S_{\rm sh}\);
- spatial parity \(P\);
- time reversal \(T\);
- charge conjugation \(C\);
- reversal of the local axial coordinate;
- reversal of the orientation of a tetrad.

A map \(l\mapsto-l\) alone does not determine the action on spinors. One must specify its pullback on coframes, its action on the independent connections, the induced Lorentz transformation and the lift to \(Spin(1,3)\). For a sheet-exchange symmetry, the action and boundary terms must be invariant under the complete transformation. In the two-sheet Einstein–Cartan candidate action, exchange symmetry requires matching kinetic/cosmological parameters and a correspondingly symmetric interaction potential; it is not automatic.

The local spin current can be even or odd under sheet exchange depending on the field representation and the chosen lift. Therefore “Anti-Twin has opposite spin” is not a consequence of the name Anti-Twin or of the sign of a Komar charge. It must be derived from the transformation law and the state.

## 9. Candidate minimal spinorial PSU–Anti-Twin action

A minimal next model is a two-sheet first-order action
\[
S=\sum_{s=\pm}\left[
\frac{M_s^2}{4}\int\epsilon_{abcd}\,
e_s^a\wedge e_s^b\wedge R_s^{cd}
+S_{\rm D}[e_s,\omega_s,\psi_s]
\right]+S_{\rm int}[e_+,e_-].
\]
For a minimally coupled Dirac field, one may take
\[
S_{\rm D}=\frac{i}{2}\int *e_a\wedge
\left(\bar\psi\gamma^aD\psi
-\overline{D\psi}\gamma^a\psi\right)
-m_\psi\int *1\,\bar\psi\psi,
\]
with conventions for \(*e_a\), signature and factors fixed consistently. The spin current is defined by functional differentiation,
\[
\tau_{ab}:=\frac{\delta S_{\rm D}}{\delta\omega^{ab}}.
\]
Variation of \(\omega\) then yields the Einstein–Cartan torsion-spin relation. This is a candidate action, not yet the PSU action: the interaction, field content, boundary conditions and normalization must be recovered/selected from the source archive and tested.

A crucial consistency check is dimensional: if \(M_s^2=(8\pi G_s)^{-1}\), then \(M_s\) is a gravitational coupling scale; the matter field normalization and any interaction scale must be chosen so that the action is dimensionless in units \(\hbar=c=1\), or carry explicit SI units.

## 10. Throat and two-end matching obligations

At \(l=0\), do not impose a wormhole metric by analogy. Given the actual PSU action and coframe ansatz, compute:
1. induced coframe/metric on the matching hypersurface;
2. pullbacks of the two Lorentz connections;
3. torsion and curvature on both sides;
4. jump data and any distributional surface stress/spin current;
5. orientation and normal conventions;
6. geodesic/causal properties and regularity invariants.

For a smooth throat, the relevant fields and their derivatives must satisfy the appropriate matching conditions. If a jump is present, derive the corresponding shell equations rather than hiding it in a coordinate chart. A classical Schwarzschild–Kruskal bridge is a comparison geometry only.

## 11. Q6 gate

The Q6 carrier has exact finite combinatorics, but it is not automatically a 4D Lorentzian spin manifold. The PSU bridge must first produce:
- a continuum spin bundle and \(Spin(1,3)\) connection;
- a declared 4D refinement family;
- coframe/connection reconstruction maps;
- gauge-covariant discrete holonomy and spinor transport;
- consistency, stability and convergence estimates.

Only then may one test a map to the K'un-rooted \(T\times T\) carrier and its \(64=1+7+7+49\) decomposition. The 49 mixed states are retained as a structural sector; no physical \(Q_{49}\), spin multiplicity or coupling coefficient follows from the count alone.

## 12. Exact, conditional and open results

**Exact identities**
- \(r_s(m_P)=2\ell_P\), \(r_s(m_P/2)=\ell_P\).
- \(SU(2)\simeq Sp(1)\) double-covers \(SO(3)\).
- \(Spin^+(1,3)\simeq SL(2,\mathbb C)\).
- The spinorial connection is the lift \(D=d+\frac14\omega_{ab}\gamma^{ab}\).

**Conditional classical statements**
- Schwarzschild–Kruskal has two exterior regions and an Einstein–Rosen bridge, but the bridge is not traversable.
- In Einstein–Cartan theory, minimally coupled spin current sources algebraic torsion, subject to the stated action/conventions.

**PSU postulates**
- Planck-order spherical gravitational unit with order-one compactness.
- PSU and Anti-Twin as two proposed sectors, with a candidate matching surface at \(l=0\).

**Open**
- Canonical PSU mass/radius convention and invariant definition of its characteristic radius.
- Exact PSU metric/coframe and source action recovered from the original archive.
- Whether a traversable or nonsingular two-sheet geometry exists.
- Quantum-gravitational corrections at Planck curvature.
- A PSU spinor state and its intrinsic-spin observable.
- Nonzero torsion and its magnitude/profile.
- Sheet-exchange lift on spinors and whether the Anti-Twin state carries opposite spin.
- Continuum-to-Q6 spin-bundle map and any \(Q_{49}\) coupling.

## 13. Immediate falsifiable work programme

A concrete derivation sequence:
1. Recover the original PSU radius/mass definition and lock the factor-of-two convention.
2. Recover the original PSU coframe and action; compare, do not identify, it with P3.
3. Derive the independent-connection equations and the Dirac spin current from the chosen action.
4. Solve the spherically symmetric Planck-compactness background with regularity and boundary data; test whether the solution is Schwarzschild-like, horizon-bearing, regular, or requires nonclassical matter/corrections.
5. Construct the spin lift and calculate spinor holonomies on closed loops.
6. Derive the sheet-exchange action on coframes, connections and spinors; test action invariance and current parity.
7. Only after these steps, build the Q6 discretization and test convergence.

No step is considered physically complete from a kinematic tetrad audit alone.
