# Q6 Cartan: factorial ablation design for the 2+2 / Palatini gap

## Purpose

The representative matrix in PRs #730/#732 establishes a nonzero gap for
144 sampled link-generator directions on the configured non-flat background.
It does not identify which discretization choice causes the gap. This note
defines a controlled experiment before changing the pairing implementation.

The factorial outcome is now recorded below. No covariant Stokes identity is claimed.

## Reference quantity

For a 4-cell C=(x; i,j,k,l), the implemented action uses cell-averaged
coframes and a four-face averaged, base-transported curvature. Its link
variation splits as

    K_e[X] = K_e^(e)[X] + K_e^(F)[X].

The target for the 2+2 comparison is K_e^(F), not the total derivative.
The existing implementation differentiates the complete transported
four-face curvature average, including derivatives of the transports
P Omega P^{-1}, and differentiates the 80-term Log polynomial exactly
(up to floating-point arithmetic).

## Four independent binary choices

A three-factor comparison would still confound the derivative of the
base-to-face transport with the other choices. Therefore the controlled
design has four factors, giving a 2^4 factorial family. The original
holonomy-only Alexander–Whitney pairing is retained as a separate baseline.

### P — face placement

- P=AW: lower I-face coframe datum paired with upper complementary J-face
  curvature datum, as in the current Alexander–Whitney-type pairing.
- P=sym: evaluate both complementary placements (lower/upper and
  upper/lower), transport each factor to the same cell base, and take their
  explicitly declared symmetric average.

The symmetric choice is a diagnostic alternative, not presumed canonical.
Orientation signs must be derived from the same ordered cell axes.

### A — curvature sampling

- A=single: one selected complementary J-face per I/J split.
- A=4face: average the four parallel J-faces in the cell, each transported
  to the cell base before averaging.

For both choices, the local face-log derivative is D Log_80(H_f)[dH_f].
The averaging weights are exactly 1/4 for A=4face. No face is silently
omitted; record the exact face keys used by each cell and split.

### B — bivector construction

- B=Whitney: use the existing cubical Whitney face cochain
  B_f = integral_f W_h(E)^a wedge W_h(E)^b.
- B=cell: use the bivector formed from the two cell-averaged coframes
  e_i(C) wedge e_j(C), with the same antisymmetrization convention as the
  Palatini cell action.

The internal-index convention, factor of 1/2 (if any), epsilon tensor,
Lorentz signature factor 1/eta_d, and cell orientation must be made
identical before interpreting a gap. A raw epsilon contraction without
the action's 1/eta_d is not an apples-to-apples comparison.

### T — transport differentiation

- T=frozen: transport each face variation to the cell base with the
  background transport, but do not differentiate that transport.
- T=full: differentiate P Omega P^{-1}, including dP and d(P^{-1}), as
  the implemented Palatini curvature sector does.

T=frozen reproduces the holonomy-only character of the current comparison.
T=full is required for a candidate to match the actual curvature-sector
pullback.

## Required outputs

For each of the 16 (P,A,B,T) configurations and each link-generator case,
emit:

- pairing value;
- Palatini curvature-sector derivative;
- signed residual (Palatini minus pairing);
- absolute residual;
- exact participating cells, faces, and face multiplicities;
- internal normalization/orientation convention;
- decomposition of residual by cell and by I/J split.

The 16 configurations must be evaluated on the *same* links, edge coframes,
varied link, generator, and selected cells. Do not compare maxima from
different subsets as though they were paired observations.

## Validation gates

1. **Identity gate:** when A=4face, B=cell, T=full, and P is the placement
   that reproduces the action's ordered (p,r)/(k,l) contraction, the
   computed expression must equal K_e^(F) to floating-point tolerance.
   This is an implementation cross-check, not an independent theorem.
2. **Normalization gate:** verify the internal epsilon and 1/eta_d factors
   against the derivative of the action term by term on one cell.
3. **Support gate:** for every varied link, compare the selected incident
   4-cells with the full 60-cell derivative and confirm all omitted cells
   have exactly zero directional support.
4. **Gauge gate:** apply a finite vertex gauge transform and verify each
   fully transported candidate is invariant as a scalar contraction.
5. **Flat-background gate:** repeat on identity links. This separates
   structural support/normalization defects from noncommutative background
   effects.
6. **Regression gate:** retain the current 144-case matrix unchanged as
   baseline; do not overwrite or relabel its historical outputs.

## Interpretation rules

- A factor is implicated only if changing that factor alone, with the other
  three held fixed, changes the residual in a reproducible way.
- Interactions matter: if no single-factor change closes the gap but a
  combination does, report the interaction rather than assigning a unique
  cause.
- A zero residual on one background or one link is not a general identity.
- A nonzero residual for the present finite action does not rule out other
  cubical pairings or a continuum limit.
- No discrete covariant Stokes theorem, convergence result, or continuum
  Palatini/Einstein–Cartan equivalence follows from this experiment.

## Current status

**The 16-way factorial audit is now implemented.**

`audits/rgs_q6_cubical_cartan_2_2_factorial_ablation.py` evaluates all
(2^4=16) combinations on the same 24 representative links, six generators
per link, and ten incident 4-cells per link (2,304 paired comparisons).
The four factors are implemented as follows:

- P: AW lower-I/upper-J placement versus the symmetric mean of AW and
  reverse upper-I/lower-J placement.
- A: placement-selected single complementary face versus the average of
  all four parallel complementary faces.
- B: Whitney face bivector versus the half-antisymmetrized wedge of
  cell-averaged coframes.
- T: frozen base transport versus the full derivative of
  (P\Omega P^{-1}), including (dP) and (dP^{-1}).

Every contraction uses the same cell orientation, internal epsilon, and
(1/\eta_d) factor as the action. The dedicated workflow now emits the
16 configuration summaries and runs the new regression tests.

The matched corner (AW, four-face, cell bivector, full transport) is checked
against the action's curvature-sector derivative. This remains an assembly
identity check because the target derivative primitives are reused; it is
not an independent discrete Stokes theorem.

**Verified: all 2,304 factorial comparisons completed and the dedicated CI job passed.**

## First identity-gate result

GitHub Actions run 47161439485 passed the original matched-kernel diagnostic
and its two tests. For representative cell ((0,1,2,3), base=0), varied link
(0,1), and the first real sl(2,C) generator:

- matched cell contraction: 0.5096402422031999;
- Palatini curvature-sector derivative: 0.5096402422031998;
- residual: 1.1102230246251565e-16;
- coframe-transport sector: -0.0015055232587578944;
- total derivative: 0.508134718944442.

## Normalization and historical baseline

The factorial variants use the action-matched contraction convention:
the bivector is half-antisymmetrized and the internal contraction includes
the Lorentz factor 1/eta_d. This is necessary for the matched corner to
reproduce the action term. The historical 144-case PR #730 matrix used the
legacy raw 2+2 pairing implementation, whose contraction did not include
these same normalization factors. Therefore compare the factorial
residuals internally across the 16 variants, but do not claim that a
factorial variant's raw pairing value is numerically identical to the
historical PR #730 pairing. The historical matrix remains an immutable
baseline; a direct legacy-baseline column should be retained when reporting
the final audit.

The first factorial CI attempt exposed an invalid reverse-face base (the
upper I-face must be shifted in complementary J directions). That indexing
was corrected. The full matrix now reuses the Palatini target and caches
cell coframes, bivectors and transported face variations across variants.
The corrected, optimized factorial CI completed successfully in GitHub Actions run
47162638980 (job 144454066996), on the merged PR #734 head. The factorial
diagnostic completed and the two focused test modules reported 5 passed
in 0.39 s.

No causal attribution, general discrete Stokes identity, convergence
statement, or continuum Palatini/Einstein–Cartan equivalence is claimed.

## Verified factorial result (2026-12-03)

PR #734 is merged. The successful diagnostic is
[Actions run 47162638980](https://github.com/fabianleonaressi95/theorem/actions/runs/47162638980).
It evaluated 16 configurations × 144 paired link-generator cases = 2,304
comparisons, on 24 representative links, six generators per link, and ten
incident 4-cells per link. The focused tests passed (5 passed).

The table reports mean and maximum absolute residual
\(|K^{(F)}_{\rm Palatini}-K_{2+2}|\) for each 144-case configuration:

| P | A | B | T | Mean absolute residual | Maximum | Cases with residual ≤ 1e-10 |
|---|---|---|---|---:|---:|---:|
| AW | single | Whitney | frozen | 1.371767 | 6.064552 | 0/144 |
| AW | single | Whitney | full | 1.372102 | 6.064552 | 0/144 |
| AW | single | cell | frozen | 1.374401 | 6.052017 | 0/144 |
| AW | single | cell | full | 1.374604 | 6.052017 | 0/144 |
| AW | four-face | Whitney | frozen | 0.015516 | 0.055430 | 0/144 |
| AW | four-face | Whitney | full | 0.008636 | 0.045191 | 0/144 |
| AW | four-face | cell | frozen | 0.011527 | 0.060085 | 36/144 |
| AW | four-face | cell | full | 1.1184e-15 | 5.5511e-15 | 144/144 |
| symmetric | single | Whitney | frozen | 0.773592 | 2.522773 | 0/144 |
| symmetric | single | Whitney | full | 0.774015 | 2.540427 | 0/144 |
| symmetric | single | cell | frozen | 0.766314 | 2.509646 | 0/144 |
| symmetric | single | cell | full | 0.767200 | 2.517901 | 0/144 |
| symmetric | four-face | Whitney | frozen | 0.012782 | 0.062028 | 0/144 |
| symmetric | four-face | Whitney | full | 0.004653 | 0.018845 | 0/144 |
| symmetric | four-face | cell | frozen | 0.011527 | 0.060085 | 36/144 |
| symmetric | four-face | cell | full | 1.1184e-15 | 5.5511e-15 | 144/144 |

### Interpretation

1. **Four-face averaging is the dominant improvement.** The single-face
   configurations have mean residuals around 0.77–1.37, whereas the
   four-face configurations are around 0.0047–0.0155 except for the
   matched corner, which closes to roundoff.
2. **Full transport is necessary for the matched identity.** With cell
   bivectors and four-face averaging, frozen transport leaves a mean
   residual 0.011527 (maximum 0.060085); differentiating the transport
   reduces it to approximately 1.12e-15 mean and 5.55e-15 maximum.
3. **The bivector construction matters.** Four-face + full transport +
   Whitney remains nonzero in all 144 cases; four-face + full transport +
   cell bivector closes in all 144.
4. **Placement is secondary and interacts with the other choices.**
   Symmetric placement improves the single-face mean residual relative to
   AW, and reduces the four-face Whitney residual, but it does not replace
   the cell-bivector/full-transport matched construction.
5. The same matched result appears for AW and symmetric P because the
   cell-bivector branch uses cell coframes and the four-face branch averages
   the complete complementary-face family; the placement label does not
   change that matched cell-bivector contraction.

The result identifies a matched discrete assembly for this implemented
finite action and sampled background. It does **not** establish that the
Whitney 2+2 pairing is universally wrong, that these factors are uniquely
causal beyond this factorial design, or that a covariant discrete Stokes
theorem or continuum limit has been proved. Scope remains the 24 selected
links and six generators on the configured non-flat background, with the
ten incident cells per varied link.
