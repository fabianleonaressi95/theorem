# Temporal interfaces, Lorentzian coframes, spinors, and the Q6 programme

**Date:** 2026-12-06  
**Status:** research note; continuum identities are standard, the Q6 construction is a proposal, and no new physical law or continuum limit is claimed.

## Abstract

This note specifies a mathematically controlled bridge between electromagnetic temporal interfaces, the wave covector, Lorentzian tetrads (vierbein), the spin representation of the Lorentz group, and a possible Q6 discretization. The central distinction is between (i) a time-dependent constitutive medium in a fixed spacetime metric and (ii) a genuinely dynamical or effective spacetime geometry. A rapid change of permittivity or permeability does not by itself establish a change of the spacetime metric.

The note records standard continuum identities, derives temporal jump conditions for an idealized instantaneous homogeneous constitutive quench, and formulates discrete Q6 questions as open problems. It is intended as a reproducible research specification, not as a claim that the proposed discrete model has already been implemented or physically validated.

## 1. Conventions and phase covector

Use coordinates
\[
x^\mu=(ct,x,y,z),\qquad
\eta_{ab}=\operatorname{diag}(-1,+1,+1,+1).
\]
For a monochromatic plane wave with phase
\[
S(x)=\mathbf{k}\cdot\mathbf{x}-\omega t,
\]
the covector is
\[
k_\mu=\partial_\mu S=
\left(-\frac{\omega}{c},k_x,k_y,k_z\right).
\]
The raised vector is \(k^\mu=g^{\mu\nu}k_\nu\). In vacuum the eikonal/null condition is
\[
g^{\mu\nu}k_\mu k_\nu=0,
\quad\text{equivalently}\quad
-\frac{\omega^2}{c^2}+|\mathbf{k}|^2=0.
\]
In a dispersive or time-varying material this vacuum null condition is generally not the material dispersion relation. One must instead use the constitutive law and its dispersion relation; an effective optical metric is available only under additional hypotheses (for example, suitable local, nondispersive constitutive structure).

## 2. Coframe and vierbein

Let \(e^a{}_{\mu}\) be an invertible coframe and \(e_a{}^{\mu}\) its inverse. The metric is
\[
g_{\mu\nu}=\eta_{ab}e^a{}_{\mu}e^b{}_{\nu}.
\]
The local Lorentz components of the phase covector are
\[
k_a=e_a{}^{\mu}k_\mu,
\qquad
k^a=\eta^{ab}k_b.
\]
The coordinate covector \(k_\mu\) and local components \(k_a\) are different component descriptions of the same covector. A local Lorentz transformation \(\Lambda^a{}_b(x)\) acts by
\[
e'^a{}_{\mu}=\Lambda^a{}_b e^b{}_{\mu},
\qquad
k'_a=(\Lambda^{-1})^b{}_a k_b
\]
when the coframe is transformed while the geometric covector is held fixed. Consequently
\[
\eta^{ab}k'_a k'_b=\eta^{ab}k_a k_b.
\]
This is the standard local Lorentz invariance of the norm, not a new theorem about temporal reflection.

The spin connection \(\omega^a{}_{b\mu}\) is additional connection data. In a torsion-free metric-compatible Levi-Civita construction it is determined by the coframe and its first derivatives. In a first-order/Cartan formulation it may instead be treated as an independent variable, with torsion
\[
T^a=de^a+\omega^a{}_b\wedge e^b
\]
and curvature
\[
R^a{}_b=d\omega^a{}_b+\omega^a{}_c\wedge\omega^c{}_b.
\]
The QLG programme's independent-connection convention must be preserved; setting torsion to zero is a separate constraint, not an automatic identity.

## 3. Spinorial and quaternionic representations

A Minkowski vector can be encoded as a Hermitian matrix
\[
X=x^0 I+x^i\sigma_i,
\]
where \(\sigma_i\) are Pauli matrices. With the stated signature convention,
\[
\det X=(x^0)^2-|\mathbf{x}|^2.
\]
For \(A\in SL(2,\mathbb C)\), the action
\[
X\mapsto AXA^\dagger
\]
preserves the determinant and gives the double-cover representation of the proper orthochronous Lorentz group. This is the appropriate spinorial statement.

Real unit quaternions represent spatial rotations and are isomorphic to \(SU(2)\), the double cover of \(SO(3)\). They do not alone represent all of \(Spin^+(3,1)\). The full Lorentz spin group is represented by \(SL(2,\mathbb C)\); biquaternionic descriptions are possible but require an explicit convention and should not be conflated with real quaternion multiplication. A discrete \(SU(2)\) link therefore represents a spatial spin connection or a chosen reduction, not automatically a general Lorentz connection.

## 4. Maxwell equations across an ideal temporal interface

Consider a homogeneous, isotropic, source-free medium with instantaneous constitutive relations
\[
\mathbf D(t)=\epsilon(t)\mathbf E(t),\qquad
\mathbf B(t)=\mu(t)\mathbf H(t),
\]
and Maxwell equations
\[
\nabla\times\mathbf E=-\partial_t\mathbf B,\qquad
\nabla\times\mathbf H=\partial_t\mathbf D,
\]
\[
\nabla\cdot\mathbf B=0,\qquad
\nabla\cdot\mathbf D=0.
\]
Assume that \(\epsilon,\mu\) have finite step discontinuities at \(t=t_0\), while the fields have finite one-sided limits and there are no delta-function impulsive sources. Integrating the curl equations over \((t_0-\delta,t_0+\delta)\) at fixed spatial point and taking \(\delta\to0\) gives
\[
\boxed{\mathbf B(t_0^+)=\mathbf B(t_0^-),\qquad
\mathbf D(t_0^+)=\mathbf D(t_0^-).}
\]
These are temporal jump conditions for this idealized constitutive quench. They do **not** imply continuity of \(\mathbf E\) or \(\mathbf H\), because \(\epsilon\) and \(\mu\) jump. If impulsive currents, magnetization dynamics, spatial inhomogeneity, nonlocal response, or a more detailed microscopic modulation is included, the jump conditions must be re-derived from that model.

For a spatial Fourier mode, spatial translation symmetry across a spatially uniform temporal quench preserves its Fourier wavevector label. Time-translation symmetry is broken, so frequency is not generally conserved. The post-quench solution contains positive- and negative-frequency branches. The negative-frequency branch is the temporal-reflection component in the Fourier description. Statements about a reversed energy-flow direction must be made using the post-quench dispersion relation and the chosen positive-energy convention; do not infer them from a sign in the exponential alone.

For a nondispersive isotropic medium after the quench, the magnitude of the dispersion frequency is
\[
\omega_2=\frac{c|\mathbf k|}{n_2},
\qquad n_2=\sqrt{\epsilon_2\mu_2/(\epsilon_0\mu_0)}.
\]
The temporal scattering amplitudes follow by matching the appropriate field variables (equivalently \(\mathbf B,\mathbf D\) in this idealization) and depend on the impedance as well as the refractive index. This note does not state universal amplitudes without fixing polarization, normalization, and constitutive assumptions.

## 5. What the tetrad does—and does not do—in the optical problem

The electromagnetic field strength is the two-form \(F_{\mu\nu}\). Its local components are
\[
F_{ab}=e_a{}^{\mu}e_b{}^{\nu}F_{\mu\nu}.
\]
A coframe can express local measurements and, when a metric/constitutive correspondence is justified, can encode an effective optical geometry. But a time-dependent scalar refractive index in a fixed laboratory medium is not automatically a time-dependent spacetime metric. Three models must be kept separate:

1. **Fixed spacetime, time-dependent constitutive tensor:** Maxwell's equations evolve on a fixed \(g_{\mu\nu}\), with \(\chi^{\mu\nu\rho\sigma}(t)\) changing in time.
2. **Effective optical geometry:** under restricted constitutive assumptions, ray propagation can be recast using an effective metric; this is a derived representation of optical propagation.
3. **Dynamical spacetime geometry:** \(g_{\mu\nu}\) itself is a gravitational field with its own field equations. This is not implied by an optical modulation experiment.

The first is the baseline model for temporal-reflection experiments.

## 6. Q6 discretization: proposed data and operators

The Q6 carrier has 64 vertices, 192 oriented edges, and 240 square faces in the standard cubical 2-skeleton used in this programme. A future Lorentzian/spinorial discretization should declare, rather than assume, the following data:

- a vertex coframe \(e_v\) mapping a declared four-dimensional internal Minkowski space to a local coordinate/cochain frame;
- an edge transport \(G_{vw}\) in a declared group (for example \(Spin^+(3,1)\), or an explicitly reduced \(SU(2)\));
- face holonomy \(H_f=\prod_{e\subset\partial f}G_e^{\pm1}\);
- a discrete phase field \(S_v\), with edge difference \((d_0S)_e=S_w-S_v\);
- a declared discrete constitutive operator and a discrete Maxwell complex with its domain, codomain, inner products, and boundary conventions;
- a temporal update/quench rule acting on constitutive data, together with a discrete analogue of the temporal jump conditions.

The coframe and connection remain independent inputs unless a specific compatibility equation is imposed. A candidate discrete torsion observable may be built from a covariantly transported coframe closure defect, but it must be distinguished from face curvature/holonomy.

### 6.1 Candidate local wave covector

Given vertex phase values and edge transport, one may define a local edge phase increment and transport it to a chosen base frame. A four-component wave covector cannot be recovered from a scalar graph difference alone: a map from the graph/cochain data to a four-dimensional coframe is additional structure and must be specified. This is an explicit obstruction to claiming that the 64 vertices alone encode a Lorentzian spacetime.

### 6.2 Candidate face holonomy and temporal quench

For a face with oriented boundary, define
\[
H_f=G_{e_4}^{\varepsilon_4}G_{e_3}^{\varepsilon_3}
G_{e_2}^{\varepsilon_2}G_{e_1}^{\varepsilon_1}.
\]
A temporal quench changes constitutive data or link data according to a declared update map. If it changes the connection, gauge covariance and the comparison of pre/post-quench frames must be built into the update. A face product is not a temporal reflection coefficient; it measures holonomy.

## 7. Propositions and proof status

### Proposition 1 — Local Lorentz invariance of the coframe wave-covector norm

Let \(e^a{}_{\mu}\) be an invertible coframe, \(k_\mu\) a covector, and \(k_a=e_a{}^{\mu}k_\mu\). Under a local Lorentz change of coframe with the geometric covector fixed, the local components transform in the inverse representation and
\[
\eta^{ab}k'_ak'_b=\eta^{ab}k_ak_b.
\]

**Proof.** The Lorentz transformation satisfies \(\Lambda^T\eta\Lambda=\eta\). Substituting \(k' = \Lambda^{-T}k\) (with index placement fixed by the covector representation) into the quadratic form gives the original norm. This is the defining invariance of the Lorentz group. **Status: PROVED; standard identity.**

### Proposition 2 — Temporal continuity of \(\mathbf B\) and \(\mathbf D\) for an ideal constitutive step

Under the assumptions in Section 4, \(\mathbf B\) and \(\mathbf D\) are continuous across \(t_0\).

**Proof.** Integrate Faraday's law over a vanishing time interval. The spatial curl of a bounded field has a vanishing integral, so the jump of \(\mathbf B\) is zero. Integrating the Ampère-Maxwell law gives the same conclusion for \(\mathbf D\). The no-impulse assumption excludes delta-supported source terms. **Status: PROVED; conditional on the stated regularity and source assumptions.**

### Proposition 3 — Spatial Fourier-label conservation at a spatially uniform quench

If the constitutive coefficients depend on time only, the linear Maxwell evolution is translation invariant in space. Therefore distinct spatial Fourier modes do not couple, and each spatial Fourier label \(\mathbf k\) evolves independently through the quench.

**Proof.** Fourier transformation in space turns spatial derivatives into multiplication by \(i\mathbf k\), while the time-dependent coefficients remain scalar functions of time. The resulting mode equations are block diagonal in \(\mathbf k\). **Status: PROVED; standard consequence of spatial translation invariance.**

### Open Problem Q6-TI-1 — Gauge-covariant Lorentzian coframe/connection discretization

Specify a discrete coframe, an independent Lorentz or reduced spin connection, a gauge-covariant phase derivative, and face holonomies on Q6. Prove covariance under vertex-local frame transformations and establish a nontrivial refinement map. **Status: OPEN.**

### Open Problem Q6-TI-2 — Discrete temporal Maxwell jump theorem

Construct a discrete Maxwell complex and constitutive operator for which the pre/post-quench update has a well-defined conservation law and a convergent temporal-scattering map. Prove the discrete jump conditions and compare them with the continuum result. **Status: OPEN.**

### Open Problem Q6-TI-3 — Optical metric criterion

Characterize the constitutive tensors for which the temporal optical response can be represented by an effective Lorentzian metric and determine whether the proposed Q6 data approximate that metric under refinement. **Status: OPEN.**

## 8. Verification plan

No numerical result is claimed in this note. The following tests are required before any computational status is assigned:

1. **Lorentz algebra:** generate admissible \(\Lambda\) or \(SL(2,\mathbb C)\) elements and verify \(\Lambda^T\eta\Lambda=\eta\), determinant preservation, and consistency of vector/spinor actions.
2. **Coframe identities:** verify \(g=e^T\eta e\), inverse-coframe relations, and equality of coordinate/local norms for random nonsingular coframes and covectors.
3. **Temporal jump:** solve a one-dimensional polarization-reduced Maxwell system with a step in \(\epsilon,\mu\); verify convergence of \(\mathbf B,\mathbf D\) jumps to zero as the time-step is refined, and compare measured branch amplitudes with the analytic matching solution.
4. **Gauge covariance on Q6:** transform vertex coframes and edge links by independent local frame changes; verify covariant transformation of edge data and conjugation of face holonomies.
5. **Complex compatibility:** verify the declared discrete differential satisfies \(D_1D_0=0\), and document inner products and adjoints before defining a discrete wave operator.
6. **Refinement:** define a nested family and measure convergence of holonomies and temporal scattering observables. A single finite Q6 graph cannot establish a continuum limit.

## 9. Explicit non-claims

This note does not claim:
- that the temporal-reflection experiment reverses physical time or permits backward time travel;
- that a refractive-index quench changes the spacetime metric;
- that real quaternions alone represent the full Lorentz spin group;
- that a generic Q6 scalar graph gradient is a four-dimensional wave covector;
- that the Q6 discretization, temporal-scattering solver, or refinement limit has already been implemented;
- a new theorem of confinement, spin-glass criticality, or quantum gravity.

## 10. Relation to existing repository work

This note must be read alongside:
- `docs/RGS_COFRAME_SPIN_CONNECTION_RECOVERED_IMPLEMENTATIONS_2026-11-27.md`, which records the existing RGS coframe and analytic spin-connection implementations and their unresolved continuum/Q6 identifications;
- `research/Q6_MULTIFRACTAL_LOG_ANISOTROPIC_TRIPLETS_CARTAN_TORSION.md`, which keeps discrete coframe closure defects separate from face curvature;
- the Q6 cubical Hodge and Maxwell records, which define the finite cochain complex but do not by themselves define a Lorentzian spacetime or a temporal-scattering update.

The next implementation step is a small, convention-fixed continuum Maxwell temporal-quench reference solver, followed by a separately specified Q6 gauge-covariant analogue. Do not merge the two models until a commuting comparison diagram is proved or numerically tested.


## 11. Implemented continuum reference solver (2026-12-06)

The branch now contains `src/temporal_maxwell_interface.py`, with tests in `tests/test_temporal_maxwell_interface.py` and workflow `.github/workflows/temporal-maxwell-interface.yml`. The module implements the analytic single-mode temporal scattering map for a 1D polarization-reduced wave in a homogeneous isotropic medium with positive finite \(\epsilon_i,\mu_i\). It evaluates the two post-quench branches and reports residuals in the matched \(\mathbf D\) and \(\mathbf B\) fields.

For incident electric amplitude \(E_0\) at the interface, the implementation uses
\[
A+B=\frac{\epsilon_1}{\epsilon_2}E_0,\qquad
A-B=\sqrt{\frac{\epsilon_1\mu_1}{\epsilon_2\mu_2}}E_0,
\]
so
\[
A=\frac{E_0}{2}\left(\frac{\epsilon_1}{\epsilon_2}+\sqrt{\frac{\epsilon_1\mu_1}{\epsilon_2\mu_2}}\right),\quad
B=\frac{E_0}{2}\left(\frac{\epsilon_1}{\epsilon_2}-\sqrt{\frac{\epsilon_1\mu_1}{\epsilon_2\mu_2}}\right).
\]
Here \(A\) and \(B\) are the positive- and negative-frequency temporal branches in the stated Fourier convention. The code is an analytic matching/reference solver, not a finite-difference time-domain integrator and not a model of the detailed femtosecond material response in the Technion experiment.

The tests cover no-quench recovery, \(\mathbf D\)/\(\mathbf B\) continuity for permittivity and permeability quenches, interface reconstruction, propagation-direction sign, and invalid inputs. A GitHub Actions workflow was added. **Execution status:** workflow has been configured; passing CI is not claimed until GitHub reports a completed successful run.


## 12. Finite Q6 constitutive jump map

A first finite-cochain analogue is now implemented in `src/q6_temporal_maxwell_interface.py`, with tests in `tests/test_q6_temporal_maxwell_interface.py` and workflow `.github/workflows/q6-temporal-maxwell-interface.yml`. It uses the repository's existing cubical Q6 complex \(C^0\cong\mathbb R^{64}\), \(C^1\cong\mathbb R^{192}\), \(C^2\cong\mathbb R^{240}\), with \(D_0:C^0\to C^1\) and \(D_1:C^1\to C^2\), and checks \(D_1D_0=0\).

The cochain-level constitutive data are positive-definite operators \(M_\epsilon:C^1\to C^1\) and \(M_\mu:C^2\to C^2\). For pre-interface cochains \(E_-,H_-\), define \(D_-=M_{\epsilon,-}E_-\) and \(B_-=M_{\mu,-}H_-\). The ideal temporal update holds \(D,B\) fixed and solves
\[
E_+=M_{\epsilon,+}^{-1}D_-,\qquad
H_+=M_{\mu,+}^{-1}B_-.
\]
The tests cover scalar and anisotropic SPD constitutive operators, no-quench recovery, input validation, and numerical preservation of the matched cochains.

**Important limitation:** this is a finite-dimensional constitutive jump map, not a complete Q6 Maxwell time evolution, not a temporal-scattering solver on Q6, and not yet a gauge-covariant Lorentzian/spinorial discretization. In particular, it does not define vertex tetrads or \(Spin^+(3,1)\) edge transports. Those remain open. No continuum limit is claimed.
