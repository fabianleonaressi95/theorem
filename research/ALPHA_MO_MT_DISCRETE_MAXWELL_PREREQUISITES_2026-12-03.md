# M_O/M_T to Maxwell: discrete prerequisites and normalization audit

**Date:** 3 December 2026  
**Status:** STRUCTURAL DERIVATION; PHYSICAL COUPLING OPEN  
**Scope:** specify the minimum mathematical objects required to derive a Maxwell kinetic term and charge normalization from the HEUREKA/Jitterbug branches \(M_O\) and \(M_T\). No value of \(\alpha\) is fitted or predicted here.

## 1. Baseline and model separation

The preceding geometric audit is merged in the repository (PR #743; merge commit \`8fab529de7716cc3081b25fc0eedcb82370df000\`). Its exact cube partition is \(2/3+1/3=1\), but it does not define an electromagnetic field.

Three kinematic models must not be conflated:

1. **Reduced eight-panel/twelve-special-point model.** The audited matrix is \(48\times42\), rank 41, nullity 1 at the sampled \(M_O\) configurations. Its rows encode point-velocity coincidence and an angular compatibility condition. It is a reduced kinematic model, not the full 20-body HEUREKA revolute linkage.
2. **Full HEUREKA \(M_O\) linkage.** Eight triangular face-links, twelve binary DAP sectors, twenty rigid bodies and twenty-four ideal revolute joints. The \(120\times120\) body-twist Jacobian has rank 113 at five audited configurations. Its seven-dimensional kernel consists of six global \(SE(3)\) motions plus one internal branch tangent. The branch tangent and 24 hinge rates are numerically reconstructed.
3. **Tetrahedral \(M_T\) branch.** The source-level audit verifies \(\tan^2(\varphi/2)=2\), \(\cos\varphi=-1/3\), the supplementary tetrahedral cosine \(1/3\), opposite-plane pairing, and the reported intermediate edge ratio \(1:2\). Its panel-coordinate curve and screw Jacobian have **not** been reconstructed.

Consequently, the \(48\times42\) and \(120\times120\) matrices are not competing estimates of the same matrix. The first is a reduced point-joint model; the second is the full revolute-joint model.

## 2. What the mechanical Jacobian does and does not provide

For the full \(M_O\) model, let \(\xi\in\mathbb R^{120}\) collect the spatial twists of the twenty bodies. The instantaneous constraints are
\[
J_O(t)\xi=0,\qquad \operatorname{rank}J_O(t)=113
\]
at the audited sample points. After quotienting global \(SE(3)\), the remaining tangent is one-dimensional.

This establishes a local kinematic direction. With an independently specified mass/inertia matrix \(\mathsf M(t)\), one could form a mechanical quadratic form such as
\[
T_{\rm mech}=\tfrac12\dot q^{\,T}\mathsf M_{\rm red}(t)\dot q,
\qquad
\mathsf M_{\rm red}=B(t)^T\mathsf M(t)B(t),
\]
where \(B(t)\) maps reduced coordinates to body twists.

That quadratic form is a **mechanical inertia metric**, not a Maxwell kinetic term. The Jacobian alone contains no mass scale, no electromagnetic charge, no \(U(1)\) representation, and no renormalization prescription. A null vector of \(J_O\) cannot be re-labelled as a gauge field without an additional construction.

The \(M_T\) branch cannot yet supply even the corresponding reduced mechanical metric: its coordinate curve, body poses, joint axes, Jacobian and rank must first be independently reconstructed from the source geometry.

## 3. The missing gauge-theoretic data

A Maxwell derivation needs a specified oriented four-dimensional cell complex \(K\), or a declared limiting family of such complexes, with cochain maps
\[
C^0(K)\xrightarrow{d_0}C^1(K)\xrightarrow{d_1}C^2(K),
\qquad d_1d_0=0.
\]

The required independent objects are:

- a real link 1-cochain \(A\in C^1(K;\mathbb R)\), interpreted as a \(U(1)\) connection in a declared normalization;
- a positive discrete Hodge matrix \(W_2\) on 2-cochains, derived from primal/dual cell geometry or from a convergent Whitney/FEEC inner product;
- a matter bundle and a representation of \(U(1)\), fixing how the connection acts on matter;
- a scale and limiting prescription relating the discrete action to a four-dimensional continuum action.

The mechanical \(SO(3)\) panel-frame transport is not automatically a \(U(1)\) connection. An explicit reduction to a \(U(1)\) subgroup (for example, a geometrically preserved oriented 2-plane/complex line) or an independently defined complex line bundle is required. If no such invariant reduction exists, the electromagnetic identification fails at this step.

## 4. Maxwell action and the exact normalization map

Choose the discrete convention
\[
F=d_1A,\qquad
S_{\rm L,disc}=-\frac{C_0}{2}\,F^T W_2F.
\]
Here \(W_2\) includes the discrete metric/Hodge data; \(C_0\) is a separate overall normalization. In an orthogonal circumcentric discretization, diagonal entries of \(W_2\) are built from dual/primal 2-cell measures. For a non-orthogonal mesh, a full positive mass matrix is generally required.

With the continuum convention
\[
S_{\rm EM}=-\frac C4\int F_{\mu\nu}F^{\mu\nu}\,d^4x,
\]
the factor \(1/2\) in the cochain expression matches the differential-form norm
\((F,F)=\int \tfrac12F_{\mu\nu}F^{\mu\nu}d^4x\). The continuum limit must establish which part of the discrete Hodge matrix becomes the metric inner product and which scalar factor is \(C\). If the limit is anisotropic, the effective kinetic operator is tensorial; it must not be compressed into a scalar \(C_{\rm eff}\) without proving isotropy.

For matter of charge \(q\), use the link covariant difference
\[
(D_A\psi)_e=\psi_{t(e)}-e^{-iqA_e}\psi_{s(e)}.
\]
Under
\[
A\mapsto A+d_0\chi,\qquad
\psi_v\mapsto e^{-iq\chi_v}\psi_v,
\]
this transforms covariantly, while \(F=d_1A\) is gauge invariant because \(d_1d_0=0\).

After canonical normalization \(A^{(c)}=\sqrt C\,A\),
\[
q_{\rm eff}=\frac q{\sqrt C},\qquad
\boxed{\alpha(\mu)=\frac{q^2}{4\pi C(\mu)}}.
\]
This is the normalization identity, not a prediction. The representation weight fixes \(q\) only after the minimal \(U(1)\) charge and the normalization of the generator are declared. Kinematics does not fix that representation.

The rescaling check is essential: under \(A'=sA\), the same physics has \(C'=C/s^2\) and \(q'=q/s\), so \(q'^2/C'=q^2/C\). A claimed geometric prediction must be invariant under this bookkeeping freedom.

## 5. Why the exact \(2/3\) volume split is not yet a Maxwell coefficient

The cube/tetrahedron result is a ratio of **three-dimensional volumes**. The four-dimensional Maxwell inner product acts on 2-forms. In a discrete Hodge star on 2-cochains, the elementary orthogonal weights involve ratios of primal and dual 2-cell measures (or the corresponding entries of a full Whitney mass matrix), together with the four-dimensional cell geometry.

Therefore \(2/3\) can enter \(W_2\) only if a construction proves that the relevant primal/dual 2-cell measures or the limiting metric inherit that factor. Inserting the volume ratio directly into \(C\), or into a power of Wyler's expression, is dimensionally and variationally unjustified. The \(2/3\) partition remains an exact geometric identity, not an electromagnetic normalization.

## 6. Branch-specific work required

### \(M_O\): octahedral branch

Already available:
- analytical ideal panel/DAP geometry;
- full 20-body/24-revolute-joint Jacobian audit, rank 113 at five samples;
- one internal branch tangent after quotienting global \(SE(3)\);
- numerical 24-component hinge-rate field.

Still required:
1. Define the base cell complex and its primal/dual incidence independently of the mechanism's body graph.
2. Decide whether the mechanical transport admits a canonical \(U(1)\) reduction; prove equivariance and gauge covariance.
3. Construct \(W_2\) from the actual cell measures, including orientation and non-orthogonal corrections.
4. Prove positivity and test \(d_1d_0=0\), gauge invariance, and convergence under refinement.
5. Derive the matter representation and its minimal charge independently of \(\alpha\).

### \(M_T\): tetrahedral branch

Already available:
- source-level exact angle identities;
- opposite-plane pairing and orientation pattern;
- reported \(1:2\) intermediate edge ratio.

Still required:
1. Reconstruct all eight panel geometries and the twelve DAP sectors from Stachel's source, including vertex coordinates, orientations and hinge-axis lines.
2. Build the full body-pose curve without reusing \(M_O\)'s parameterization.
3. Assemble the same 20-body/24-revolute-joint Jacobian convention and determine its rank along the branch.
4. Only after the kinematic audit, construct the cell complex, \(U(1)\) reduction and \(W_2\) independently.
5. Compare \(M_T\) and \(M_O\) through invariant spectra/holonomies of their derived gauge operators, not by fitting scalar coefficients.

No \(M_T\) Jacobian rank or \(C_{\rm eff}\) is claimed in this note.

## 7. Falsifiable acceptance gates

A future derivation may advance beyond OPEN only if all of the following pass:

1. **Incidence:** exact chain complex with \(d_1d_0=0\), orientation consistency and branch-specific incidence data.
2. **Gauge symmetry:** exact discrete \(U(1)\) transformation law and invariant curvature action.
3. **Positivity:** \(W_2\) is positive definite on the physical 2-cochain sector after declared zero modes are handled.
4. **Geometric provenance:** every entry of \(W_2\) is computed from declared primal/dual measures or a declared finite-element inner product; no target-\(\alpha\) fitting.
5. **Charge provenance:** \(q\) follows from a specified representation/minimal-charge convention and matter coupling.
6. **Normalization invariance:** the ratio \(q^2/C\) is unchanged under field rescaling.
7. **Continuum limit:** the discrete operator converges to the declared Maxwell operator, including the correct Lorentzian signature and isotropy (or an explicitly retained anisotropic tensor).
8. **Scale matching:** the predicted \(\alpha(\mu)\) is compared at the same scale and scheme as the reference value.

Until then, the status is:

| Quantity/claim | Status |
|---|---|
| Cube partition \(2/3+1/3=1\) | EXACT GEOMETRIC IDENTITY |
| \(M_O\) full-linkage instantaneous mobility | NUMERICALLY VERIFIED at five samples |
| \(M_T\) source-level angle/plane identities | EXACT ALGEBRAIC CHECKS of transcribed source relations |
| \(M_T\) full-linkage Jacobian | OPEN |
| Mechanical inertia metric from body masses/inertias | NOT SPECIFIED |
| \(SO(3)\to U(1)\) reduction | OPEN |
| Discrete Maxwell Hodge matrix \(W_2\) from either branch | OPEN |
| Matter representation and \(q\) | OPEN |
| \(C_{\rm eff}\), \(q_{\rm eff}\), and derived \(\alpha\) | OPEN |

## 8. Immediate next implementation

The next code task is not an alpha calculator. It is a branch-independent discrete gauge-geometry fixture with tests for:

- chain-complex identity \(d_1d_0=0\);
- gauge invariance of \(d_1A\);
- covariance of the matter link derivative;
- symmetry/positivity of \(W_2\);
- field-rescaling invariance of \(q^2/C\);
- convergence of the discrete quadratic form on a manufactured smooth 4D field.

The fixture should initially use an explicitly declared synthetic 4D cell complex. It must not be labelled an \(M_O\) or \(M_T\) result until the branch-to-complex map is constructed and audited.

**Final verdict:** the mechanical branches may eventually provide geometric data for a discrete Hodge operator, but neither branch currently fixes the electromagnetic \(U(1)\) bundle, matter charge, or Maxwell normalization. The correct result of this stage is a sharply specified OPEN problem with testable gates—not a numerical estimate of \(\alpha\).
