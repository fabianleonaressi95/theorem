# T176 — Two-Sheet Configuration Geometry (PSU / Anti-Twin)

Status: PROGRAM CARD — definitions and structural requirements only.
Nothing in this card is proved beyond finite combinatorial identities
already certified elsewhere (T173, T174). No continuum dynamics,
wormhole, mass formula or symmetry-beyond-Z2 is claimed.

## 1. Motivation and scope

T174 proved the antipodal grading transports through the discrete
gradient (`d0 P_v = A1 d0`) and acts as the central `-I` gauge
transformation `U -> -U` on SU(2) links, leaving plaquette holonomies
and the Wilson action invariant. T175 recorded that the central Z2 is a
gauge redundancy on all gauge-invariant observables — it cannot by
itself produce superselection sectors.

The remaining program question is whether a *two-sheet* structure
(common + relative sectors) can be built on top of that redundancy.
This card fixes the mathematical objects needed before any dynamics
is attempted. It follows the Arnold (1966) viewpoint: ideal fluid
evolution = geodesic motion on a group of volume-preserving
diffeomorphisms with the L2 kinetic metric; the analogue for two
sheets separated by an interface is a *groupoid* of diffeomorphism
pairs respecting the interface (Izosimov–Khesin direction).

## 2. Objects

Let `M` be a closed oriented 3-manifold (continuum target; on Q6 the
finite proxy is the 2-skeleton cellulation). Let `Sigma subset M` be
a closed embedded surface splitting `M = M_- cup M_+`.

**Configuration groupoid.**
`G_AT = { (eta_-, eta_+) in Diff(M_-) x Diff(M_+) :
          eta_-(x) and eta_+(x) induce the same map on Sigma up to
the prescribed interface identification }`.

The matching relation `~` on `Sigma` is part of the data — it is NOT
automatically "equality of boundary values"; orientation reversal,
normal-flip and throat degrees of freedom must be specified before
this is well-defined. This is open obligation O1.

**Two-sheet fields.** On each sheet:
`g^pm = g^c +- g^r` (metric-like), `u^pm` (velocity-like), with
`u^c = (u_+ + u_-)/2`, `u^r = (u_+ - u_-)/2`. Sheet exchange acts as
`J_AT: (g^c, g^r) -> (g^c, -g^r)`, i.e. the Z2 grading of T174
lifted to the relative sector.

**Kinetic metric.** `E = 1/2 sum_pm int_{M_pm} |u^pm|^2 dV_pm`.
Euler-Arnold equations on `G_AT` are the formal geodesic equations
of this metric; their derivation with interface terms is obligation O2.

## 3. Relation to T173 spectral sectors

The exact/coexact Hodge sectors at lambda = 12/7 (dim 6) and
24/13 (dim 15) diagonalize M0 and L0 simultaneously (Bose-Mesner
polynomials in the H(6,2) adjacency). They are candidate *channels*
for the common/relative decomposition:

`u = sum_k u_k`, `u_k^pm = u_k^c +- u_k^r`.

WARNING: T173 sectors are properties of the discrete pencil; they do
NOT yet correspond to physical sheets. Any identification requires an
explicit map from Q6 cells to `M_pm`/`Sigma` and a proof that the
decomposition commutes with the dynamics — currently absent (O3).

## 4. Interface conditions

Candidate junction conditions on `Sigma` (to be derived, not assumed):

- continuity of the induced metric: `a_+(0) = a_-(0) = a_0`;
- mirror matching of normal derivatives: `a'_+(0) = -a'_-(0)`;
- continuity of extrinsic curvature jump related to surface stress —
  NOT implied by radius continuity alone (a delta-layer could hide
  in K_jump); must be checked (O4).

The Vesica-Piscis picture (two disks = two sheets, lens = throat,
endpoints = pinch sections) is a *geometric mnemonic*, not a theorem.
Its testable content reduces to: does the energy-excess Gramian `G_n`
(evaluated on full eigenspaces by `audit_q6_feec_energy_excess_spectra`)
distinguish the two sheets, or is it sector-isotropic? See T173
follow-up card for the numerical state.

## 5. Obligations (work queue)

- O1: define `G_AT` precisely — object, morphisms, composition,
  interface relation `~`; prove it is a groupoid (or find the
  obstruction).
- O2: derive two-sheet Euler-Arnold equations; check energy
  conservation and flux balance across `Sigma`.
- O3: construct the finite Q6 analogue of `G_AT` on the 2-skeleton
  and prove the common/relative decomposition commutes with `d0`,
  `d0^dagger`, `P_v`, `A1`.
- O4: junction conditions — derive from a variational principle,
  verify absence of surface-layer distributions.
- O5: only after O1-O4: add Cartan data `(e^pm, omega^pm)`, torsion
  `T^pm`, curvature `R^pm`, and an action `S_EC + S_fluid + S_Sigma`;
  count degrees of freedom to avoid double counting.

## 6. What this card does NOT claim

- No wormhole solution is asserted or implied.
- The `Z2` central gauge redundancy (T175) is not reinterpreted as a
  physical two-sheet symmetry; `J_AT` is a *candidate* grading on
  relative-sector observables, unproved.
- Arnold hydrodynamics supplies the *method* (geodesic formulation,
  group(oid) structure), not the physics.
