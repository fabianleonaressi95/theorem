# PSU–Anti-Twin: theoretical dependency chain — literature audit

Date: 2026-12-07. Companion to `theorems/T176-q6-two-sheet-configuration-geometry.md`.
Three epistemic levels are kept strictly separate:
**(L1)** results proved in the literature; **(L2)** tools transferable
to our model with declared modifications; **(L3)** PSU–Anti-Twin
hypotheses still to be proved. No analogy is promoted to a theorem.

## A. Geometric dynamics (L1)

1. **V. I. Arnold**, "Sur la géométrie différentielle des groupes de
   Lie de dimension infinie et ses applications à l'hydrodynamique
   des fluides parfaits", *Annales de l'Institut Fourier* **16**
   (1966), 319–361. DOI: 10.5802/aif.233. Page range verified
   against the Numdam record (319–361, not 329–361).
   Content: Euler equation = geodesic on SDiff(M) with right-invariant
   L² metric. L1 for single-domain incompressible flow.

2. **D. G. Ebin and J. E. Marsden**, "Groups of diffeomorphisms and
   the motion of an incompressible fluid", *Annals of Mathematics*
   **92** (1970), 102–163.
   Content: analytic foundation — Sobolev completions, existence and
   uniqueness, manifolds with boundary. L1.

3. **D. D. Holm, J. E. Marsden and T. S. Ratiu**, "The
   Euler–Poincaré equations and semidirect products with applications
   to continuum theories", *Advances in Mathematics* **137** (1998),
   1–81. DOI: 10.1006/aima.1998.1721.
   Content: Euler–Poincaré reduction, semidirect products for
   advected quantities. L1; the semidirect structure for our relative
   sector is L3 (must be derived from actual symmetries).

## B. Interface dynamics — the closest existing model (L1/L2)

4. **A. Izosimov and B. Khesin**, "Vortex sheets and diffeomorphism
   groupoids", *Advances in Mathematics* **338** (2018), 447–501.
   DOI: 10.1016/j.aim.2018.09.015; arXiv:1705.01603v2 (verified
   2026-12-07).
   Content: groupoid of pairs of volume-preserving diffeomorphisms
   with common interface; one-sided invariant L² metric; geodesic
   flow gives bulk Euler + interface equation; Hamiltonian structure
   on the Lie algebroid dual; general Euler–Arnold framework for
   groupoids.
   Matching condition: `u⁺·n = u⁻·n` on the vortex sheet Γ
   (tangential jump allowed). **For PSU–Anti-Twin this is L2**: the
   groupoid *pattern* transfers, the specific matching relation is a
   modelling choice (T176 obligation O1).

## C. Cartan geometry and junctions (L1)

5. **W. Israel**, "Singular hypersurfaces and thin shells in general
   relativity", *Nuovo Cimento B* **44** (1966), 1–14.
   Content: extrinsic-curvature jump `[K_ij]` ↔ surface stress
   `S_ij = -(8πG)⁻¹([K_ij] - h_ij[K])` (GR conventions). L1 for GR;
   for first-order Cartan actions junction conditions must be
   re-derived by variation (L2 transfer).

6. **V. Tecchiolli**, "On the Mathematics of Coframe Formalism and
   Einstein–Cartan Theory — A Brief Review", *Universe* **5**(10),
   206 (2019). DOI: 10.3390/universe5100206.
   Content: coframe `e^a`, spin connection `ω^{ab}` as independent
   variables; `T^a = de^a + ω^a{}_b ∧ e^b`,
   `R^a{}_b = dω^a{}_b + ω^a{}_c ∧ ω^c{}_b`; torsion algebraically
   tied to spin in standard EC — propagating torsion needs extra
   terms. L1 background; the two-sheet extension is L3.

7. **M. S. Morris and K. S. Thorne**, "Wormholes in spacetime and
   their use for interstellar travel", *American Journal of Physics*
   **56**(5) (1988), 395–412. DOI: 10.1119/1.15618.
   Content: static spherically symmetric ansatz
   `ds² = -e^{2Φ}dt² + dr²/(1-b(r)/r) + r²dΩ²`; throat `b(r₀)=r₀`;
   flare-out `b'(r₀) < 1`. L1 as geometry; NOT a stability or
   existence result for our model (L3).

8. **M. R. Mehdizadeh and A. H. Ziaie**, "Wormhole solutions in
   Einstein–Cartan theory", *Physical Review D* **95**, 064049
   (2017). DOI: 10.1103/PhysRevD.95.064049.
   Content: exact wormhole family with Weyssenhoff spin fluid and
   anisotropic matter; energy conditions studied. L1 existence
   family; comparison benchmark for our junction conditions.

9. **K. A. Bronnikov and A. M. Galiakhmetov**, "Wormholes without
   exotic matter in Einstein–Cartan theory", *Gravitation and
   Cosmology* **21** (2015), 157–163. DOI: 10.1134/S0202289315020057.
   Content: scalar-field nonminimal coupling sourcing torsion;
   avoids exotic matter in the usual sense. L1/L2 benchmark.

10. **N. Morawetz**, "Consistent solution of Einstein–Cartan
    equations with torsion outside matter", *Classical and Quantum
    Gravity* **38**, 205003 (2021). DOI: 10.1088/1361-6382/ac2417.
    Content: torsion not confined to matter sources. L1; assumptions
    are specific — read before reuse.

## D. Bimetric gravity caution (L1 for the constraint, L3 for us)

11. **S. F. Hassan and R. A. Rosen**, "Bimetric Gravity from
    Ghost-free Massive Gravity", *JHEP* 02 (2012) 126;
    **S. F. Hassan and M. Kocic**, "On the local structure of
    spacetime in ghost-free bimetric theory and massive gravity",
    *JHEP* 05 (2018) 099. DOI: 10.1007/JHEP05(2018)099.
    Content: two dynamical Lorentzian metrics require causal-cone
    compatibility for well-posed evolution. For `g^± = g^c ± g^r`
    this is a *necessary check* (T176 §7) — the interaction
    potential itself is NOT adopted.

## E. Discrete realization — FEEC (L1 for the method)

12. **D. N. Arnold, R. S. Falk and R. Winther**, "Finite element
    exterior calculus, homological techniques, and applications",
    *Acta Numerica* **15** (2006), 1–155. DOI: 10.1017/S0962492906410010.

13. **D. N. Arnold, R. S. Falk and R. Winther**, "Finite element
    exterior calculus: from Hodge theory to numerical stability",
    *Bulletin of the AMS* **47** (2010), 281–354. DOI: 10.1090/S0273-0979-10-01278-4.
    Content: cochain projections commuting with `d`, bounded
    cochain projections, Hodge stability. NOTE: D. N. Arnold ≠
    V. I. Arnold — different mathematicians, different fields.
    L1 method; applied to Q6 via our own `assemble_l2_masses`
    (stratified convention — NOT the flat-cube `G^{⊗6}` Whitney
    convention; the two mass matrices differ, verified numerically
    in T173/T177 work).

## E2. Association schemes and combinatorial spectra (for T173/T177)

14. **E. Bannai and T. Itō**, *Algebraic Combinatorics I:
    Association Schemes*, Benjamin/Cummings (1984).
    Content: Bose–Mesner algebras, primitive idempotents,
    P/Q-polynomial schemes, Hamming schemes. The vertex-side
    statement M0, L0 ∈ BM(H(6,2)) is exactly this theory; the
    EDGE-side object G_n = f_n(A1) is numerically in the commutant
    of the subgroup generated by the signed lifts. The relators may
    leave diagonal signs, so this subgroup is not yet identified with
    Aut(Q6); do not identify it with the vertex Bose–Mesner algebra.

15. **P. Delsarte**, "An algebraic approach to the association
    schemes of coding theory", Philips Research Reports Supplements
    (1973). Root of the spectral-distribution viewpoint used for
    the sector fractions f_λ(n).

16. **D. Horak and J. Jost**, "Spectra of combinatorial Laplace
    operators on simplicial complexes", *Advances in Mathematics*
    **244** (2013), 303–336. DOI: 10.1016/j.aim.2013.05.007.
    Content: how combinatorial structure reflects in Hodge/Laplace
    spectra — framework for the A1 spectral analysis.

17. **L.-H. Lim**, "Hodge Laplacians on graphs", *SIAM Review*
    **62**(3) (2020), 685–715. DOI: 10.1137/18M1223101.
    Content: matrix identities, cohomology, Hodge decomposition —
    readable bridge between our exact/coexact split and standard
    Hodge theory.

18. **X. Jiang, L.-H. Lim, Y. Yao and Y. Ye**, "Statistical ranking
    and combinatorial Hodge theory", *Mathematical Programming*
    **127** (2011), 203–244. DOI: 10.1007/s10107-010-0419-x.
    Content: exact/coexact/harmonic flow decomposition — direct
    analogue of our edge-sector split.

## F. Internal certified anchors (repo)

- T173: vertex-sector spectral theorem, `M0,L0 ∈ BM(H(6,2))` —
  `M0=(A²+20A+114I)/72`, `L0=(−A²−5A+66I)/6`, exact Fraction
  certificate; seven sectors `V_k`, `dim C(6,k)`.
- T174: antipodal intertwining `d0 P_v = A1 d0`, SU(2) central gauge
  `U→−U`, plaquette/Wilson invariance (Monte Carlo, 256 configs).
- T175: Wilson action/partition card; `b1=0` exact (ranks 63/129);
  MCMC benchmarks vs strong-coupling.
- T177: FEEC energy excess `G_n` sector-isotropic on all 11 full edge
  eigenspaces (n=2,3,4); generator-wise signed covariance holds.
  The exact Aut(Q6) lift remains open — see T177.
- T176: this framework card.

## G. What the literature does NOT contain (gap statement)

No published work found that combines: two Lorentzian sheets with an
independent Cartan connection each + a groupoid dynamics à la IK +
a discrete Hodge–Whitney realization + the Q6 spectral sector
structure. Closest single components: IK (interface dynamics),
Mehdizadeh–Ziaie (EC wormhole), Hassan–Kocic (bimetric causality),
AFW (FEEC). The combination is the open research problem — novelty
claims must wait for O1–O6 in T176.
