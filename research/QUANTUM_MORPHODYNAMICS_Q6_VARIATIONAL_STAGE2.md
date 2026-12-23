# Q6 quantum morphodynamics — variational and discrete-Madelung stage 2

**Date:** 2026-12-17  
**Parent:** PR #1481  
**Status:** mathematical derivation for an explicitly selected finite model; physical interpretation remains OPEN.

## 1. Change from stage 1

Stage 1 used an edge-coherence feedback closure stipulated directly as a toy constitutive law. Stage 2 replaces that arbitrary closure with a gradient flow derived from an explicitly stated energy functional. This is a mathematical improvement, but it does not prove that the selected energy is the correct physical energy for binocular optics, PSU, or any other target system.

## 2. Q6 with a unitary edge connection

Let (V=(\mathbb Z_2)^6), (|V|=64), and let (E) be the 192 oriented edges. For each oriented edge (e=(u,v)), assign a positive conductance (w_e=e^{x_e}) and a unitary link (U_e\in U(1)). Define

[
(D_A f)_e=U_e f_v-f_u,qquad
H(x,U)=\frac{1}{6}D_A^*\operatorname{diag}(e^x)D_A.
]

Then (H=H^*\succeq0). For a density matrix (ho\succeq0), (\operatorname{Tr}\rho=1), and a stiffness parameter (kappa>0), choose the explicit energy

[
\mathcal E(\rho,x;U)=
\operatorname{Tr}(\rho H(x,U))
+\frac{\kappa}{2}\sum_{e\in E}x_e^2.
]

The first term is the graph-covariant kinetic/Dirichlet energy; the second penalizes deviations of log-conductances from the reference geometry (x=0). The factor (1/6) is a normalization convention, not a measured physical scale.

## 3. Exact variational derivative

For (e=(u,v)), define

[
q_e(\rho,U)=\rho_{uu}+\rho_{vv}
-2\operatorname{Re}(\rho_{uv}\overline{U_e}).
]

For Hermitian positive (ho), (q_e\geq0). Since (w_e=e^{x_e}),

[
\frac{\partial\mathcal E}{\partial x_e}
=\frac{e^{x_e}}{6}q_e(\rho,U)+\kappa x_e.
]

This derivative is checked by central finite differences in the audit. Choose a dissipative gradient-flow law

[
\dot x_e=-\mu\frac{\partial\mathcal E}{\partial x_e},
\qquad \mu>0.
]

This is not an arbitrary coherence response: it is the negative gradient of the stated energy. It is also not a conservative Euler–Lagrange equation; it is a Rayleigh/gradient-flow closure. The choice of κ and μ and the physical justification of ℰ remain model assumptions.

## 4. Coupled unitary dynamics and energy balance

Let the state evolve by

[
i\dot\rho=[H(x,U),\rho].
]

For fixed time-independent (U), the coupled continuous equations give

[
\frac{d\mathcal E}{dt}
=\operatorname{Tr}(\dot\rho H)
+\sum_e\frac{\partial\mathcal E}{\partial x_e}\dot x_e.
]

The commutator term vanishes by cyclicity of trace:

[
\operatorname{Tr}(-i[H,\rho]H)=0.
]

Consequently,

[
\boxed{\frac{d\mathcal E}{dt}
=-\mu\sum_e\left|\frac{\partial\mathcal E}{\partial x_e}\right|^2
\leq0.}
]

This is an exact analytical identity for the chosen continuous model. It is not a statement about real physical systems until the energy and coupling are independently justified. A discrete numerical integrator only approximates this balance and must be subjected to timestep refinement.

## 5. Discrete Madelung representation

For a pure state with no zero-amplitude vertices, write

[
\psi_u=\sqrt{p_u}\,e^{iS_u/\hbar},
\qquad p_u>0.
]

For an edge (e=(u,v)), define the gauge-covariant phase difference through (\overline{\psi_u}U_e\psi_v). The probability current is

[
J_{u\to v}
=\frac{2w_e}{6\hbar}
\operatorname{Im}(\overline{\psi_u}U_e\psi_v).
]

With the ordinary oriented incidence matrix (D_0), the exact continuity equation is

[
\boxed{\dot p=D_0^\top J.}
]

The vertex phase rate is

[
\boxed{\dot S_u
=-\frac{\operatorname{Re}(\overline{\psi_u}(H\psi)_u)}{p_u}.}
]

These are exact algebraic rewritings of the finite graph Schrödinger equation (i\hbar\dot\psi=H\psi), wherever all (p_u>0). They are not an approximation to the continuum Madelung equations. At zero amplitudes, the phase is undefined and a separate treatment of nodes/vortices is required.

The audit checks both identities against the original Schrödinger vector field to numerical precision.

## 6. Gauge covariance and face curvature

Under a vertex gauge (g_u\in U(1)), transform

[
\psi'_u=g_u\psi_u,\qquad
U'_{uv}=g_uU_{uv}\overline{g_v}.
]

Then (H'\psi'=G(H\psi)); the covariant Hamiltonian and dynamics transform consistently. This is tested numerically.

For an oriented square face (a\to b\to c\to d\to a), define its holonomy

[
\Omega_f=U_{ab}U_{bc}U_{cd}U_{da}.
]

For the covariant vertex-to-edge derivative used here, the face covariant curl of a covariant gradient obeys

[
(D_1^A D_0^A f)_f=(\Omega_f-1)f_a.
]

Thus (D_1^A D_0^A=0) for flat connections, but not generally for nonzero face curvature. The script tests pure-gauge flat links and a deliberately fluxed link. This is a discrete curvature obstruction, **not yet a Weitzenböck decomposition**.

## 7. Weitzenböck status: OPEN, with a precise next construction

A Weitzenböck identity compares two independently defined second-order operators, typically a Hodge/Dirac Laplacian and a connection (Bochner) Laplacian, with a curvature endomorphism as their difference. On a smooth bundle, this structure is standard; on discrete complexes with non-flat link connections, the definitions of covariant exterior derivative, adjoint, degree-wise connection Laplacian, and curvature action must be fixed consistently.

This stage establishes link holonomy and the failure of covariant (D_1^A D_0^A=0) in the presence of curvature. It does **not** identify the required degree-one Bochner Laplacian or prove that the difference is a local curvature endomorphism. Therefore no discrete Weitzenböck theorem is claimed.

The next mathematical task is to define the degree-one covariant Hodge Laplacian and a degree-one rough Laplacian on the same edge-stalk Hilbert space, then compute and characterize their operator difference. A sheaf version additionally needs stalk metrics, restriction maps, adjoints, and a specified connection. The schematic equation Δ=∇*∇+W is a target, not a result.

## 8. Epistemic register

| Statement | Status |
|---|---|
| Q6 has 64 vertices, 192 edges, 240 square faces | **PROVED** |
| (H=D_A^*\operatorname{diag}(e^x)D_A/6) is Hermitian positive semidefinite | **PROVED** |
| Displayed energy derivative | **PROVED** for the defined finite model |
| Continuous energy dissipation identity | **PROVED** for the coupled unitary/gradient-flow equations |
| Discrete Madelung continuity and phase equations | **PROVED** for nonzero-amplitude pure states |
| Gauge covariance and face-holonomy obstruction | **PROVED** algebraically; numerical regression included |
| Numerical residuals and finite-difference checks | **NUMERIC** |
| Physical correctness of the selected energy, stiffness and mobility | **OPEN** |
| Discrete degree-one Weitzenböck identity / sheaf curvature term | **OPEN** |
| Continuum limit, PSU interpretation, binocular prediction | **OPEN** |

## 9. Literature anchors

- Aerts et al., “Quantum morphogenesis: A variation on Thom's catastrophe theory,” *Physical Review E* 67, 051926 (2003), [DOI](https://doi.org/10.1103/PhysRevE.67.051926). It treats density-matrix dynamics with environmental feedback and morphogenesis; it is an antecedent, not this Q6 model.
- Hatifi et al., “Quantum walk hydrodynamics,” *Scientific Reports* 9, 2989 (2019), [DOI](https://doi.org/10.1038/s41598-019-40059-x). It develops a relativistic Madelung-type hydrodynamic interpretation for a discrete-time quantum walk.
- Fuchs, Jüngel and von Renesse, “On the Lagrangian structure of quantum fluid models,” *Discrete and Continuous Dynamical Systems* 34 (2014), 1375–1396, [DOI](https://doi.org/10.3934/dcds.2014.34.1375). It studies symplectic/Lagrangian structure and dissipative quantum-fluid models.
- “Curvature and Weitzenböck formula for spectral triples,” *Mathematische Nachrichten* (2024), [DOI](https://doi.org/10.1002/mana.202400158). This illustrates that noncommutative/discrete-style Weitzenböck formulae require explicit connection and braiding hypotheses.

## 10. Reproduction

```bash
python -m pip install numpy pytest
python -m pytest -q tests/test_quantum_morphodynamics_q6_variational.py
python scripts/audits/audit_quantum_morphodynamics_q6_variational.py
```

The audit writes `audits/quantum_morphodynamics_q6_variational_stage2.json`. All results are finite-dimensional and the JSON labels them **NUMERIC**. The algebraic identities are documented separately from their floating-point checks.
