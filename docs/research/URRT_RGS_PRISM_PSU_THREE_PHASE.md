# URRT–RGS–PRISM–PSU: three-phase mathematical programme

**Date:** 2026-12-10  
**Status convention:** PROVED / EXACT_CERTIFICATE / NUMERIC / CONDITIONAL / OPEN  
**Scope:** research comparison; not a claim that URRT and RGS–PRISM–PSU are equivalent.

## Executive summary

This note separates (I) the formal comparison of Emerson F. Dowell's Universal Resonance & Recursion Theory (URRT), (II) a reproducible finite Q6 experiment, and (III) a geometric two-sector PSU–Anti-Twin extension. The model used in the experiment is an explicit *candidate discretization* of the cubic–quintic complex Klein–Gordon equation previously supplied by the RGS–PRISM–PSU author. It is not asserted to be Dowell's own discrete URRT model.

The three phases are now specified sufficiently to be independently tested. The code is in `scripts/audit_q6_urrt_recursion.py`; regression tests are in `tests/test_q6_urrt_recursion.py`.

## I. Formal URRT/RGS comparison

### I.1 Continuum field model supplied for comparison

Take a complex scalar field
[
\Psi=Ae^{i\theta},\qquad A\geq0,
]
satisfying the stated cubic–quintic equation
[
\Box\Psi-m^2\Psi+\alpha|\Psi|^2\Psi-\beta|\Psi|^4\Psi=0.
\tag{1}
]
The sign convention for \(\Box\) and the metric signature must be fixed in any physical application. With the convention used in (1), substitution gives the real and imaginary parts
[
\Box A-A\,\nabla_\mu\theta\nabla^\mu\theta
-m^2A+\alpha A^3-\beta A^5=0,
\tag{2}
]
[
2\nabla_\mu A\nabla^\mu\theta+A\Box\theta=0,
\quad\text{equivalently}\quad
\nabla_\mu(A^2\nabla^\mu\theta)=0.
\tag{3}
]
Equation (3) is the phase-current conservation equation associated with the global U(1) symmetry, subject to the usual regularity and boundary assumptions. It is not a separate empirical law.

### I.2 Candidate dictionary (not an identification)

| URRT term | Geometric candidate | Mathematical status |
|---|---|---|
| amplitude \(A\) | modulus of a complex section / scalar field | definition once field bundle is fixed |
| phase \(\theta\) | U(1) fibre coordinate or local phase | requires gauge interpretation |
| coherence \(C\) | phase-order functional, e.g. \(C=|N^{-1}\sum_j e^{i\theta_j}|\) | operational choice, not yet canonical |
| recursive evolution | map \(\mathcal R\) on field-state space | must be supplied explicitly |
| one field | one section over a specified base space | modelling hypothesis |
| curvature / torsion | curvature of a connection / torsion of a coframe connection | RGS geometric data; not implied by (1) |

A central distinction: a complex scalar field with U(1) symmetry does not by itself define a spacetime connection, a tetrad, torsion, or a gravitational field. Those require additional variables and an action.

### I.3 What is and is not established

- **PROVED (conditional algebra):** the polar decomposition of (1) yields (2)–(3), wherever \(A>0\) and the field is sufficiently regular.
- **OPEN:** whether Dowell's full URRT specifies the same equation (1), its parameters, action, field domain, and boundary conditions. The equation is included here because it was supplied in the prior RGS–PRISM–PSU discussion; it must not be silently attributed to Dowell without his confirmation.
- **OPEN:** a canonical definition of the URRT coherence variable and recursive operator.
- **OPEN:** derivation of QFT, the Einstein equations, particle masses, or a new experimentally testable prediction from URRT.

## II. Exact Q6 certificate and nonlinear recursion experiment

### II.1 Combinatorial complex

Use the 2-skeleton of the six-dimensional cube. Its vertices are bit strings \(v\in\{0,1\}^6\), with an edge between strings differing in one bit and a square for every pair of bit directions and every choice of the other four bits. Thus
[
(f_0,f_1,f_2)=(64,192,240).
]
Orient every edge in the direction \(0\to1\). Orient each square by the ordered coordinate pair \(i<j\). Let
[
D_0:C_0\to C_1,\qquad D_1:C_1\to C_2
]
be the resulting boundary/coboundary incidence matrices in the row convention used by the script. The exact integer certificate is
[
\boxed{D_1D_0=0}.
]
The script also reports numerical ranks \(\operatorname{rank}D_0=63\) and \(\operatorname{rank}D_1=129\). The chain identity is exact integer arithmetic; floating-point rank reporting is diagnostic only.

### II.2 Explicit candidate discrete field equation

On the 1-skeleton, let \(A_6\) be the 64-by-64 adjacency matrix of the six-cube and
[
L_6=6I-A_6.
]
For a complex field \(\psi(t)\in\mathbb C^{64}\), define the finite-dimensional model
[
\ddot\psi+\kappa L_6\psi+m^2\psi
-\alpha|\psi|^2\psi+\beta|\psi|^4\psi=0,
\tag{4}
]
where powers and absolute values are componentwise. This is a graph-Laplacian discretization of the spatial part of (1), with a chosen Euclidean-time evolution. It is a model, not a derivation of Lorentzian continuum physics.

The corresponding conserved Hamiltonian is
[
H=\frac12\|\dot\psi\|^2
+\frac{\kappa}{2}\psi^*L_6\psi
+\frac{m^2}{2}\|\psi\|^2
-\frac{\alpha}{4}\sum_v|\psi_v|^4
+\frac{\beta}{6}\sum_v|\psi_v|^6.
\tag{5}
]
Global phase invariance gives the charge
[
Q=\operatorname{Im}\sum_v\overline{\psi_v}\dot\psi_v.
\tag{6}
]
The numerical integrator is velocity Verlet. It defines a discrete recursive state map
\((\psi_n,\pi_n)\mapsto(\psi_{n+1},\pi_{n+1})\). For finite step size it approximately preserves (5), while (6) is preserved to roundoff in this implementation.

For diagnostic purposes only, define
[
C_n=\left|\frac1{64}\sum_v
\frac{\psi_{n,v}}{|\psi_{n,v}|}\right|,
\]
with zero entries omitted by a small denominator regularizer. This phase-order parameter is **not** a conserved quantity. The reproducible run shows that it changes, while energy and U(1) charge remain controlled.

### II.3 Deterministic reference run

Parameters: \(\kappa=0.2\), \(m^2=1\), \(\alpha=0.2\), \(\beta=0.02\), \(\Delta t=0.01\), 1000 steps, seed 20261210, initial complex Gaussian field and velocity scaled by 0.08 and 0.03.

Reference output from the development run:

| Quantity | Initial | Final |
|---|---:|---:|
| Hamiltonian | 1.0671543213690038 | 1.067126853206568 |
| relative Hamiltonian drift | — | \(2.574\times10^{-5}\) |
| U(1) charge | 0.018586503445675615 | 0.01858650344567553 |
| absolute charge drift | — | \(8.67\times10^{-17}\) |
| phase coherence | 0.1061461380 | 0.1797878675 |

Interpretation: **NUMERIC**, not an exact conservation proof for the time-discrete integrator. The continuous ODE conserves (5) and (6); Verlet gives the displayed finite-step diagnostic. Coherence is demonstrably not conserved in this run.

### II.4 Reproduction

```bash
python scripts/audit_q6_urrt_recursion.py
python -m pytest -q tests/test_q6_urrt_recursion.py
```

Requirements: Python 3.10+ and NumPy.

## III. Geometric and PSU–Anti-Twin extension

### III.1 Bundle-level formulation

A geometrically meaningful extension should treat \(\Psi\) as a section of a complex line bundle over a spacetime or spatial base \(M\), with a U(1) connection \(a\):
[
D\Psi=(d-ia)\Psi,\qquad F=da.
]
The phase derivative then appears through the gauge-covariant combination \(d\theta-a\). A tetrad/coframe \(e^a\), a Lorentz connection \(\omega^a{}_b\), torsion
[
T^a=de^a+\omega^a{}_b\wedge e^b
]
and curvature
[
R^a{}_b=d\omega^a{}_b+\omega^a{}_c\wedge\omega^c{}_b
]
are additional geometric fields. They are not consequences of the scalar equation alone.

### III.2 Two-sector PSU–Anti-Twin ansatz

Retain the proposed two-sector metric notation
[
g_+=g_c+g_r,\qquad g_-=g_c-g_r,
]
with the throat at \(\ell=0\), and the proposed field pair
\(\Psi_+,\Psi_-\). Define the exchange involution
[
\mathcal S(\Psi_+,\Psi_-)=(\Psi_-,\Psi_+),
\qquad \mathcal S^2=I.
]
A recursive map \(\mathcal R\) is exchange-compatible precisely when
[
[\mathcal S,\mathcal R]=0.
\tag{7}
]
Equation (7) is a clean algebraic test, but no \(\mathcal R\) for the physical PSU geometry has yet been derived. It is therefore **OPEN**, not a result.

A possible starting action (to be varied and checked, not assumed as established) is
[
S=\sum_{\sigma=\pm}\int_{M_\sigma}
\left[-(D_\mu\Psi_\sigma)^*D^\mu\Psi_\sigma
-V(|\Psi_\sigma|)\right]\sqrt{|g_\sigma|}\,d^4x
+S_{\rm geom}+S_{\rm throat},
]
where \(V(A)=m^2A^2-\frac{\alpha}{2}A^4+\frac{\beta}{3}A^6\) in the normalization matching the scalar equation. The gravitational/teleparallel term, junction conditions at the throat, and cross-sector coupling must be specified before variation. No wormhole solution or stability claim follows from this ansatz.

### III.3 Relation to the existing Q6 Hodge–Whitney result

PR #846 established finite-level Hodge-energy pullback identities and a positive-semidefinite exact-energy excess, but also reported that the transported six-dimensional low-mode space is not approximately invariant in the tested windows. The follow-up symmetry audits explicitly prohibit treating a compressed commutant as a representation without invariance. Consequently:
- the Q6 incidence complex is a valid combinatorial test bed;
- the #846 excess and anisotropic triplets can be used as measured finite-level data;
- interpreting those triplets as PSU polarization, shear, or spacetime degrees of freedom remains **OPEN**;
- the two rank-three sectors must not be identified with the five-dimensional space of trace-free symmetric tensors in three spatial dimensions without an explicit map and a kernel/cokernel analysis.

## Deliverables and next theorem targets

1. **Exact certificate:** \(D_1D_0=0\) for the oriented Q6 2-skeleton.
2. **Numerical experiment:** deterministic nonlinear complex-field recursion with energy, charge, and coherence diagnostics.
3. **Formal target A:** prove the continuum U(1) current identity from the chosen action and boundary assumptions.
4. **Formal target B:** construct a gauge-covariant discrete derivative and determine whether a discrete current is exactly conserved.
5. **Formal target C:** define the PSU–Anti-Twin recursive map and test (7), then derive throat junction conditions from a specified action.

No particle spectrum, Einstein limit, continuum convergence, physical PSU dynamics, or URRT/RGS equivalence is claimed by this increment.


## IV. Gauge-covariant Q6 derivative and discrete continuity theorem

### IV.1 Link variables and covariant incidence

Orient each Q6 edge e=(u,v) by the canonical 0-to-1 coordinate orientation and assign a U(1) link variable
[
U_{uv}=e^{ia_{uv}}.
]
Define the covariant incidence operator
[
(B_Upsi)_{uv}=psi_v-U_{uv}psi_u,
qquad L_U=B_U^dagger B_U.
	ag{8}
]
For a vertex gauge transformation (g_v=e^{ichi_v}), transform
[
psi'_v=g_vpsi_v,qquad
U'_{uv}=g_vU_{uv}overline{g_u}.
	ag{9}
]
Then (B_{U'}psi'=G B_Upsi) on edge space, and
[
L_{U'}=G L_U G^dagger.
	ag{10}
]
Thus (8) is gauge-covariant, while (L_U) is Hermitian and positive semidefinite. The implementation uses complex floating-point link variables, so (10) is tested to numerical tolerance; the identities are algebraic.

### IV.2 Gauge-invariant edge current and local continuity

For the evolution
[
ddotpsi+kappa L_Upsi
+m^2psi-alpha|psi|^2psi+eta|psi|^4psi=0,
	ag{11}
]
with fixed time-independent links, define the vertex charge density
[
q_v=operatorname{Im}(overline{psi_v}dotpsi_v)
]
and the oriented edge current
[
J_{u	o v}=kappaoperatorname{Im}
(overline{psi_v}U_{uv}psi_u).
	ag{12}
]
Let (operatorname{div}J) use the convention that an oriented edge contributes (+J) at its tail and (-J) at its head. Direct expansion of (B_U^dagger B_U) gives
[
oxed{dot q+operatorname{div}J=0.}
	ag{13}
]
The onsite terms contribute no imaginary part because they are real multiples of (psi_v). The current (12) is gauge invariant under (9). Summing (13) over vertices cancels every edge contribution, giving conservation of total U(1) charge.

**PROVED:** (13) for the finite graph, fixed unitary links, and the stated differentiable dynamics. This is a finite-dimensional Noether/continuity identity, not a continuum-limit result.

### IV.3 Two-sector exchange theorem

Take two identical sectors with the same (L_U), coefficients, and reciprocal real coupling (mu):
[
ddotpsi_pm+kappa L_Upsi_pm
+m^2psi_pm-alpha|psi_pm|^2psi_pm
+eta|psi_pm|^4psi_pm
+mu(psi_pm-psi_mp)=0.
	ag{14}
]
Let (S(psi_+,psi_-)=(psi_-,psi_+)). Because both sector operators and parameters are identical and the coupling is symmetric, the vector field (F) satisfies
[
Fcirc S=Scirc F.
	ag{15}
]
The velocity-Verlet update built from this vector field also commutes with S, since each kick and drift is exchange-equivariant. Therefore the exchange commutator vanishes exactly as an algebraic identity for the defined discrete map (up to floating-point roundoff in its implementation).

The common global U(1) symmetry yields conservation of the *total* charge
[
Q_{mathrm{tot}}=sum_voperatorname{Im}
left(overline{psi_{+,v}}dotpsi_{+,v}
+overline{psi_{-,v}}dotpsi_{-,v}ight).
	ag{16}
]
The inter-sector coupling can transfer charge between sectors; separate sector charges are not generally conserved. The Verlet implementation preserves (16) to roundoff in the deterministic regression run.

**PROVED:** exchange equivariance and continuous total-charge conservation for (14), assuming identical sector data and real symmetric coupling.  
**NUMERIC:** the finite-step implementation's charge drift and exchange test.

### IV.4 Scope and physical limitation

The link field (U_{uv}) is an external, time-independent lattice connection in this experiment. No gauge-field equation, plaquette dynamics, gravitational tetrad equation, teleparallel field equation, or throat junction condition is derived here. To couple the PSU–Anti-Twin geometry dynamically, the links and metric/coframe variables must be included in a specified action and varied together. The two sectors must also be assigned matching gauge data, or an explicit exchange map between their gauge bundles.

### IV.5 Reproduction

The audit script now includes gauge-covariant incidence, the Hermitian graph Laplacian, the gauge-invariant edge current, its vertex divergence, and a symmetric two-sector Verlet map. Regression tests cover (10), positive semidefiniteness, (13), exchange equivariance, and total-charge preservation.


## V. Dynamical compact U(1) field on Q6

### V.1 Curvature, Wilson plaquettes, and the cubical Bianchi identity

Assign a real link phase (a_e) to each of the 192 oriented edges. With the already fixed face-edge incidence matrix (D_1), define
[
F=D_1ainmathbb R^{240},qquad W_f=exp(iF_f).
]
The Wilson magnetic energy is
[
E_{m W}(a)=eta_gsum_{f=1}^{240}(1-cos F_f),
qquad eta_ggeq0.
]
Under a residual (time-independent) vertex gauge transformation,
[
a'=a+D_0chi,
]
one has (F'=D_1a'=F), exactly, because (D_1D_0=0). Thus every plaquette holonomy is gauge invariant.

The 160 oriented 3-cubes define (D_2:C_2	o C_3). Their boundary orientations are induced by the ordered coordinate triples (i<j<k). The second exact chain identity is
[
oxed{D_2D_1=0}.
]
It is the discrete cubical Bianchi identity: the oriented sum of face curvatures around every elementary 3-cube vanishes for the real, unwrapped curvature (F=D_1a). For compact holonomies this implies the corresponding product of oriented plaquette holonomies around each cube is one.

### V.2 Matter and gauge Hamiltonian

Use one shared link field for the two exchanged sectors. For (sigmain{+,-}), let
[
(B_Upsi_sigma)_e=psi_{sigma,v}-e^{ia_e}psi_{sigma,u},
qquad L_U=B_U^dagger B_U.
]
In temporal gauge (A_0=0), consider the finite-dimensional Hamiltonian
[
egin{aligned}
H={}&sum_{sigma=pm}left[
rac12|pi_sigma|^2
+rac{kappa}{2}|B_Upsi_sigma|^2
+rac{m^2}{2}|psi_sigma|^2
-rac{alpha}{4}sum_v|psi_{sigma,v}|^4
+rac{eta}{6}sum_v|psi_{sigma,v}|^6
ight]\
&+rac{M}{2}|dot a|^2
+eta_gsum_f(1-cos F_f)
+rac{mu}{2}|psi_+-psi_-|^2,
end{aligned}
]
where (M>0), (eta_ggeq0), and (mu) is real. The code's energy routine reports the uncoupled matter-sector version; the force routine includes the reciprocal coupling (mu). The coupling term must be included in any reported total-energy diagnostic when (mu
e0).

The link derivative of the magnetic energy is
[

abla_a E_{m W}=eta_gD_1^{T}sin(D_1a).
]
For each matter sector the link derivative of its covariant spatial energy is
[
(J_sigma)_e
=kappa,operatorname{Im}
left(overline{psi_{sigma,v}}e^{ia_e}psi_{sigma,u}ight).
]
Consequently the link equation in this temporal-gauge Hamiltonian model is
[
Mddot a
=-eta_gD_1^Tsin(D_1a)-J_+-J_-.
	ag{17}
]
The matter equations use (L_Upsi_sigma), the same onsite cubic–quintic potential as (14), and the reciprocal term (mu(psi_sigma-psi_{-sigma})). These equations follow from the displayed Hamiltonian with canonical kinetic terms.

**PROVED (finite-dimensional variational identity):** the Wilson and matter link gradients in (17), including their signs, are the derivatives of the stated energies.  
**EXACT_CERTIFICATE:** (D_2D_1=0) and (D_1D_0=0) in integer arithmetic.  
**NUMERIC:** the regression tests compare analytic link gradients with centered finite differences and test plaquette gauge invariance.

### V.3 PSU–Anti-Twin exchange

The involution exchanges (psi_+leftrightarrowpsi_-) and their momenta, leaving the shared (a,dot a) unchanged. Because the two sectors have identical coefficients and the coupling is reciprocal, the Hamiltonian and all three acceleration components are invariant/equivariant under this exchange. This is the discrete shared-connection realization of the two-sheet symmetry; it is not yet a geometric gluing theorem at a wormhole throat.

### V.4 Gauge-symmetry scope and open items

The dynamical link model is explicitly in temporal gauge. It has residual time-independent vertex gauge symmetry. A fully time-dependent lattice gauge theory requires a temporal potential (A_{0,v}), a covariant time derivative, an electric field (E_e=dot a_e-(A_{0,v}-A_{0,u})), and the associated Gauss constraint. Those variables and constraint are **OPEN** in this increment. Also **OPEN**: a coupled TEGR/Cartan gravitational action, PSU throat junction conditions, continuum convergence, and physical interpretation of the two sectors.

### V.5 Reproduction

```bash
python -m pytest -q tests/test_q6_urrt_recursion.py tests/test_q6_dynamic_u1_gauge.py
```

The implementation is in `scripts/q6_dynamic_u1_gauge.py`; exact and numerical regression tests are in `tests/test_q6_dynamic_u1_gauge.py`.
