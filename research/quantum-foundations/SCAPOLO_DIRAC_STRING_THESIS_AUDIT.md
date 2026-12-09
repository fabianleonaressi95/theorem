# Scapolo thesis audit: Dirac strings, Wu–Yang patches, and integral flux

**Source under review:** Pietro Scapolo, *La stringa di Dirac è reale? / Is the monopole Dirac string real?*, BSc thesis, Università degli Studi di Padova, A.A. 2023/2024, supervisor Dmitri Sorokin. Public record: https://thesis.unipd.it/handle/20.500.12608/64687. PDF mirror: https://inspirehep.net/files/3c6ab78301499561bc71ec8939e98824

**Purpose.** This note reconstructs the mathematical core of the thesis, records a preliminary consistency audit, and specifies a reproducible bridge to the Q6/axion–dilaton programme. It is not a peer review and does not attribute the corrections below to the thesis author.

## 1. Main result and scope of the thesis

The thesis studies the Dirac monopole in classical electrodynamics, in Lagrangian and Hamiltonian form, derives a charge-quantization condition from quantum single-valuedness, compares potentials associated with different string placements, and discusses the field-momentum argument of Gonuguntla and Singleton (2023). Its conclusion is that the Dirac string is auxiliary and unobservable when the quantization condition holds.

The key conceptual distinction is:

- the monopole field strength and its flux are gauge-invariant data;
- a Dirac string is a singular representative used to write a potential on a domain with the string removed;
- moving the string changes the representative and is implemented by a gauge transformation on an appropriate overlap/domain;
- the Wu–Yang construction replaces one singular global representative by regular local potentials on overlapping patches, with a nontrivial transition function.

This is the right foundation for the present programme. The global object is a \(U(1)\) bundle with connection, not a single globally regular vector potential on the monopole sphere.

## 2. Wu–Yang construction with fixed conventions

Work in units \(\hbar=c=1\). Let the monopole field on \(\mathbb R^3\setminus\{0\}\) be
\[
\mathbf B=g_m\frac{\hat{\mathbf r}}{r^2},
\qquad
F=g_m\sin\theta\,d\theta\wedge d\phi.
\]
Then
\[
\int_{S^2}F=4\pi g_m.
\]

Choose north and south potentials
\[
A_N=g_m(1-\cos\theta)d\phi,
\qquad
A_S=-g_m(1+\cos\theta)d\phi.
\]
They are regular at the north and south poles, respectively, and satisfy
\[
dA_N=dA_S=F,
\qquad
A_N-A_S=2g_m\,d\phi
\]
on the overlap.

For a field of minimal electric charge \(q_e\), use
\[
D=d-iq_e A.
\]
The transition function is
\[
\psi_N=e^{i q_e\,2g_m\phi}\psi_S.
\]
Single-valuedness under \(\phi\mapsto\phi+2\pi\) gives
\[
e^{i4\pi q_e g_m}=1,
\qquad
2q_e g_m\in\mathbb Z.
\]
Equivalently, the normalized first Chern number is
\[
c_1=\frac{q_e}{2\pi}\int_{S^2}F=2q_e g_m\in\mathbb Z.
\]
This is the convention used throughout this audit. Other rationalizations rescale \(g_m\), \(F\), or the minimal charge; the invariant statement is integrality of the normalized Chern class.

## 3. Preliminary consistency findings in the thesis

The following are concrete points that should be resolved before reusing the thesis equations in a derivation or code.

### 3.1 South-patch potential in Appendix B

The thesis prints
\[
\mathbf A_N=g\frac{1-\cos\theta}{r\sin\theta}\hat{\boldsymbol\phi},
\qquad
\mathbf A_S=-g\frac{1-\cos\theta}{r\sin\theta}\hat{\boldsymbol\phi}.
\]
With the displayed expression, \(A_S\) is singular at the south pole and its curl does not give the same monopole field as \(A_N\). The regular south-patch expression compatible with the north potential is
\[
\boxed{\mathbf A_S=-g\frac{1+\cos\theta}{r\sin\theta}\hat{\boldsymbol\phi}.}
\]
This is an apparent sign/parenthesis typo in the printed formula, not a new physical result. It should be checked against the author's source file before being described as an authorial error.

### 3.2 Flux and transition-function normalization

For the field \(\mathbf B=g\,\hat{\mathbf r}/r^2\), the flux through a sphere is \(4\pi g\), not \(g\):
\[
\int_{S^2}\mathbf B\cdot d\mathbf S=4\pi g.
\]
With the corrected Wu–Yang potentials, the overlap integral is
\[
\oint(A_N-A_S)=4\pi g.
\]
Therefore the single-valuedness condition for charge \(q\) is
\[
4\pi qg=2\pi n,\qquad 2qg=n\in\mathbb Z.
\]
The thesis uses several expressions in which the discontinuity/flux is written as \(g\), and also states a quantization formula \(qg=2\pi N\). Those formulae cannot all be combined with the displayed Coulomb normalization \(\mathbf B=g\hat{\mathbf r}/r^2\) and the standard Wilson phase \(e^{iq\oint A}\). A convention conversion may explain some factors, but it must be written explicitly. The audit therefore marks the thesis's normalization chain **OPEN pending a line-by-line reconciliation**; do not silently substitute one convention for another.

### 3.3 Electric field of the displaced electric charge

In the field-momentum discussion, the displayed electric field is proportional to
\[
q\frac{\mathbf r-\mathbf r_0}{r^3}.
\]
For a point charge at \(\mathbf r_0\), the Coulomb denominator should depend on the displacement:
\[
\mathbf E(\mathbf r)=q\frac{\mathbf r-\mathbf r_0}{|\mathbf r-\mathbf r_0|^3}
\]
in the thesis's stated Gaussian-style normalization, or with the corresponding \(1/(4\pi)\) factor in rationalized Heaviside–Lorentz units. The printed denominator appears to be a typographical error. It matters because the field-momentum integral must be evaluated with the correct source-centered field.

### 3.4 Local versus global exactness

The thesis correctly notes that a closed one-form need not be globally exact on a non-contractible domain. The statement that the difference of two potentials is a gauge gradient is valid on a suitable simply connected/contractible subdomain after a cut is made. It must not be promoted to a single globally defined, single-valued gauge function on the full overlap without checking its periods. The nontrivial period is precisely where the monopole charge and Chern class enter.

The clean global statement is the bundle formulation: local potentials are related on overlaps by transition functions, and the winding of the transition function gives the integer Chern class. A multivalued scalar gauge parameter is not itself the global gauge transformation; its exponentiated \(U(1)\)-valued transition function is.

### 3.5 Field momentum and the physical field strength

The thesis distinguishes the singular curl of a string potential from the field strength in the generalized Dirac construction. That distinction is essential. However, the notation \(\hat{\mathbf B}\), \(\mathbf B_{\rm mon}\), and \(\mathbf B_{\rm string}\) must be tracked consistently through the definition of \(F\), the stress-energy tensor, and the momentum integral. One cannot infer observability or unobservability merely by dropping a distributional term from \(\nabla\times\mathbf A\); one must first identify the physical \(F\) and then compute the gauge-invariant stress-energy/momentum from that \(F\).

The proper comparison with Gonuguntla–Singleton is therefore an explicit calculation using one fixed convention and one fixed definition of \(F\), including the string-supported distribution and the Dirac veto where applicable. This audit does not claim that the controversy is settled by the thesis alone.

## 4. Exact checks that should be implemented

For a symbolic/numerical certificate, use the following assertions.

1. **Curvature equality**
   \[
   dA_N-dA_S=0,\qquad dA_N=F.
   \]
2. **Patch transition**
   \[
   A_N-A_S=d(2g_m\phi)
   \]
   locally on the overlap.
3. **Flux**
   \[
   \int_{S^2}F=4\pi g_m.
   \]
4. **Chern integrality**
   \[
   \frac{q_e}{2\pi}\int_{S^2}F=2q_e g_m\in\mathbb Z.
   \]
5. **Wilson-loop invisibility of a moved Dirac string**
   \[
   \exp\!\left(iq_e\oint A\right)=1
   \]
   for the string displacement loop when the quantization condition holds.
6. **Patch regularity**: \(A_N\) must be regular at \(\theta=0\), \(A_S\) at \(\theta=\pi\); both must be regular on their overlap.
7. **No false global potential**: the certificate must fail if it tries to represent the nonzero-flux \(F\) as \(dA\) for one globally smooth one-form on \(S^2\).

These are exact algebraic/topological checks. They do not establish the existence of a fundamental monopole in nature.

## 5. Relation to Q6: what is and is not established

The existing Q6 construction uses a finite real cochain complex, with incidence maps satisfying \(D_1D_0=0\). This verifies a real-valued closedness identity. It does **not** by itself produce a nontrivial integral \(U(1)\) bundle.

A genuine discrete monopole construction would require, at minimum:

- integer-valued cochains and a specified cellular complex;
- an integral 2-cocycle representing the flux class;
- a proof that the class is nontrivial in \(H^2(X;\mathbb Z)\) for the chosen base space or punctured complex;
- local connection data and \(U(1)\)-valued transition functions on overlaps;
- a charge normalization and a discrete Wilson-loop/holonomy test;
- a continuum/refinement map showing convergence to the Wu–Yang connection and its Chern number.

There is an immediate topological warning: the full cubical 6-cube is contractible, so its ordinary \(H^2\) vanishes. A nontrivial monopole class cannot be obtained from the unpunctured full cube without changing the base space (for example, deleting a core and defining a surrounding 2-cycle) or introducing an appropriate relative/cohomological construction. The correct discrete domain and boundary conditions must be specified first.

**Status:** the standard Wu–Yang bundle and its integer Chern class are established mathematics. A Q6 integral monopole sector is **OPEN**; no physical magnetic charge is inferred from the current real cochain data.

## 6. Relation to axion–dilaton and dyons

For a chosen constitutive convention
\[
G=e^{-\sigma}*F+aF,
\]
the magnetic and electric fluxes are
\[
Q_m=\frac{1}{4\pi}\int_S F,
\qquad
Q_e=\frac{1}{4\pi}\int_S G.
\]
The axion term shifts the electric displacement flux in a magnetic sector. To turn this into a Witten-effect charge-lattice statement, one must fix the compact \(U(1)\), the normalization of the topological \(aF\wedge F\) term, the periodicity of \(a\), and the minimal electric charge. Only then can the integer electric/magnetic lattice and the Dirac–Schwinger–Zwanziger pairing be stated without convention ambiguity.

This is the natural bridge from Scapolo's Dirac monopole discussion to the existing axion–dilaton note. It remains separate from a Blandford–Znajek split-monopole magnetosphere, which has opposite hemispheric fluxes and zero total magnetic charge.

## 7. Recommended scientific follow-up to Pietro Scapolo

A useful exchange should be specific and collegial:

1. Thank him for the thesis and identify the Wu–Yang patch construction as the central bridge.
2. Ask whether the printed south-patch potential in Appendix B should read \(1+\cos\theta\).
3. Ask him to clarify the normalization between the flux \(4\pi g\), the overlap integral, and the quantization equation in Sections 2.5/3.3 and Appendix A.
4. Ask whether he has a preferred convention or a follow-up reference for the field-momentum issue in Gonuguntla–Singleton.
5. Present Q6 only as a proposed discrete testbed for integral cohomology and holonomy, not as an already established monopole model.

## 8. References

- P. A. M. Dirac, “Quantised Singularities in the Electromagnetic Field,” *Proc. Roy. Soc. A* **133** (1931), 60–72.
- P. A. M. Dirac, “The Theory of Magnetic Poles,” *Phys. Rev.* **74** (1948), 817–830.
- T. T. Wu and C. N. Yang, “Concept of Nonintegrable Phase Factors and Global Formulation of Gauge Fields,” *Phys. Rev. D* **12** (1975), 3845–3857.
- S. M. Gonuguntla and D. Singleton, “Field momentum and the reality of the Dirac string,” *Phys. Rev. D* **108** (2023), 075005.
- S. M. Gonuguntla and D. Singleton, “Revisiting the Wu–Yang approach to magnetic charge,” arXiv:2308.14706 (2023).
- P. Scapolo, *La stringa di Dirac è reale? / Is the monopole Dirac string real?*, BSc thesis, Università degli Studi di Padova, A.A. 2023/2024, supervisor D. Sorokin. https://thesis.unipd.it/handle/20.500.12608/64687

## 9. Epistemic ledger

| Statement | Status |
|---|---|
| Wu–Yang local potentials and transition function | **STANDARD** |
| \(c_1=(q_e/2\pi)\int F\in\mathbb Z\) with fixed normalization | **STANDARD** |
| Printed south-patch formula appears to have a sign/parenthesis typo | **DERIVED audit finding; verify against source** |
| Thesis flux/quantization factors reconcile without further convention data | **OPEN** |
| Q6 real cochain identity establishes an integral monopole charge | **NOT ESTABLISHED** |
| Q6 integral cohomology/holonomy monopole construction | **OPEN research task** |
| Axion shift gives a specified dyonic lattice without fixing compactness and normalization | **NOT ESTABLISHED** |
| Dirac monopole, 't Hooft–Polyakov soliton, and BZ split-monopole are the same object | **FALSE** |
