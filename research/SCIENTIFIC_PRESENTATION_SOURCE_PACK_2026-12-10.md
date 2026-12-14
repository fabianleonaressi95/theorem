# Scientific presentation source pack — Q6 / RGS / PSU / Jitterbug / Chow

**Snapshot date:** 2026-12-10  
**Purpose:** canonical source brief for a Canva-importable scientific presentation.  
**Rule:** this file is an editorial index, not a new theorem. All claims below remain subordinate to the cited theorem cards, audit reports, scripts and tests.

## 0. Repository recovery and scope

The previous suggested path `docs/research/UNIFIED_LAWS_REGISTER.md` returned 404 on `main`; it is not used as evidence. The checked repository contains:
- `theorems/`: 419 directory entries, including numbered theorem cards and supporting material;
- `research/`: 359 entries, including Q6, RGS, PSU, Jitterbug, Chow/Kodaira and metro dossiers;
- `docs/research/`: 38 entries, including Kernel64, RGS ideal and Vesica bridges.
- `research/PSU_MASTER_REGISTER_2026-12-07.md` is the current recovered PSU/Anti-Twin register.
- `research/Q6_UNIFIED_DEPENDENCY_GRAPH.md` is a cross-program dependency map (snapshot 2026-12-03), but it is not a substitute for rechecking later cards.
- The canonical all-laws register was not found at the previously quoted path. This presentation therefore uses the theorem-card corpus and the two extant registers above, and must not imply that every card in the repository has been individually re-proved in this pass.

## 1. Editorial status vocabulary

Use these labels exactly:
- **PROVED** — a mathematical statement with proof under stated hypotheses.
- **EXACT_CERTIFICATE** — finite exact integer/rational/algebraic computation with reproducible certificate.
- **NUMERIC** — finite numerical audit; not an exact theorem and not a continuum result.
- **CONDITIONAL** — valid only under explicitly stated assumptions/model branch.
- **OPEN** — conjecture, missing construction, missing proof, or unverified interpretation.

Do not turn thematic alignment into a theorem. Do not equate finite Q6 combinatorics with a physical spacetime model.

## 2. Scientific map — main families to present

### A. Q6 combinatorial and cellular backbone

The carrier is the 2-skeleton of the six-dimensional cubical hypercube, not the flag complex:
`f(Q_6)=(64,192,240,160,60,12,1)`.
The 2-skeleton has `(f0,f1,f2)=(64,192,240)`, Euler characteristic 112, and Betti numbers `(b0,b1,b2)=(1,0,111)`. The full cube is contractible. The cubical boundary matrices satisfy `d²=0`; ranks include `rank d1=63, rank d2=129, rank d3=111, rank d4=49, rank d5=11, rank d6=1`. The graph cycle rank is 129. The flag/clique complex is only the graph because Q6 has no triangles.

Sources: `theorems/T197-q6-cubical-complex-hodge.md`, `theorems/T202-q6-cup-product.md`, `research/Q6_CUBICAL_CHAIN_COMPLEX_AUDIT_2026-11-27.md`.

**Presentation caveat:** the number 111 is (b_2) of the 2-skeleton; it is not the Betti number of the full 6-cube.

### B. Walsh / hexagram sectors and symmetry

The coordinate splitting is
`64 = 1 + 7 + 7 + 49`: constant, rep-only, sign-only, and mixed rep×sign sectors. T199 verifies the four ANOVA sectors are invariant under the effective embedded-carrier symmetry group (B_3) of order 48, but they are not irreducible isotypic summands: (B_3) has no 7-dimensional irrep. The true representation decomposition has smaller irreducibles and multiplicities. T201 proves the 49-dimensional `ker d3` is **not** the same space as the 49-dimensional mixed sector; after the correct signed action is used, they share exactly one 6-dimensional constituent (multiplicity one, parity twist). Do not merge the two 49-spaces.

Sources: `theorems/T199-q6-symmetry-representation.md`, `theorems/T201-q6-kernel-mixed-identification.md`, `research/Q6_AFFINE_WALSH_MIXING_THEOREM_2026-11-24.md`.

### C. Barycentric covariance and gradient response

T068 is a local Euclidean quadrature theorem on a nondegenerate planar triangle:
[
\Sigma_F=\frac1{12}\sum_i(v_i-c_F)(v_i-c_F)^T,
\quad
\int_Fg=A_Fg(c_F)+\frac{A_F}{2}D^2g(c_F):\Sigma_F+R_F,
]
with a cubic-derivative remainder bound; exact for degree ≤2 polynomials. It is not automatically a global surface quadrature or a Q6 refinement theorem.

T170/T171 give the finite-landmark exponential-tilt response:
[
p_i(\tau)=\frac{a_i e^{\tau\phi_i}}{\sum_j a_je^{\tau\phi_j}},
\quad c=\sum_i p_iv_i,
\quad \frac{dc}{d\tau}=\operatorname{Cov}_p(v,\phi).
]
For affine potential `phi_i=g·v_i+phi0`,
[
\boxed{\frac{dc}{d\tau}=\Sigma(\tau)g},\qquad
\nabla\Psi=c,\quad \nabla^2\Psi=\Sigma\succeq0.
]
Consequences: positive directional response (g^T\Sigma g\ge0), anisotropic response need not be parallel to (g), and `||Sigma||op <= diameter²/4`. T218 constructs the local susceptibility on the barycentric subdivision of the 6-cube; it does not construct a discrete Hodge star or primal-dual incidence map.

Sources: `theorems/T068-barycentric-covariance-quadrature-law.md`, `theorems/T170-extended-jitterbug-homothetic-barycentric-gradient-law.md`, `theorems/T171-covariance-mediated-barycentric-response-law.md`, `theorems/T218-q6-gradient-barycenter-dual-susceptibility.md`.

### D. FEEC / Whitney transport and energy excess

The FEEC layer uses cochain complexes, Whitney-type mass matrices, commuting prolongations and Hodge operators. State the exact theorem only with its hypotheses: cochain maps commute and the relevant mass maps are isometries. With `R = delta_f I1 - I0 delta_c`,
[
I_1^TA_{1,f}I_1-A_{1,c}=R^TM_{0,f}R\succeq0.
]
On a joint whitened frame (Z=[Z_A Z_B]), the compressed excess is PSD as a full (6\times6) matrix, but its off-diagonal block need not vanish. If mass-isometry hypotheses fail, extra metric-defect and mixed terms must be included. T177 reports finite-refinement numerical isotropy of an energy-excess operator and exact signed-generator relations; do not promote the numerical spectral-polynomial statement to exact arithmetic or a continuum theorem.

Sources: `research/Q6_FEEC_COMMUTING_PROLONGATION.md`, `research/Q6_WHITNEY_HODGE_TRANSPORT_AUDIT_2026-12-04.md`, `theorems/T177-q6-feec-energy-excess-sector-isotropy.md`, `research/Q6_TRACK_B_METRO_ANISOTROPIC_TRIPLETS_INTERFACE_2026-12-10.md` (on PR #1283 branch).

### E. RGS anisotropic triplets

The objects are two archive-defined 3D degree-one cochain sectors (J_A,J_B\in\mathbb R^{188\times3}), not spin triplets. Their Q6 edge frames are (Y_s=Q_{tangent}J_s). After metric whitening, define (H_s=Z_s^TA_1Z_s), (D_s=H_s-\tfrac13\operatorname{tr}(H_s)I), and (C_{AB}=Z_A^TA_1Z_B). Track the joint block:
[
\mathscr H_{AB}=\begin{pmatrix}H_A&C_{AB}\\C_{AB}^T&H_B\end{pmatrix}.
]
Archive replay: source spectra A=(0.5,0.6,0.7), B=(0.8,0.9,1.0); both have `tr(D²)=0.02`; source cross-block norm (5.70\times10^{-16}). At intrinsic Q6 FEEC n=1, metric cross norm 0.0560069, whitened metric cross norm 0.0338662, whitened Hodge cross-energy norm 0.5412309 (relative 0.04017). Thus source decoupling does not imply FEEC Hodge decoupling. Full FEEC symmetry does not make these archived subspaces invariant under the tested B6 or O_h16 generators. This is finite-level replay; no continuum limit.

Sources: `research/RGS_Q6_ANISOTROPIC_TRIPLETS_ACTUAL_ARCHIVE_AUDIT_2026-12-04.md`, `research/RGS_Q6_ANISOTROPIC_TRIPLETS_FEEC_FORMALISM.md`, PR #1283 interface document.

### F. Jitterbug / Q6 angular-radial bridge

T188 establishes the exact graph factorization (Q_6\cong Q_3^{sign}\square Q_3^{rep}), with 96 sign edges and 96 rep edges, and each factor has octahedral automorphism group order 48. The 15 coordinate planes split as 3 ss + 9 sr + 3 rr. The reported relative-curvature energies are numerical: ss 71.4%, sr 25.2%, rr 3.4%; intra-shell energy is strongly shell-dependent. The identification of the eight rep shells with the mechanical Jitterbug configuration sequence remains OPEN.

T190/T191 report a discrete SO(3) Cartan audit: curvature concentrated in ss, torsion in sr; 12 polar-cap faces have holonomy (2\pi/3), about cube body-diagonal axes. This is a finite discrete construction. The developed face-torsion defect is gauge-covariant but is not yet a strict base-point-independent, orientation-odd Burgers vector. Local cap curvature duality is exact in the audited data, while torsion differs.

T192 verifies (dc/d\tau=\Sigma g) numerically on the Q6 carrier; full-carrier covariance is isotropic by sign symmetry. The polar covariance ratio is ((c_o/c_i)^2); the attempted `sqrt(3)` signature is not distinguished.

T193 separates rep grading from metric radius: radii by shell are approximately 0.829, 2.185 (shells 1–3), 2.022 (4–6), and 1.649 (7). The two combinatorial caps are both inner radial levels, not opposite radial poles. Curvature minimum, torsion maximum, anisotropy maximum and metric center do not coincide; there is a transition region, not a unique throat shell.

Sources: `theorems/T188-q6-jitterbug-bridge-angular-radial.md`, `theorems/T190-q6-discrete-cartan-rt.md`, `theorems/T191-q6-defect-identities.md`, `theorems/T192-q6-barycenter-duality-susceptibility.md`, `theorems/T193-q6-radial-map.md`.

### G. Thin-film graph dynamics

T194 defines a conservative graph evolution on 64 Q6 vertices:
[
\dot h_i=\sum_jK_{ij}(\mu_j-\mu_i),\quad \mu_i=V_i+\epsilon h_i.
]
Mass conservation is exact at the scheme level; for connected graph and positive mobility the linear steady state is mobility-independent, (h^*=(c-V)/\epsilon). With (V=\kappa), the formal steady profile is anticorrelated with curvature. Positivity under strong potentials and angular intra-shell structure remain OPEN; the numerical (h^3) run is not a positivity theorem.

Source: `theorems/T194-q6-thin-film-dynamics.md`.

### H. Cubical Hodge, cup product and discrete Maxwell

T197 distinguishes the full contractible cube from the noncontractible 2-skeleton, with (b_2=111). T202 finds the skeleton cohomology cup algebra is trivial in positive degree for degree reasons ((H^1=0), no 4-cells); any richer multiplication must be sought in a bulk/relative complex. T205 builds a bulk-only discrete Maxwell system on the cubical carrier: (B=\delta_1E), Bianchi `delta2 B=0`, Ampère `delta*_2 B=J`; the finite audit reports symmetric PSD operator of rank 129 and solvability for consistent currents. This is a discrete finite model, not an experimentally validated electromagnetic theory or continuum Maxwell limit.

Sources: `theorems/T197-q6-cubical-complex-hodge.md`, `theorems/T202-q6-cup-product.md`, `theorems/T205-kirchhoff-maxwell-bulk.md`.

### I. Lefschetz / torus / AHK / Chow / Kodaira–Spencer

T212 proves the classical Hard Lefschetz ranks on (T^6=(S^1)^6), with Betti vector (1,6,15,20,15,6,1) and `omega=a1a2+a3a4+a5a6`. This is a theorem for the torus, not an automatic theorem for the Q6 2-skeleton.

The Q6 permutohedral bridge distinguishes three objects: (1) Adiprasito's generic face-ring Artinian/socle reductions and métro conditions; (2) Giesler's Kodaira–Spencer/Jacobian/minimal-model hypersurface framework; (3) the toric Chow/cohomology ring of the permutohedral toric variety. The exact ambient restriction Hilbert vector to the ample hypersurface is `(1,57,302,57,1)`; the degree-five AHK functional has 126 orbit-sum coordinates and (D_{\Pi_6}^5=5!\,6^4=155520). The Bergman-spherical Gram/Riesz computation remains OPEN. Batyrev dimensions are exact over the universal coefficient field but must not be conflated with AHK Chow dimensions. Giesler's kernel theorem and infinitesimal Torelli are theorem applications under their own hypotheses; they do not prove the métro or identify the algebras.

Sources: `theorems/T212-torus-lefschetz.md`, `research/Q6_ADIPRASITO_GIESLER_KODAIRA_CHOW_BRIDGE_2026-12-09.md`, `research/Q6_BATYREV_AHK_CANONICAL_MODULE_ANNIHILATOR_2026-12-10.md`, `research/Q6_BATYREV_AHK_QUOTIENT_COMPARISON_2026-12-10.md`, `research/Q6_GIESLER_DEGREE_ONE_EXPLICIT_BASIS_2026-12-10.md`.

### J. Two-sheet relative topology and integral classes

T223–T225 construct a finite two-sheet subdivision target with a shared Johnson graph interface (J(6,3)), 20 vertices, 90 shared diagonals, and an exact relative chain map. T225 certifies
[
H_k(D,A_0;\mathbb Z)=\begin{cases}\mathbb Z^{91}&k=2,\\0&k\ne2.\end{cases}
]
T230 maps the orientation double cover into this relative target and proves a nonzero relative class by an explicit integral chain map/cycle. T231 gives 91 exact integral coordinates and pairing (-60) with the wall cochain. T232 proves the orientation class has divisibility exactly two, its half is primitive, the wall cohomology class is primitive, their pairing is (-30), and the associated index is 30. These are exact finite integral certificates, not a smooth throat, torus quotient, Lorentzian solution, or physical PSU generator identification.

Sources: `theorems/T224-relative-two-sheet-target-chain-map.md`, `theorems/T225-integral-relative-homology-two-sheet.md`, `theorems/T230-orientation-cover-two-sheet-map.md`, `theorems/T231-integral-orientation-class-coordinates.md`, `theorems/T232-orientation-class-divisibility.md`.

### K. Metro / Adiprasito Theorem 9.2

The Track B work distinguishes an exact abstract prefix-complement SDR and derived-neighbourhood interface from the missing geometric realization. The 304-vertex republic and 305 prefix stages are defined, with necessary-condition incidence/link screens. Literal simultaneous ordinary vertex-star identities in one relative triangulation, boundary-trace, terminal-link, actual H0/H1 inclusion gates, and PL recognition remain OPEN. The exact algebraic interface for anisotropic triplets is specified in PR #1283; prefixwise triplet transport is not yet computed.

Sources: `research/Q6_ADIPRASITO_9_2_TWO_TARGETS_AND_GATE_MATRIX_2026-12-09.md`, `research/Q6_RAILWAY_METRO_EXACT_DISTINCTION_2026-12-10.md`, `research/Q6_TRACK_B_GLOBAL_SDR_DERIVED_NEIGHBOURHOOD_2026-12-10.md`, PR #1283.

### L. PSU / Anti-Twin / Einstein–Cartan / teleparallel programme

Canonical working ansatz: two sectors labelled PSU and Anti-Twin, proposed sheet exchange, (l<0) / (l>0), candidate matching surface (l=0), and (g^{\pm}=g^c\pm g^r). Independent coframes and Lorentz connections are retained unless a branch proves otherwise. Sheet exchange, antipodal inversion, spatial rotation, time reversal and charge conjugation are distinct transformations.

Mathematical finite foundations include Q6 two-sheet chain constructions, discrete Cartan holonomy/torsion observables, quaternionic (SU(2)\leftrightarrow SO(3)), and finite FEEC/Maxwell operators. The two-sheet Einstein–Cartan action and throat matching remain a model programme. No current register establishes physical existence of PSU/Anti-Twin, a traversable wormhole, a Lorentzian continuum solution, emergent gravity or empirical detection. Need field equations, metric/coframe, matching data, causal structure, regularity, stability and continuum convergence.

Sources: `research/PSU_MASTER_REGISTER_2026-12-07.md`, `research/PSU_ANTITWIN_EINSTEIN_CARTAN_MAXWELL_SCALAR_THROAT_2026-12-09.md`, `research/PSU_ANTI_TWIN_TWO_SHEET_GEOMETRY_2026-12-07.md`, `research/PSU_NORMAL_BUNDLE_WEITZENBOCK_BRIDGE_2026-12-08.md`, `research/PSU_TELEPARALLEL_KERRLIKE_TORSION_2026-12-07.md`.

### M. Jitterbug mechanics / Vesica / Wyler and fine-structure constant

The repository contains static geometric audits, rigid-body/Jacobian and second-order integrability studies, coil/flux and near-singular quadrature audits, and a nine-loop/Wyler-alpha dossier. These are multiple distinct tracks and must not be collapsed into a single “law”. The mechanical configuration map and some second-order branches remain OPEN or obstructed. The Wyler comparison is numerical: the target inverse-alpha and a computed geometric quantity are close but not equal at the claimed exactness; no exact derivation of the physical fine-structure constant is established.

Sources: `research/JITTERBUG_NINE_LOOP_WYLER_ALPHA_AUDIT_2026-12-04.md`, `research/jitterbug-wyler-nine-loop-covariance.md`, `research/64TG_GRAY_JITTERBUG_HARMONIC_LIFT_2026-12-04.md`, `research/64TG_JITTERBUG_EXACT_INCIDENCE_AND_DYNAMIC_BOUNDARY_2026-11-24.md`, `theorems/T188-q6-jitterbug-bridge-angular-radial.md`.

### N. Other theorem-card corpora that belong in the catalogue

The numbered theorem directory also contains substantial families not reducible to the Q6–PSU narrative:
- T001–T046: Liouville/Bergman, Rumin complexes, analytic torsion, binary icosahedral group (2I), Molien/representation and zeta/determinant calculations.
- T047–T105: Riemann–Cartan/spin, prism/Mosco, icosphere, barycentric covariance, DEC/Stokes, Frank–Burgers, gauge-fluid, holonomy and hexagram-charge laws.
- T106–T169: FDT, Boolean influences, XY/KTHNY, quasicrystal phonon/phason, Dirac/Clifford, Vesica/icosahedral lifts, Frank–Read and discrete mechanics, Q6 spinorial/Lorentzian bridges.
- T170–T205: Jitterbug barycentric response, Q6 holonomy/Cartan/defect, Hodge, Poincaré duality, symmetry, positivity, cup product, Maxwell.
- T206–T239: PSU throat classes, relative torus/orbifold sectors, two-sheet subdivision, orientation cover, integral homology and Borel/Leray–Serre investigations.
- Additional named files in `theorems/` and `research/` include TSMR morphodynamic/fractal equations, 2I/600-cell spectral work, Vesica/Jitterbug kinematic audits, quasicrystal and Green–Kubo/Koopman monitoring, RGS ideal/cochain-sector dossiers and Cartan/Palatini comparisons.

This is a catalogue of research families, not a claim that every file is a proved law. Each individual card must be read before assigning a status.

## 3. Canva presentation architecture (30 slides)

1. Title and central question: what can be proved from a finite geometric carrier?
2. Scientific map: combinatorics → cochains → geometry → dynamics → candidate physics.
3. Q6 as a cubical complex: cell counts and 2-skeleton vs full cube.
4. Cellular chain complex: (d^2=0), ranks, Betti numbers.
5. Walsh/hexagram decomposition (1+7+7+49).
6. Symmetry: invariant grading vs irreducible decomposition (T199).
7. The two 49-spaces: why `ker d3` is not the mixed 49 (T201).
8. Barycentric covariance quadrature (T068).
9. Exponential tilt and gradient–barycenter law (T170/T171).
10. Convex log-partition, susceptibility and anisotropy.
11. Local barycentric-subdivision susceptibility (T218): what it does/does not give.
12. FEEC/Whitney: commuting maps, masses and Hodge energy.
13. Exact FEEC excess identity and the nonzero cross-block possibility.
14. RGS archive-defined anisotropic triplets A/B and whitening.
15. Source decoupling vs FEEC coupling: actual finite replay data.
16. Q6 = Q3(sign) × Q3(rep): combinatorial product.
17. Jitterbug curvature partition 3+9+3 and numerical energy fractions.
18. Cartan split: curvature vs torsion; 2π/3 cap holonomy.
19. Selective cap duality and the caveat on Burgers-vector interpretation.
20. Radial map: rep index is not metric radius; no unique throat.
21. Conservative thin-film graph dynamics and positivity caveat.
22. Hodge and cup product: why the 2-skeleton algebra is limited.
23. Discrete Kirchhoff–Maxwell: finite bulk system, not continuum physics.
24. Hard Lefschetz on (T^6): exact classical torus result.
25. AHK / Chow / Giesler / Kodaira–Spencer: three distinct algebras and exact dimensions.
26. Two-sheet relative target and Johnson interface (J(6,3)).
27. Integral relative homology: (H_2\cong\mathbb Z^{91}).
28. Orientation class: coordinates, divisibility 2, primitive wall class, pairing -30.
29. Adiprasito métro and Track B: exact abstract lemmas vs OPEN geometric gates.
30. PSU/Anti-Twin, Jitterbug/Wyler: hypotheses, evidence, open obligations; final dependency map and status legend.

## 4. Visual and speaker-note rules

- Use an elegant scientific design, dark navy/white with teal and restrained gold; 16:9.
- Every slide: one central claim, one equation or diagram, one “what this means” sentence, one status label.
- Speaker notes must explain variables, hypotheses and scope; do not write marketing copy.
- Draw Q6 as a 6-cube schematic; use block matrices for FEEC; use a two-sheet diagram for the relative target; use a shell chart for T193; use a dependency map for the final slide.
- Use no unverified imagery as evidence.
- Never put a numerical audit under PROVED unless its underlying statement is independently proved.
- Explicitly state that T212 is classical Hard Lefschetz on (T^6), not on the Q6 2-skeleton.
- Explicitly state that the PSU/Anti-Twin interpretation is a model hypothesis, not a physical discovery.
- Explicitly state that the Jitterbug shell/configuration map and exact Wyler derivation remain OPEN.
- Explicitly state that the metro's literal star realization and prefixwise triplet transport remain OPEN.

## 5. Source links

Repository: https://github.com/fabianleonaressi95/theorem  
Theorem cards: https://github.com/fabianleonaressi95/theorem/tree/main/theorems  
Research dossiers: https://github.com/fabianleonaressi95/theorem/tree/main/research  
PR #1283 (Track B anisotropic interface): https://github.com/fabianleonaressi95/theorem/pull/1283
