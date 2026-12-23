# Issue #1581 — Executive scientific brief

**Date:** 2026-10-22  
**Scope:** six requested problems; certificates are finite and reproducible unless marked otherwise. No merge is requested or performed.

## Claim / evidence / status table

| # | Problem | Status | Evidence |
|---|---|---:|---|
| P1 | Jitterbug continuous kinematics/configurations | **OPEN — precise blocker** | T170 remains finite-mobility-open; T189 has only numeric embedding evidence; T241 gives an exact fixed-vertex/metric obstruction. A complete result requires an explicit constrained configuration space, Jacobian rank/nullity certificate, connected-component decomposition, and singular-point classification. |
| P2 | Origin of the two angles | **EXACT_CERTIFICATE for the π/8 normalization claim** | PR #1585: under the documented snub-dodecahedron half-turn convention \(\theta=\arctan((t-1)/(t+1))\), \(\theta=\pi/8\) would force \(t=1+\sqrt2\), contradicting \(t^3-t^2-t-1=0\). The 16.4675604° angle has a Tribonacci closed form; the In2Infinity 22.5° value remains a documented approximate convention, not a theorem. |
| P3 | T117/T247 holonomy obstruction | **EXACT_CERTIFICATE / PROVED criterion** | PR #1584: a flat \(\mathbb Z_2\) extension exists iff the holonomy class extends to \(H^1(Y;\mathbb Z_2)\). T117 gives \(-1\) on its dual six-cycle; T247/B6 has \(H^1=0\), so no extension exists on the ambient fan. |
| P4 | Multidimensional T255 extension | **EXACT_CERTIFICATE for the cohomological extension** | PR #1586 stacked on PR #1580/T255: \(B_6^\circ\) has f-vector \((62,540,1560,1800,720)\), \(H^1(\mathbb F_2)=0\); hence every flat \(\mathbb Z_2\) system is gauge-trivial and no connected Möbius double cover of \(B_6^\circ\) exists. The full twisted Laplacian spectrum and continuum limit remain OPEN. |
| P5 | Möbius sign-system classification | **PROVED finite criterion + EXACT_CERTIFICATE** | PR #1583: flat \(\mathbb Z_2\) systems are classified by \(H^1(X;\mathbb Z_2)\); switching/gauge equivalence removes vertex signs; nontrivial systems correspond to connected double covers and nonzero mod-2 cohomology. T254 gives the \(C_{24}\to C_{12}\) instance. |
| P6 | Q6 separated-channel operator | **OPEN — precise specification blocker** | T246 already certifies Fibonacci/Fano/complement-channel data and explicitly leaves the Kristall 64-state adjacency OPEN. A full operator requires a canonical generator set, adjacency/weight matrices, channel projections, unitarity or completely-positive constraints, and a consistency test against the 600-cell/\(H_4\) symmetry. |

## P1 — Jitterbug: what is proved and what is missing

The defensible mathematical object is not “a sequence of polyhedra” but a constrained configuration space. The useful model is a linkage/assembly problem: rigid or semi-rigid faces, revolute or flexible joints, closure constraints, and possibly symmetry reduction. Kiper–Söylemez, *Some New Overconstrained Linkages Obtained From Homothetic Jitterbug-Like Linkages* (DOI: `10.1016/j.mechmachtheory.2011.11.014`), provides the linkage framework; Gray’s geometric tables provide trajectories but not a proof of continuous rigidity for the extended model; the 2026 DNA Jitterbug transformer is an experimental analogue, not a theorem.

**Required next certificate:** choose a finite graph of configurations (cube/octahedron/cuboctahedron/icosahedron/dodecahedron plus intermediates), write explicit constraint equations, compute the Jacobian rank/nullity over exact or interval arithmetic, identify connected components, and classify singular configurations. Until that object is fixed, statements about “the Jitterbug path” are NUMERIC or OPEN, not PROVED.

## P2 — Angle provenance

Two distinct values must not be conflated:

- The snub-dodecahedron twist has a closed Tribonacci form; under the standard half-turn convention the exact angle is \(\arctan((t-1)/(t+1))\), not \(\pi/8\). PR #1585 proves the normalization obstruction exactly.
- Gray’s \(22.23875609^\circ\) is a specific Jitterbug intermediate angle and is not \(22.5^\circ\). The In2Infinity claim of exactly \(22.5^\circ\) remains a documented approximation/convention unless a source gives the generating equations.

## P3/P4/P5 — the topological core

The strongest verified chain is:

\[
\text{sign system on edges} \longleftrightarrow \text{flat }\mathbb Z_2\text{ local system}
\longleftrightarrow \text{class in }H^1(X;\mathbb Z_2)
\longleftrightarrow \text{connected double cover}.
\]

T117 supplies a concrete nontrivial class: holonomy \(-1\) on the dual six-cycle. T247/B6 has \(H^1(\mathbb Z_2)=0\), so that class cannot extend flatly to the ambient order complex. T254 realizes the nontrivial class concretely as \(C_{24}\to C_{12}\). T255 computes the corresponding twisted graph Hodge spectrum on the cycle. P4 shows that the same obstruction persists on \(B_6^\circ\): all flat twists are trivial there, so the T117 Möbius data cannot be a flat global twist of the full B6 complex.

## Möbiusons: physical benchmark, not an identification

Zhao, Tai, Wu and Smalyukh, *Liquid crystal defect structures with Möbius strip topology*, Nature Physics 19 (2023), DOI `10.1038/s41567-022-01851-1`, introduced “möbiusons”: localized chiral liquid-crystal defect structures whose director-field topology resembles a Möbius strip and which exhibit controlled folding/translation under electric pulses.

For this project the correct use is a **benchmark and analogy**, not a proof:

| Level | Möbiusons | Theorem model |
|---|---|---|
| Topology | non-orientable director-field monodromy | flat \(\mathbb Z_2\) local system / \(H^1(X;\mathbb Z_2)\) |
| Physics | soliton walls, vortices, defects, field-driven motion | not yet a specified dynamical model |
| Discrete model | none established | sign systems on graphs/complexes, twisted Hodge Laplacians |
| Q6 | possible coding analogy only | must be defined by explicit channel/operator data |

No theorem in this dossier identifies a möbiuson with a Q6 state, a B6 simplex, or a Kerr mode. The missing mathematical object is a map or functor from a specified LC-defect configuration space to the discrete sign-local-system category, together with a controlled continuum/discrete limit.

## P6 — Q6 operator: current boundary

T246 separates the Fibonacci, Fano and complement channels and certifies part of the representation data, but the Kristall 64-state adjacency remains OPEN. The next concrete deliverable is a machine-readable operator specification: state set, generators, adjacency matrices, channel projectors, normalization/inner product, symmetry group, and tests for unitarity/complete positivity. Without that specification, “Q6 operator” is a research programme, not a certified object.

## Bibliography controls

- Kiper–Söylemez linkage criteria: DOI `10.1016/j.mechmachtheory.2011.11.014`.
- Möbiusons: Zhao, Tai, Wu, Smalyukh, Nature Physics 19 (2023), DOI `10.1038/s41567-022-01851-1`.
- Adiprasito, *Combinatorial Lefschetz theorems beyond positivity*, arXiv:1812.10454; Theorem 9.2 concerns generic Lefschetz/biased Poincaré duality for triangulated rational manifolds, not Möbius holonomy directly.
- Double-cover/local-system classification: standard \(H^1(X;\mathbb Z_2)\cong\operatorname{Hom}(\pi_1X,\mathbb Z_2)\); see e.g. arXiv:2209.14535 for the finite-CW formulation.
- Twisted Hodge/Laplacian background: Iwasaki’s twisted de Rham work is analytic background only; the finite certificates here use cellular \(d_\rho\), \(\delta_\rho\) and \(\Delta_\rho=\delta_\rho d_\rho+d_\rho\delta_\rho\).

## Bottom line

Four of the six requested problems now have focused certificates or proved criteria in small PRs: P2 (#1585), P3 (#1584), P4 (#1586), P5 (#1583). P1 and P6 remain OPEN, but their blockers are now explicit: P1 needs a fixed configuration-space/Jacobian model; P6 needs a complete operator specification. Möbiusons are incorporated as a physical benchmark with the required separation between proven topology, physical defects and unproved Q6/Kerr identifications.
