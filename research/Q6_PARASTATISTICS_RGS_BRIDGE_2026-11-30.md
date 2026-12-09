# Q6–RGS bridge to quantum parastatistics and emergent paraparticles

**Date:** 2026-11-30  
**Status:** `CANDIDATE` — research specification; no new theorem or physical identification claimed.  
**Scope:** finite Q6 carrier, internal colour/fibre degrees of freedom, exchange operations, discrete transport, and falsifiable numerical controls.

## 1. Purpose and epistemic boundary

Recent work on analog quantum simulation of paraparticle statistics motivates adding exchange algebra as a distinct layer of the Q6/RGS quantum-morphodynamics programme. The target is not to claim that Q6 already supports paraparticles, nor that a two-sheet PSU/Anti-Twin geometry is a paraparticle system. The target is to define a finite model in which these possibilities can be tested.

Keep four objects separate:

1. **Carrier geometry:** the Q6 graph/cell complex and its incidence operators.
2. **One-particle internal space:** a declared colour or fibre space attached to each site.
3. **Many-particle exchange structure:** a representation of permutations/braid operations on the chosen many-body state space.
4. **Discrete gauge transport:** link maps and face holonomies acting on internal fibres.

An identification between any two layers requires an explicit intertwiner and a test. Similar terminology is not evidence of equivalence.

## 2. Fixed Q6 carrier

Use the canonical six-dimensional hypercube graph:

- vertices `V={0,1}^6`: 64;
- undirected edges: 192;
- square 2-cells: 240;
- graph degree: 6;
- connected graph cycle rank: `192 - 64 + 1 = 129`.

Use the repository's canonical orientation and boundary matrices where available. Do not silently substitute a sampled graph, a different quotient, or a continuum approximation.

For a finite-site one-particle space, start with
`H_1 = C^{64} tensor C^m`, where `m` is an explicit internal dimension (initial benchmark `m=2`). This is a carrier Hilbert space, not yet a physical particle-statistics model.

## 3. Exchange algebra: definitions before implementation

Let `H_1` be the declared one-particle space. For `N` distinguishable tensor factors, define the permutation action
`U(sigma): H_1^{tensor N} -> H_1^{tensor N}` for `sigma in S_N` by permuting tensor factors.

A statistics sector is specified by a representation of the permutation group (or, where configuration-space topology warrants it, the relevant braid group) together with a physical state-space constraint. For ordinary bosons and fermions, the familiar symmetric and antisymmetric sectors are recovered. Parastatistics requires a higher-dimensional permutation-group representation and a corresponding admissibility/constraint prescription; it must not be implemented merely by assigning an arbitrary phase to a swap.

For an order-`p` parafield, record explicitly:
- the chosen Green-type or equivalent algebraic convention;
- operator relations and their domain;
- the representation space and its dimension;
- the particle-number sector used in each test;
- the mapping between algebraic labels and the finite internal colour space, if one is proposed.

Do not conflate **parastatistics** (exchange representation/algebra) with **paraparticle** (an emergent excitation in a particular simulator or many-body model). The latter is model-dependent.

### Required algebraic checks

For every implemented exchange generator `T_i`:
1. involution: `T_i^2=I` for a permutation transposition representation;
2. distant commutation: `T_i T_j=T_j T_i` for `|i-j|>1`;
3. braid relation: `T_i T_{i+1}T_i=T_{i+1}T_iT_{i+1}`;
4. representation consistency across all tested particle sectors;
5. dimension and character checks against the declared representation.

If the physical construction uses a different exchange group or non-involutive generators, state that group and replace these checks with its defining relations. Do not call a generic swap phase “parastatistics”.

## 4. Finite Q6 many-body benchmark

### 4.1 Minimal sector

Start with two excitations on distinct Q6 vertices and internal dimension `m=2`. Construct the labelled tensor-product space first, then construct the exchange action and the admissible sector by an explicit projector or representation decomposition.

For a chosen irreducible representation `rho` of `S_N`, use its character/projector construction with all normalization factors stated. Validate idempotence and self-adjointness numerically:
`P_rho^2=P_rho` and `P_rho^*=P_rho`.
Do not assume the internal colour labels are identical to PSU/Anti-Twin sheet labels.

### 4.2 Graph dynamics

Choose and declare a one-particle graph Hamiltonian, for example a weighted graph Laplacian
`H_G = J L_G`, with the sign and energy convention fixed in code. Lift it to the labelled `N`-particle space as a sum of one-body terms, add only explicitly specified interactions, and check that the Hamiltonian preserves the proposed statistics sector:
`[H_N,P_rho]=0`.
If it does not, report the failure; do not project it away without documenting the modified model.

### 4.3 Occupancy and bunching diagnostics

Measure separately:
- same-site double occupancy;
- distinct-site pair probability;
- colour-resolved coincidence probabilities;
- exchange-sector weight;
- dependence on interaction and temperature/energy parameters.

Do not infer a universal occupation law from one finite-size fit. Any proposed formula, including a reported `n(x)=2x/(1+2x)` form for a particular two-colour model, must be traced to the exact Hamiltonian, ensemble, and observable definition before use.

## 5. Discrete connection and holonomy interface

Attach a fibre `C^m` to each Q6 vertex. For each oriented edge `e=(u,v)`, define a link transport `U_e in U(m)` (or a separately justified subgroup), with `U_{e^{-1}}=U_e^{-1}`.

For each oriented square face `f`, define its ordered holonomy
`Hol(f)=U_{e_4}U_{e_3}U_{e_2}U_{e_1}`, using the repository's orientation convention. Test:
- gauge covariance under independent vertex-frame changes;
- orientation reversal;
- flat-connection control;
- nontrivial face holonomy on seeded examples;
- compatibility of the lifted many-body Hamiltonian and exchange action with the connection.

The geometric holonomy of a path and the permutation/exchange action are distinct operators. A combined observable may be defined only after specifying the configuration space, particle paths, collision avoidance, and the order in which fibre transport and exchange act. In particular, do not identify an exchange phase with Berry phase, Cartan curvature, or torsion by analogy alone.

## 6. PSU / Anti-Twin two-sheet interface (open)

A future model may take a direct-sum or graded fibre
`F=F_+ oplus F_-` and define a sheet involution `S` with `S^2=I`. Its projectors are
`P_+=(I+S)/2` and `P_-=(I-S)/2`.

This is only a two-sheet decomposition. It does **not** by itself imply:
- a parastatistics representation;
- a physical colour degree of freedom;
- a non-Abelian gauge group;
- a wormhole or traversable throat;
- nonzero Cartan torsion.

Required gates before identifying the two sheets with internal colours:
1. specify the action of `S` on the one-particle and many-particle spaces;
2. prove or numerically test commutation/intertwining with exchange generators;
3. specify whether sheet exchange is a gauge redundancy, a global symmetry, or a physical operation;
4. identify observables that distinguish the alternatives;
5. test compatibility with the chosen connection and Hamiltonian.

If the two sheet modules are inequivalent under the proposed symmetry group, check the relevant intertwiner space rather than assuming an equivariant sheet exchange exists.

## 7. Numerical audit plan

Implement a small, deterministic audit before any large simulation.

| ID | Test | Acceptance criterion |
|---|---|---|
| PEX-01 | Q6 carrier counts and incidence dimensions | Match canonical 64/192/240 data |
| PEX-02 | Exchange-group defining relations | Residual below declared numerical tolerance; exact symbolic check where feasible |
| PEX-03 | Statistics projector | Idempotent and self-adjoint within tolerance |
| PEX-04 | Sector invariance | `||[H_N,P_rho]||` below declared tolerance |
| PEX-05 | Gauge covariance | Covariant operators/observables agree under seeded vertex-frame changes |
| PEX-06 | Face holonomy | Correct identity in flat control and reproducible nontrivial seeded case |
| PEX-07 | Sheet/exchange compatibility | Explicit intertwining residual; otherwise record obstruction |
| PEX-08 | Occupancy controls | Recover ordinary bosonic/fermionic controls in their standard sectors |
| PEX-09 | Finite-size sensitivity | Report dependence on particle number, graph size/quotient, interaction, and ensemble |

Use fixed seeds, record software versions, and save machine-readable outputs. A passing finite audit verifies only the implementation and stated finite model.

## 8. Falsification and stop conditions

The proposed bridge must be rejected or narrowed if:
- the implemented exchange operators fail the defining group relations;
- the alleged statistics projector is not a projector;
- the Hamiltonian does not preserve the claimed sector;
- the proposed sheet/colour intertwiner does not exist;
- claimed observables are invariant under transformations that were supposed to distinguish the models;
- occupancy behaviour disappears under finite-size or ensemble controls;
- a claimed geometric effect is reproduced by a trivial gauge/frame relabelling.

A failure is a valid result and should be retained in the audit record.

## 9. Literature and source-verification register

The following sources motivate the programme; verify bibliographic metadata and the precise model assumptions before citing quantitative claims in a manuscript.

1. O. W. Greenberg and A. M. L. Messiah, “Selection Rules for Parastatistics,” *Physical Review* **138** (1965), B1155. Foundational formulation of parastatistics.
2. H. S. Green, *A Generalized Method of Field Quantization*, *Physical Review* **90** (1953), 270. Green ansatz context.
3. “Particle exchange statistics beyond fermions and bosons,” *Nature* **637** (2025), 314–318, DOI: `10.1038/s41586-024-08262-7`. Theoretical framework for exchange statistics beyond the ordinary boson/fermion cases.
4. “Analog quantum simulation of paraparticle statistics,” arXiv:2611.03908 (2026), `https://arxiv.org/abs/2611.03908`. Recent analog-simulation report; treat experimental claims as preprint-level until publication and methods are independently checked.

The exact mapping between the reported simulator model and the finite Q6 construction is **not established**. Do not transfer numerical values, particle labels, or occupation formulas from the paper to Q6 without deriving the correspondence.

## 10. Open questions

- Which precise parastatistics convention and order `p` is appropriate for the intended two-colour benchmark?
- Can the required permutation-group representation be realized locally or quasi-locally on Q6 without introducing untracked nonlocal structure?
- What is the minimal many-body Hilbert space and projector for two and three excitations?
- Does a Q6 link connection lift naturally to the many-body configuration space?
- Under what conditions do exchange and geometric holonomy commute, intertwine, or produce a measurable combined invariant?
- Can the PSU/Anti-Twin involution be related to an internal colour symmetry without contradicting representation-theoretic constraints?
- What refinement family, if any, supports a continuum limit of the exchange/transport model?
- Which observables distinguish genuine parastatistics from ordinary particles with hidden internal degrees of freedom?

## 11. Status summary

| Component | Status |
|---|---|
| Q6 carrier counts | Existing finite combinatorial baseline |
| Abstract permutation-group framework | Standard mathematical background |
| Q6 many-body parastatistics realization | OPEN |
| Exchange/connection compatibility | OPEN |
| PSU/Anti-Twin identification | OPEN |
| Continuum and physical realization | OPEN |
| New theorem or experimental validation | None claimed |


## 12. Multidimensional Green–Kubo bridge

### 12.1 Meaning of “multidimensional”

In this dossier the term has three distinct meanings, which must not be conflated:

1. **Representation dimension:** an irreducible representation of the permutation group indexed by a Young diagram may have dimension greater than one. This is the exchange/statistics layer.
2. **Physical and mode indices:** observables may carry spatial, lattice-direction, internal-colour, particle-sector, and current-component indices. This is the tensor/multimode layer.
3. **Data and response dimension:** correlation, covariance, spectral, and response functions are matrices or higher-rank tensors. This is the analysis layer.

A multidimensional data tensor does not by itself establish multidimensional exchange statistics. Conversely, a higher-dimensional exchange representation does not guarantee anisotropic transport.

### 12.2 Green algebra and representation bookkeeping

For each candidate order p, record the selected Green parafield convention (parabosonic or parafermionic), its trilinear relations, the operator domain, vacuum representation, and number-sector restrictions. The trilinear relations are the algebraic definition to be tested; they are not replaceable by an ad hoc pairwise exchange phase.

The familiar Green-ansatz realizations connect parabosonic generators with orthogonal Lie-algebra structures and parafermionic generators with symplectic structures; in superalgebraic formulations, the corresponding oscillator relations are organized using orthosymplectic Lie superalgebras such as osp(1|2n). The exact real form, parity convention, and generator normalization depend on the chosen convention and must be stated rather than inferred from the algebra name.

For each particle number N, decompose the permutation representation into Young sectors:
H_N = direct_sum_lambda (M_lambda tensor V_lambda),
where V_lambda carries the irreducible S_N representation and M_lambda is its multiplicity space in the chosen physical Hilbert space. Record the allowed partitions, dimensions, multiplicities, and projectors. For bosons and fermions the relevant S_N irreducibles are one-dimensional; general parastatistics can involve higher-dimensional V_lambda.

In spatial dimension two, braid-group representations may be relevant when configuration-space topology permits them. Do not identify a generic B_N representation or anyonic phase with Green parastatistics without a derivation. For the present Q6 graph model, begin with S_N and introduce braid data only after defining a collision-free configuration space and its topology.

### 12.3 Sector-resolved current operators

Let a,b label current channels. At minimum, the Q6 benchmark should distinguish:
- six lattice directions (or an explicitly declared reduced directional basis);
- internal colour/fibre channels;
- particle-number and Young-diagram sectors;
- energy/interaction contributions to the current, where the Hamiltonian defines such a decomposition.

Construct a current vector J_a from the continuity equation for the chosen conserved density. Do not define a “current” merely by analogy: specify the density, continuity equation, boundary convention, and Hamiltonian. For a finite graph, edge currents should be oriented consistently with the canonical Q6 edge orientation.

The correlation object is a matrix (or tensor if additional indices are retained):
C_ab(t) = < delta J_a(t) delta J_b(0) >.
For quantum equilibrium response, specify the ensemble and use the appropriate Kubo-transformed correlation, for example
C^K_ab(t) = (1/beta) integral_0^beta d lambda < delta J_a(-i hbar lambda) delta J_b(t) >,
with beta=1/(k_B T). State whether the reported quantity is unsymmetrized, symmetrized, or Kubo-transformed; these are not interchangeable at finite frequency.

For a response matrix, define the normalization from the relevant linear-response convention. For heat transport in a calibrated volume V, one common convention is
kappa_ab = 1/(k_B T^2 V) integral_0^infinity C^K_{J_a J_b}(t) dt.
For other conserved currents, derive the prefactor from the chosen perturbation and response variable rather than reusing the thermal-conductivity prefactor. On a finite abstract Q6 graph, report the unnormalized integrated correlation or a clearly declared graph-normalized coefficient until a physical volume and units have been supplied.

### 12.4 Sector and channel decomposition

For a sector projector P_lambda, define the sector-restricted equilibrium state only when the Hamiltonian preserves that sector:
[H_N,P_lambda]=0.
Then compute C_ab^(lambda)(t) using the normalized trace or state restricted to P_lambda H_N. If sectors are coupled by the Hamiltonian, the sector-resolved equilibrium trace is not stationary; report the coupling and use the full density matrix instead.

The full correlation is not automatically a simple average of sector correlations. If the equilibrium state is block diagonal with sector probabilities w_lambda, then
C_ab(t)=sum_lambda w_lambda C_ab^(lambda)(t)
only when the sector decomposition and normalization satisfy the stated block-diagonal assumptions. Preserve cross-sector coherences when they are physically present.

For the multidimensional representation space V_lambda, retain matrix elements before taking a trace:
C_ab^(lambda)[mu,nu](t),
where mu,nu index a declared basis in the representation/multiplicity space. Trace or average over these indices only when justified by the state, symmetry, or superselection rule. This is the direct bridge from representation dimension to matrix-valued response; it avoids erasing the very structure the analysis is meant to detect.

### 12.5 Spectral and multivariate diagnostics

For every current pair, compute the finite-window estimator and its uncertainty, and compare time- and frequency-domain results:
- C_ab(t) and the cross-spectrum S_ab(omega);
- the Hermitian spectral matrix and its eigenvalues;
- zero-frequency integrated response;
- directional anisotropy and off-diagonal cross-channel terms;
- dependence on p, particle number, Young sector, colour, interaction, and temperature;
- covariance and mutual-information diagnostics for selected mode/colour partitions, with estimator bias and finite-size controls.

The spectral matrix must satisfy the appropriate Hermiticity and positivity constraints for the selected correlation convention. Report violations as diagnostics, not as values to clip silently. Mutual information is supplementary: it is not a transport coefficient and does not replace Green–Kubo response.

Use a tensor layout with named axes, e.g.
C[time, current_a, current_b, p, N, young_sector, colour_a, colour_b].
Store axis labels and units in machine-readable metadata. Do not flatten axes before testing symmetry, covariance, or sector structure.

### 12.6 Green–Kubo validation ladder

| ID | Test | Required control |
|---|---|---|
| GK-PX-01 | Current from continuity equation | Verify discrete continuity exactly for the declared Hamiltonian |
| GK-PX-02 | Equilibrium stationarity | Check rho commutes with H; verify time-translation invariance within tolerance |
| GK-PX-03 | Tensor symmetries | Check Hermiticity, index exchange, and symmetry relations appropriate to the chosen convention |
| GK-PX-04 | Spectral positivity | Check eigenvalues of the Hermitian spectral matrix against numerical tolerance |
| GK-PX-05 | Sector resolution | Compare full trace with weighted sector traces when block-diagonal assumptions hold |
| GK-PX-06 | Green-order controls | Compare admissible p values and recover ordinary boson/fermion limiting sectors |
| GK-PX-07 | Finite-window convergence | Vary trajectory length, sampling interval, burn-in, and integration cutoff |
| GK-PX-08 | Anisotropy controls | Compare directional channels under Q6 graph automorphisms and declared symmetry breaking |
| GK-PX-09 | Independent spectral route | Compare time-integral and zero-frequency spectral estimates |
| GK-PX-10 | Multivariate controls | Compare covariance/information diagnostics against shuffled and factorized null controls |

The established Q6 phonon–phason Green–Kubo work (T131) and the coupled phonon–phason Ornstein–Uhlenbeck benchmark (T132) are methodological precedents for finite-window estimators, correlation-block bookkeeping, and exact stochastic controls. They do not already validate a parastatistical current or a paraparticle transport coefficient. The new bridge must reuse their validated estimator conventions only after matching observable definitions and assumptions.

### 12.7 Falsifiable target

The central hypothesis is not that parastatistics necessarily produces a new transport law. It is:

> At fixed Q6 carrier, Hamiltonian parameters, conserved density, and ensemble, changing the admissible exchange representation may change sector-resolved current correlations or their spectral matrix in a reproducible way that cannot be reproduced by an ordinary boson/fermion model with the same declared hidden internal degrees of freedom.

Test this against a strong null model: ordinary bosons or fermions with explicit internal colours and matched one-body spectrum, interactions, and state preparation. A difference counts as evidence for a distinct effective description only if it survives this control, finite-size analysis, basis/gauge changes, and uncertainty estimates.

If all observables can be reproduced by an ordinary-statistics model with internal degrees of freedom, record the equivalence rather than claiming a new transport signature. No new transport theorem, universal Green–Kubo coefficient, or physical paraparticle realization is claimed here.

### 12.8 Crosswalk and open gates

- T131: finite Q6 phonon–phason normal modes and Green–Kubo transport; reuse only the estimator/audit methodology after observable matching.
- T132: exactly solvable coupled phonon–phason OU Green–Kubo benchmark; use as a stochastic bookkeeping and exact-correlation control, not as a parastatistics model.
- PEX-01–PEX-09: exchange, projector, Hamiltonian, gauge, occupancy, and finite-size gates from this dossier.
- GK-PX-01–GK-PX-10: current construction, equilibrium, tensor, spectral, sector, and convergence gates introduced here.

Open: construct the Green current for a concrete Q6 parafield Hamiltonian; derive the corresponding continuity equation; establish sector stationarity; determine whether the Young-sector matrix structure survives the physical trace; compare with matched ordinary-statistics models; and only then assess any PSU/Anti-Twin or geometric-holonomy coupling.
