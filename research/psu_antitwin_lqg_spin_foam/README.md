# PSU–Anti-Twin, black-to-white transitions, LQG, spin foams and quaternionic holonomy

**Status:** RESEARCH SYNTHESIS / CONDITIONAL PROGRAMME  
**Date:** 2026-12-25  
**Repository:** `fabianleonaressi95/theorem`  
**Branch:** `research/psu-antitwin-lqg-spin-foam-quaternions-2026-12-25`

This note consolidates the research line connecting the existing Kerr-like two-ended PSU–Anti-Twin model with black-to-white-hole transition models in loop quantum gravity (LQG), spin-foam amplitudes, (SU(2))/unit quaternions, Möbius-type defects, soap-film geometry, the Vesica Piscis, trifase balance, and the discrete Q6 programme.

It is a **research map**, not a claim that these subjects have already been unified into one physical theory. Each bridge below has a separate status and a testable mathematical target.

## 1. Executive picture

The proposed chain is

[
\text{Kerr-like PSU--Anti-Twin}
\to \text{two oriented triad sectors}
\to SU(2)\text{ boundary holonomies}
\to \text{Lorentzian }SL(2,\mathbb C)\text{ spin foam}
\to \text{black/white transition amplitude}.
]

The geometric and topological comparison layer is

[
\text{Vesica / 120-degree balance / Plateau films}
\leftrightarrow
\text{Möbius-type orientational defects}
\leftrightarrow
\text{orientation data on a discrete 2-complex}.
]

The arrows are not all established implications. The first chain is a proposed construction guided by existing LQG literature. The second is a comparison of mathematical structures: Euclidean geometry, surface-energy minimization, nematic topology and quantum-geometric combinatorics must not be identified without a map preserving the relevant structures.

## 2. Existing PSU–Anti-Twin classical baseline

The repository already contains a Kerr-like oblate, stationary, axisymmetric, two-ended wormhole model. It must not be described as vacuum Kerr.

Relevant repository work:

- [PR #1089 — Kerr-like oblate wormhole and smooth two-ended rotation](https://github.com/fabianleonaressi95/theorem/pull/1089).
- [PR #1090 — two-ended Komar charges and axial orientation](https://github.com/fabianleonaressi95/theorem/pull/1090).

The established scope of that work is:

1. A signed throat coordinate \(\ell\) describes two asymptotic ends.
2. The Kerr-like/Teo–Morris–Thorne family has independent oblateness and angular-momentum parameters; it is not the vacuum Kerr solution.
3. The smooth two-ended dragging profile \(\Omega(\ell)\) and the effective anisotropic source are derived within the stated model.
4. With one global axial Killing field and outward normals at both ends, the Komar charges have opposite reported signs:
   \[
   J_K^{(+)}=+J_{\rm ADM},\qquad
   J_K^{(-)}=-J_{\rm ADM}.
   \]
5. The sign difference is an orientation/end-normalization statement. It is **not** a proof of two opposite intrinsic spins.
6. The ZAMO-frame effective source is locally even under the corresponding sheet exchange in the audited model. The vanishing Komar volume density is consistent with the two-ended charge balance.

The throat at \(\ell=0\) is the central gluing region of the PSU–Anti-Twin interpretation. Any quantum extension must inherit the actual metric, tetrad, spin connection and boundary data of this model; it must not replace them with a generic Schwarzschild or vacuum-Kerr picture.

**Important boundary:** the effective source in the Kerr-like model has not thereby been identified with microscopic PSU matter. A microscopic derivation remains open.

## 3. Black-to-white transitions in LQG and spin foams

### 3.1 Haggard–Rovelli (2015)

Haggard and Rovelli proposed black-to-white-hole tunnelling in *Black hole fireworks: quantum-gravity effects outside the horizon spark black to white hole tunneling*.

- arXiv: [1407.0989](https://arxiv.org/abs/1407.0989)
- Published: *Physical Review D* 92, 104020 (2015).
- DOI: [10.1103/PhysRevD.92.104020](https://doi.org/10.1103/PhysRevD.92.104020)

This is a proposal for a quantum transition between trapped and anti-trapped regions. It motivates the possibility that quantum-gravity effects influence a finite region near and outside the horizon. It does not derive the PSU throat or its source.

### 3.2 Han–Rovelli–Soltani (2023)

*Geometry of the black-to-white hole transition within a single asymptotic region*.

- [Physical Review D 107, 064011 (2023)](https://doi.org/10.1103/PhysRevD.107.064011)
- [arXiv:2302.03872](https://arxiv.org/abs/2302.03872)

The authors give an explicit Lorentzian metric interpolating between black- and white-hole horizons in one asymptotic region, with a quantum region treated using loop-quantum-cosmology techniques. This supplies a useful geometric comparison, but it is not the same metric as the repository's rotating two-ended Kerr-like wormhole.

### 3.3 Han–Qu–Zhang (2024): the closest spin-foam precedent

*Spin foam amplitude of the black-to-white hole transition*.

- [Physical Review D 110, 124055 (2024)](https://doi.org/10.1103/PhysRevD.110.124055)
- [arXiv:2404.02796](https://arxiv.org/abs/2404.02796)

The paper constructs a spin-foam transition amplitude on a 2-complex with 56 vertices. It uses semiclassical boundary states built from Thiemann complexifier coherent states and considers both triad orientations, \(e_i^a\) and \(-e_i^a\), which induce the same intrinsic boundary metric. The boundary state is treated as a superposition of orientation sectors. Their numerical complex-critical-point analysis finds dominance of contributions allowing an orientation change in the studied regime.

This is the most direct precedent for asking whether an orientation-changing amplitude can participate in a black-to-white transition. It does **not** establish that the PSU–Anti-Twin exchange is the same process, and its numerical result is not a universal theorem about all spin foams.

## 4. LQG variables and the quaternion connection

In the canonical real-variable formulation, the basic fields are the Ashtekar–Barbero connection and densitized triad,

[
A_a^i=\Gamma_a^i+\gamma K_a^i,
\qquad E^a_i,
]

up to convention-dependent signs for \(K\). Here \(\Gamma\) is the spin connection compatible with the triad and \(\gamma\) is the Barbero–Immirzi parameter.

The intrinsic spatial metric is reconstructed from the co-triad:

[
q_{ab}=e_a^i e_b^j\delta_{ij}.
]

Consequently,

[
e_a^i\mapsto -e_a^i
\quad\Longrightarrow\quad
q_{ab}\mapsto q_{ab},
\qquad
\det(e)\mapsto-\det(e)
\quad (3\text{ spatial dimensions}).
]

Thus the metric does not record the sign of the triad orientation. The oriented triad contains additional information.

### 4.1 Why unit quaternions appear

The group of unit quaternions is isomorphic to \(SU(2)\):

[
q=a+bi+cj+dk,\qquad
a^2+b^2+c^2+d^2=1,
]

with \(i^2=j^2=k^2=ijk=-1\).

The double cover \(SU(2)\to SO(3)\) gives

[
q(2\pi)=-1,\qquad q(4\pi)=+1.
]

For an \(SU(2)\) holonomy along an oriented edge \(e\),

[
h_e[A]=\mathcal P\exp\left(\int_e A\right)\in SU(2),
]

we may use a unit quaternion \(q_e\) as an equivalent representation. Reversing the path gives

[
h_{e^{-1}}=h_e^{-1},
\qquad q_{e^{-1}}=q_e^{-1}=\overline{q_e}.
]

This is a precise connection between path orientation and quaternionic inversion.

### 4.2 The crucial non-identification

The triad inversion \(e\mapsto-e\) in three dimensions has determinant \(-1\). It is not a proper rotation in \(SO(3)\), and therefore it is not represented by an ordinary element of \(SU(2)\) alone.

Keep separate:

- reversal of an edge/path: \(h\mapsto h^{-1}\);
- a proper frame rotation: \(h\mapsto g h g^{-1}\);
- reversal of triad orientation: \(e\mapsto-e\), an orientation-sector change;
- exchange of PSU and Anti-Twin sheets: a map on the full two-sector data.

A quaternionic formula for the last two operations must be derived from the tetrad and connection. It must not be postulated by identifying triad inversion with quaternion conjugation.

### 4.3 Lorentzian spin foam versus quaternionic boundary data

The Lorentzian EPRL/FK setting uses representations of \(SL(2,\mathbb C)\) in the bulk, while \(SU(2)\) appears in the canonical/boundary data and simplicity-constraint reduction. Unit quaternions therefore represent the \(SU(2)\) subgroup or boundary holonomies; they do not replace the full Lorentzian \(SL(2,\mathbb C)\) data.

A key reference is Speziale–Wieland, *Twistorial structure of loop-gravity transition amplitudes*, *Phys. Rev. D* 86, 124023 (2012), [DOI:10.1103/PhysRevD.86.124023](https://doi.org/10.1103/PhysRevD.86.124023), [arXiv:1207.6348](https://arxiv.org/abs/1207.6348).

## 5. Proposed PSU–Anti-Twin spin-foam construction

Let \(\mathcal C_+\) and \(\mathcal C_-\) be two oriented 2-complex sectors, with a common interface subcomplex \(\Sigma_0\) representing the throat:

[
\mathcal C_{\rm PSU}=\mathcal C_+\cup_{\Sigma_0}\mathcal C_-.
]

A schematic amplitude is

[
Z_{\rm PSU}
=
\sum_{\{j_f,i_e\}}
A_+(j,i)\,
A_{\Sigma_0}(j,i)\,
A_-(j,i).
]

This expression is only a factorization ansatz. A valid EPRL amplitude requires a specified oriented 2-complex, face representations, edge intertwiners, vertex amplitudes, boundary states, gauge treatment and convergence/regularization choices.

The sheet exchange inherited from the PSU model is

[
J:(\ell,\Omega,v,+)\mapsto
(-\ell,-\Omega,63-v,-).
]

The discrete label \(v\mapsto63-v\) belongs to the existing 64-state Anti-Twin convention; it is not automatically an LQG spin label.

The first test is whether the full boundary data and amplitude obey

[
Z_{\rm PSU}[J\mathcal C]
\stackrel{?}{=}Z_{\rm PSU}[\mathcal C].
]

If not, define an exchange defect

[
\mathcal A_J=
Z_{\rm PSU}[J\mathcal C]-Z_{\rm PSU}[\mathcal C].
]

A nonzero defect must then be classified: physical orientation-changing contribution, boundary-state asymmetry, gauge/convention effect, or discretization artifact. It is not automatically a new energy source.

### 5.1 Required derivation sequence

1. Recover the exact Kerr-like metric and choose a regular tetrad on both sides of the throat.
2. Compute the co-triad, determinant/orientation, spin connection and Lorentzian holonomies.
3. Fix the global axial Killing convention and reproduce the two-ended Komar signs.
4. Specify the sheet-exchange map on tetrads, connection, boundary normals and edge orientations.
5. Reduce boundary holonomies to \(SU(2)\) where justified and encode them by unit quaternions.
6. Construct a genuine Lorentzian EPRL-type 2-complex with coherent boundary data derived from the continuum geometry.
7. Compute orientation-preserving and orientation-changing contributions separately.
8. Test refinement/stability before interpreting any spectral or vacuum-energy difference.

## 6. Möbiusons, soap films, Vesica Piscis and trifase

These structures are included as comparison models for orientation, interfaces, equilibrium and defects. They are not interchangeable physical systems.

### 6.1 Möbiusons in chiral nematic liquid crystals

Zhao, Tai, Wu and Smalyukh, *Liquid crystal defect structures with Möbius strip topology*, *Nature Physics* 19, 451–459 (2023), [DOI:10.1038/s41567-022-01851-1](https://doi.org/10.1038/s41567-022-01851-1).

The experiment concerns nonpolar chiral liquid crystals in which twist domain walls co-self-assemble with vortices into localized structures with Möbius-strip topology. For a nematic director, \(\mathbf n\sim-\mathbf n\), and the order-parameter space is \(\mathbb{RP}^2\), with

[
\pi_1(\mathbb{RP}^2)=\mathbb Z_2.
]

This provides a concrete example of topological orientational defects. It does not prove a \(\mathbb Z_2\) holonomy in Q6 or in the PSU throat.

### 6.2 Soap films and Plateau laws

For a soap film with surface tension \(\gamma\), the leading surface energy is

[
E_{\rm surf}=\gamma A.
]

Equal-tension films meet three at a time at angles of \(120^\circ\); four Plateau borders meet at the tetrahedral angle \(\arccos(-1/3)\approx109.47^\circ\). For a single spherical interface, Young–Laplace gives \(\Delta p=2\gamma/R\); a thin soap bubble has two interfaces and hence \(\Delta p=4\gamma/R\), under the ideal spherical assumptions.

These are variational and force-balance laws for material interfaces. They are not gravitational field equations. The useful comparison is the mathematics of a gluing interface and its equilibrium conditions.

### 6.3 Vesica Piscis

For two equal circles of radius \(R\), with centers separated by \(R\), choose centers \((-R/2,0)\) and \((R/2,0)\). Their intersections are

[
P_\pm=\left(0,\pm\frac{\sqrt3}{2}R\right).
]

The resulting equilateral-triangle geometry contains angles \(60^\circ\) and \(120^\circ\). This is an exact Euclidean construction, not a derivation of soap-film equilibrium or of the PSU throat.

### 6.4 Trifase vector balance

Three equal phasors separated by \(120^\circ\) satisfy

[
1+e^{2\pi i/3}+e^{4\pi i/3}=0.
]

The same vector-balance pattern appears in equal-tension Plateau junctions. The algebraic identity is shared; the physical quantities and governing principles differ.

## 7. Q6, Fano, Möbius transport and the limits of the discrete bridge

The standard Q6 object in this repository is the 2-skeleton of the 6-cube:

- 64 vertices;
- 192 edges;
- 240 square 2-cells;
- simply connected;
- \(H_2\cong\mathbb Z^{111}\).

It is not itself a four-dimensional triangulation or an EPRL spin foam. A spin-foam application needs a legitimate four-dimensional triangulation (or suitable cellular decomposition), its dual 2-complex, admissible boundary data and the corresponding incidence/orientation conventions.

Q6 may serve as an auxiliary boundary graph, finite state carrier or combinatorial test bed, but a map to a 4D spin-foam complex must be constructed and checked. Do not identify Q6's 111-dimensional second homology with a spin-foam state count or a physical mode count without a proved map.

The current repository also contains substantial Q6/Fano and Möbius-related work. Relevant anchors include:

- [PR #1952 — Q6–Fano–Heawood cellular-sheaf bridge](https://github.com/fabianleonaressi95/theorem/pull/1952).
- [PR #1953 — Q6–Vesica–Jessen quadratic-moment and median audit](https://github.com/fabianleonaressi95/theorem/pull/1953).
- [PR #1575 — T253 Möbius meridian equivariant transport](https://github.com/fabianleonaressi95/theorem/pull/1575) (retain its precise result and obstruction; do not generalize it into a global spin-foam theorem).

Adiprasito's theorem 9.2 and Julius Giesler's Möbius-related work belong in the structural/topological literature layer. Their exact statements, versions and hypotheses must be pinned in a dedicated bibliography before asserting that either implies a PSU, LQG or energy result. They are not, by themselves, sources of a black-to-white amplitude or vacuum energy.

## 8. What is established, proposed and open

| Claim | Status |
|---|---|
| Kerr-like two-ended metric and smooth rotation in the cited model | Existing repository derivation; not vacuum Kerr |
| Opposite two-ended Komar signs with one global axial convention | Existing repository derivation; orientation convention, not intrinsic anti-spin |
| Black-to-white tunnelling as a proposed quantum-gravity scenario | Published literature |
| 56-vertex spin-foam calculation including both triad orientations | Published numerical study; result limited to its model/regime |
| \(SU(2)\) unit-quaternion representation | Exact group-theoretic identity |
| Path reversal gives inverse holonomy | Exact connection/holonomy identity |
| Triad inversion equals quaternion conjugation | **False as a general identification** |
| PSU throat is an EPRL spin-foam interface | Open construction |
| Anti-Twin exchange is a symmetry of the PSU spin-foam amplitude | Open test |
| Möbiuson \(\mathbb Z_2\) defect is the PSU sheet-exchange class | Open; no identification asserted |
| Vesica geometry derives Plateau's law | Not claimed |
| Q6 standard 2-skeleton is already a 4D spin foam | False |
| A finite PSU vacuum-energy difference follows from orientation exchange | Open; requires a defined operator, regularization and calculation |

## 9. Immediate research tasks

### T1 — Continuum tetrad audit
Recover the exact metric functions from the existing Kerr-like branch and derive a regular tetrad and spin connection on both sheets. Record the determinant sign, frame convention, throat regularity and Komar normalization.

### T2 — Quaternionic holonomy audit
Compute edge holonomies from the derived connection. Check inverse-path, gauge-conjugation and sheet-exchange laws separately. Do not infer triad parity from quaternion conjugation.

### T3 — Boundary-state construction
Choose a boundary graph adapted to the throat, derive coherent-state labels from the continuum geometry and state precisely which orientation sectors are superposed.

### T4 — Lorentzian spin-foam amplitude
Construct the dual 2-complex and EPRL data. Begin with the smallest nontrivial complex that preserves the required boundary and orientation information; compare with the 56-vertex black-to-white precedent.

### T5 — Geometric comparison atlas
Put Vesica, Plateau junction, Möbiuson, two-sheet throat and spin-foam interface in one comparison table, recording for each: underlying space, field/order parameter, energy or amplitude, symmetry, orientation data and invariant.

### T6 — Discrete compatibility
Only after T1–T4, test whether Q6/Fano/Möbius transport can encode part of the boundary data. Prove the chain map and equivariance properties needed; preserve known obstructions.

### T7 — Spectral and vacuum-energy question
Only after a well-defined self-adjoint operator or amplitude-derived observable exists, compare the two orientation sectors. State the regulator, subtraction prescription and physical observable. Do not insert a phenomenological factor such as \(10^{-122}\) by hand.

## 10. Epistemic policy

Use the repository labels:

- **PROVED / EXACT_CERTIFICATE** for exact derivations and executable finite audits;
- **NUMERIC** for computed numerical evidence with parameters and precision stated;
- **CONDITIONAL** for results depending on a stated ansatz or model;
- **OPEN** for unconstructed or unverified bridges.

No new physical identification is asserted by this synthesis. The intended contribution is a traceable programme connecting existing classical PSU work to established LQG/spin-foam methods, while keeping the orientation, topology, quaternionic gauge data and physical dynamics logically distinct.
