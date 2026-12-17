# Integration note — Q6 complete collection and unified presentation

**Date:** 16 December 2026  
**Purpose:** incorporate the uploaded `Q6_raccolta_completa.pdf` (125 pages) into the presentation architecture for Baldi and Guadagnuolo, and reconcile it with the later audit in `44_presentazione_unificata.md` and the current results through PR #1419.

## 1. What the uploaded collection contributes

The PDF is not merely an older slide deck. It contains three distinct presentation objects that must not be collapsed into one:

1. **A general conference narrative of approximately 50 minutes** (PDF pp. 1–26): “Vedere il mondo, ricostruirlo, raccontarne il cambiamento”. It starts from the relation between world, light, eyes, signals and reconstruction; introduces the binocular model, LMS/metamerism, Q6, the discrete-to-continuous problem, FEEC, and the ball as a proposed dynamic test.
2. **A Q6 layered mathematical presentation** (pp. 27–52): three strata — discrete geometry, algebra of relations, geometry of observation — connected by explicit maps. This is the most important architectural contribution for the scientific meeting. Its central methodological rule is that each transition must be an explicit map, not a visual analogy.
3. **A geometric/visual/physical narrative** (pp. 65–125): eleven steps from point and relations through circles, Vesica, binocular geometry, stereopsis, Zernike, Fibonacci/Zeckendorf, Q6, ball dynamics, icosahedral structure, holography/Orch OR and PSU–Anti-Twin. This is a broader 50-minute research narrative with a physical-hypothesis ending, not the same talk as the Q6 mathematical core.

The collection also contains a standalone Q6 deviation presentation (pp. 53–64), whose exact combinatorial partition and representation-theoretic caveats should be retained as a technical module.

## 2. Architectural correction to the current 45 deck

The current `45_deck_unificato_baldi_guadagnuolo.md` is a useful audited 16-slide script, but it over-centres the binocular chain and compresses the Q6 mathematical core. It must **not** be treated as the final replacement for the uploaded presentation.

For the Baldi–Guadagnuolo scientific meeting, the preferred architecture is:

### Main spine: three explicit strata

**A. Discrete geometry**
- (T=\mathbb F_2^3), eight elements: zero plus seven nonzero vectors.
- The seven nonzero vectors parameterize the points of (PG(2,2)); distinguish this projective incidence structure from the Hamming cube metric on all eight elements.
- (Q6=T\times T), 64 ordered pairs of trigram states.
- K'un is the chosen reference ((0,0)), a convention for measuring deviations, not an intrinsic physical origin.

**B. Algebra of relations**
- The exact reference-dependent partition (1+7_L+7_R+49_{LR}=64).
- The (49) block is (D_L\times D_R), the joint/mixed sector; it must not be discarded.
- On function spaces, the orthogonal ANOVA decomposition is
  [
  \mathbb C[Q6]=(1\oplus V_{7,L})\otimes(1\oplus V_{7,R})
  =1\oplus V_{7,L}\oplus V_{7,R}\oplus(V_{7,L}\otimes V_{7,R}).
  ]
- The discrete finite-difference identity
  [
  \Delta(fg)=(\Delta f)g+f(\Delta g)+(\Delta f)(\Delta g)
  ]
  is an exact algebraic identity. The mixed term is structurally informative, but its resemblance to the 49-dimensional tensor sector is not, by itself, a canonical identification between the two.
- The 49 refinement (1+6+6+36) under (GL(3,2)\times GL(3,2)) is conditional on choosing that group action. The natural symmetry group of Q6 remains OPEN. The seven-dimensional permutation module is reducible; do not call the 7 irreducible.

**C. Geometry of observation**
- Vesica is an exact Euclidean intersection construction: it does not *directly* generate (T), the Fano plane or Q6 (only 4 canonical points, PR #1352), but it canonically supplies an eye-specific metric predicate (`C1_sphere`, PR #1427) usable in an algebraic binary completion — joint 64-state coverage remains OPEN.
- Vieth–Müller is the ideal zero-disparity horopter in the specified symmetric model; Panum is a tolerance region, not the horopter. The empirical horopter may depart from the ideal circle.
- Triangulation is the geometric reconstruction principle; stereopsis and physiological integration remain models to test.
- Zernike is a disk basis for each eye/channel. Seven modes are an explicitly selected set, not a natural radial truncation: (n\leq2) gives six modes and (n\leq3) gives ten. The exact finite Gram/stiffness/Hodge certificates from #1417–#1419 are later results; transfer to Q6 and real-data validation remain OPEN.

**The bridges between A, B and C must be stated as maps with domains, codomains, assumptions and preserved/lost information.** Do not draw a solid arrow just because two diagrams look alike.

## 3. What to retain from the broader geometric/physical narrative

The eleven-step narrative in PDF pp. 65–113 is valuable as an extended talk or second half, but its epistemic labels must be refreshed:

1. Point and metric: keep (P_0) as a chosen primitive/axiom of the construction. “The absolute point exists before coordinates” is an ontological premise, not a theorem of geometry.
2. Vesica: retain the exact chord and sphere-section formulae; keep chord, common region, sphere-surface intersection circle and radical plane distinct.
3. Binocular geometry: retain two viewpoints, convergence, disparity and ideal horopter; distinguish ideal geometry from empirical perception.
4. Dominance/integration: task-dependent weights are a proposed experimental model, not an established universal law.
5. Zernike: retain the disk modal representation and the explicit truncation caveat; add the newer finite matrix certificates without claiming a physiological result.
6. Fibonacci/Zeckendorf: retain the exact recurrence and Zeckendorf representation; update the old “formalize the link” language to the later audit: encodings exist but are non-canonical, a positional map is tautological, and group-law compatibility is obstructed/not established.
7. Q6: keep the exact product and partition; present it as an encoding, not as demonstrated predictive dynamics.
8. Ball: retain as a proposed testbed. The force model is standard at the stated level; calibration, contact modelling and Q6 prediction are not established by the representation.
9. Icosahedral/C60: update the old PDF statement that the 60-vertex ↔ A5 correspondence was not built. PR #1349 constructs an explicit bijection. The interpretation of the bijection remains OPEN. Correct A5 conjugacy classes: (1+15+20+12+12=60), with the 24 order-five elements split into two classes of 12.
10. Holography/Orch OR: retain only as separately labelled physical/theoretical hypotheses or conceptual analogies. The Vesica does not prove holography or Orch OR.
11. PSU–Anti-Twin: retain as the user's physical research hypothesis, clearly labelled as such. The throat, exchange, metric ansatz and conservation transfer are not consequences of the Q6 or Vesica certificates and require independent mathematical formulation and physical tests.

Minkowski–Eisenstein and the cyclotomic (\mathbb Q(\zeta_{15})\) result should be placed in a parallel algebraic branch, not forced into the Vesica→Q6 chain. The Vesica/Eisenstein compatibility is a separate, exact arithmetic observation (e.g. the norm of the relevant Eisenstein integer); it does not by itself generate a Penrose tiling or a Q6 map.

## 4. Important corrections to the PDF itself

The PDF contains claims that were current when it was assembled but are superseded by later work:

- **C60/A5:** PDF pp. 104–105 and 112–113 say the correspondence is not yet constructed. Update using PR #1349: explicit bijection constructed; interpretation open.
- **Fibonacci–Q6:** PDF pp. 50, 91, 112–113 describe the bridge as still to be formalized. Replace with the more precise later status: maps exist but are non-canonical; tautological positional encoding and group-law obstruction documented.
- **Zernike–Hodge:** PDF pp. 84–86 predate #1417–#1419. Add the exact hemisphere Gram, Galerkin stiffness and Hodge mass certificates, while keeping Q6 transfer and empirical validation OPEN.
- **Vieth–Müller/Panum:** strengthen the PDF's distinction with the audited front-arc zero-disparity statement and the numerical Panum tolerance used in the audit. Do not treat the latter as a universal physiological constant.
- **Sheaf/Hodge:** add the later D6 audit: the flat (F=0) result for the tested orthogonal degree-zero connection is trivial for that class; learned sheaf variants did not demonstrate benchmark improvement; GazeBaseVR remains a protocol, not a real-data result.
- **Q6 trajectories:** add the later finding that only around 5–7 of 64 states were visited in the tested setup, with occupancy dependent on initial conditions/resolution; prediction remains OPEN.

## 5. Recommended deliverables and timing

Do not force all 125 PDF pages into a 16-slide talk. Keep three deliverables distinct:

- **Scientific core for Baldi–Guadagnuolo:** 25–30 minutes, focused on the three strata and explicit bridges. The current 16-slide deck can be revised into this format, but its sequence should begin with (T=\mathbb F_2^3\), Q6 and the exact algebraic partition, then introduce observation geometry as a separate layer and the maps between them.
- **Extended narrative:** approximately 50 minutes, using the eleven-step arc from the PDF, with the corrected evidence labels and later PR updates. This is where Vesica, stereopsis, Zernike, Fibonacci, ball dynamics, C60/A5, and the physical hypotheses can all appear without overcrowding the core.
- **Technical appendix:** the exact Q6 partition, GL(3,2) conditional refinement, discrete Leibniz identity, FEEC/Hodge matrices, Vesica/Eisenstein arithmetic, and the PR-by-PR status table.

The audience-facing legend should remain consistent throughout:
- **DIMOSTRATO / EXACT CERTIFICATE** — only for the precise mathematical statement and assumptions actually certified;
- **MODELLO DA VERIFICARE / NUMERIC / CONDITIONAL** — specify which one and why;
- **APERTO** — no implied conclusion;
- **IPOTESI FISICA** — physically motivated proposal, not mathematical consequence.

## 6. Page-specific visual and content guidance

- PDF p. 2: keep the world → light → eyes → signals → reconstruction flow as a short motivation, not as the proof structure.
- PDF pp. 8–10 and 29–34: use the Q6 8×8 product and ANOVA diagram as the central mathematical visual.
- PDF pp. 11, 43–45, 60–64: retain the warning that the natural symmetry group and irreducibility interpretation are not settled.
- PDF pp. 15–16: keep the cubical counts and (partial\circ\partial=0), but state FEEC convergence only under hypotheses.
- PDF pp. 37–39: retain Vesica and Eisenstein as a compatibility/arithmetic branch; do not say Vesica *directly* generates Fano/Q6 — the binary-completion route (PR #1427) is a separate, labelled proposal.
- PDF pp. 46–49: use triangulation and the ideal horopter as observation geometry; the solid reconstruction experiment remains a plan, not a result.
- PDF pp. 84–86: retain the disk basis and the explicit “seven is a chosen set” caveat.
- PDF pp. 103–105: update the old A5 correspondence slide with PR #1349.
- PDF pp. 106–111: keep holography/Orch OR and PSU–Anti-Twin in a separate physical-hypothesis lane.
- PDF pp. 115–125: treat generated/illustrative appendices as non-evidential until their formulae and constructions are independently checked.

## 7. Governing principle

**Q6 is the mathematical core of the discrete/algebraic layer, not a universal theory already unifying perception and physics.** The unification is a programme of explicit maps among distinct layers. For each map, report:

1. source space and target space;
2. exact definition and assumptions;
3. invariants preserved;
4. information discarded or made non-identifiable;
5. evidence status;
6. falsifiable next test.

This is the framework to use for all future revisions of the Baldi–Guadagnuolo deck.


## 8. The single 50-minute conference: integrated running order

**Decision:** the target is one 50-minute conference, not a 27-minute core plus a separate 50-minute talk. The 16-slide script is a source draft, not the timing or sequence authority. The full collection is integrated by hierarchy: the mathematical spine receives the most time; connected applications are shown at the level their evidence supports; parallel hypotheses are visible but not allowed to hijack the argument.

### Running order (50:00 total)

| Time | Duration | Segment | What the audience must take away |
|---|---:|---|---|
| 00:00–03:00 | 3 min | **1. The question: seeing, encoding, reconstructing** | World → light → eyes → signals → reconstruction. State the problem, not a claim that perception is already explained. |
| 03:00–08:00 | 5 min | **2. The observation problem** | Two viewpoints, rays and triangulation; distinguish physical scene, retinal/image data and reconstructed geometry. Introduce the ball as an intuitive test object, but defer its dynamics. |
| 08:00–15:00 | 7 min | **3. The discrete alphabet: T and Q6** | (T=\mathbb F_2^3), eight states; seven nonzero vectors and (PG(2,2)), distinguished from the Hamming cube metric. Define (Q6=T\times T), 64 ordered pairs; K'un is a chosen reference, not an intrinsic physical origin. Show the 8×8 matrix. |
| 15:00–22:00 | 7 min | **4. Algebra of relations: why 49 matters** | Derive the reference-dependent (1+7_L+7_R+49_{LR}) partition and the tensor/ANOVA decomposition. Explain the mixed block (D_L\times D_R), the exact discrete Leibniz identity and its mixed term. State explicitly that this does not canonically identify the Leibniz term with the 49-dimensional block. |
| 22:00–27:00 | 5 min | **5. Topology, cubical structure and Hodge** | Present the relevant Q6 cubical counts and (partial\circ\partial=0), then the role of FEEC, cellular Laplacians and Hodge decomposition. Explain that convergence requires hypotheses; the natural symmetry group and irreducibility claims remain qualified. Mention the D6/sheaf audit: tested flat orthogonal (F=0) is trivial, learned sheaf variants did not improve the benchmark, and GazeBaseVR is a protocol rather than a real-data result. |
| 27:00–34:00 | 7 min | **6. Geometry of observation: Vesica, horopter and stereopsis** | Give the exact Vesica construction and keep its circles, common region, sphere-section circle and radical plane distinct. Then explain Vieth–Müller as the ideal zero-disparity horopter in the specified symmetric model; Panum is a tolerance region, not the horopter. Triangulation links observations to 3D reconstruction. Do not claim a generic binocular triangle is a Vesica. |
| 34:00–39:00 | 5 min | **7. Zernike and the eye as a measured field** | Introduce Zernike disk modes and the distinction between a chosen seven-mode subset and canonical radial truncations ((n\leq2): six; (n\leq3): ten). Show the exact hemisphere Gram, stiffness and Hodge mass certificates from #1417–#1419. Clearly label transfer to Q6 and physiological/real-data validation OPEN. |
| 39:00–43:00 | 4 min | **8. Two number/structure bridges: Fibonacci and C60/A5** | Give Fibonacci recurrence and Zeckendorf representation briefly; update status: encodings exist but are non-canonical, positional encoding is tautological and group-law compatibility is obstructed/not established. Then show the explicit 60-vertex ↔ A5 bijection from #1349; its interpretation remains OPEN. Correct class split: (1+15+20+12+12=60). |
| 43:00–46:00 | 3 min | **9. From encoding to dynamics: the ball test** | Return to the ball: define what a trajectory/state encoding could measure and what would count as prediction. Report tested Q6 occupancy (~5–7 of 64 states in that setup, dependent on initial conditions and resolution); this is not a physical law. Prediction remains OPEN. |
| 46:00–48:00 | 2 min | **10. Parallel branches and physical hypotheses** | One compact visual with separate lanes: Vesica/Eisenstein arithmetic; Minkowski–Eisenstein and (mathbb Q(\zeta_{15})) as a parallel algebraic branch; holography/Orch OR as theoretical hypotheses; PSU–Anti-Twin as a physical research hypothesis. State that none follows as a theorem from Q6 or Vesica. |
| 48:00–50:00 | 2 min | **11. Synthesis and falsifiable programme** | Return to the three strata: discrete geometry → algebra of relations → geometry of observation. For every bridge state source, target, map, preserved/lost information, evidence status and next falsifiable test. End with the programme, not a claim of completed unification. |

**Total: 50 minutes exactly.** This is the spoken conference duration. If the event allocates questions inside the same 50-minute slot, reserve 5 minutes for questions and compress the spoken version to 45 minutes by reducing segments 2, 5, 8 and 10; do not cut the Q6 partition, the 49 mixed modes, or the evidence-status slide.

### Slide count and pacing

Use **18 slides**, not 16 overloaded slides and not one slide per topic:

1. Title and central question (0–1)
2. World → light → eyes → signals → reconstruction (1–3)
3. Two viewpoints, triangulation and the ball as test object (3–8)
4. (T=\mathbb F_2^3), Fano incidence versus Hamming metric (8–11)
5. (Q6=T\times T): 8×8 product and K'un reference (11–15)
6. Exact (1+7_L+7_R+49_{LR}) partition (15–19)
7. Tensor/ANOVA and discrete Leibniz identity (19–22)
8. Cubical topology, FEEC and Hodge operators (22–25)
9. What symmetry and sheaf/Hodge results do—and do not—say (25–27)
10. Vesica construction and its exact geometric objects (27–30)
11. Vieth–Müller, Panum and binocular triangulation (30–34)
12. Zernike modes and the exact finite Hodge matrices (34–39)
13. Fibonacci/Zeckendorf and the non-canonical Q6 encoding (39–41)
14. C60 vertices and explicit A5 bijection (41–43)
15. Ball dynamics and Q6 state occupancy (43–46)
16. Parallel algebraic and physical branches (46–48)
17. Bridge audit: maps, invariants, information loss, status (48–49)
18. Closing: what is established and what experiment comes next (49–50)

### Rules that make this fit without distorting the science

- **One governing diagram:** use the three strata as the recurring visual navigation. Each application attaches to a stratum or to a bridge; do not draw an unverified solid arrow.
- **One mathematical derivation on stage:** derive the 64-state product and (1+7+7+49) partition carefully. Other certificates are shown as results with assumptions, not re-proved in the talk.
- **One evidence legend everywhere:** EXACT CERTIFICATE / NUMERIC / CONDITIONAL / OPEN / PHYSICAL HYPOTHESIS. Never let a visual transition upgrade an OPEN bridge.
- **Parallel branches stay parallel:** Minkowski–Eisenstein, holography/Orch OR and PSU–Anti-Twin receive a common 2-minute outlook slide, not a forced place in the Q6 derivation.
- **Use a visual appendix, not spoken detours:** detailed matrices, all cubical counts, representation-theoretic qualifications, full Vesica formulae, the PR inventory and the full physical ansatz remain backup slides/handout material.
- **No new unsupported claim:** in particular, no assertion that Q6 predicts eye movements, that the 49 block is a measured physiological sector, that seven Zernike modes are canonical, or that the physical hypotheses have been derived.

### Rehearsal acceptance test

The talk is ready only when a timed rehearsal lands at 48–50 minutes without skipping the derivation of the 49 block; a listener can explain the three strata and at least one explicit bridge; and every claim on the slides has an evidence label and a traceable source in the research register or relevant PR.

## 9. Issue #1424 revision — flow audit and change log (17 Dec 2026)

The 18-slide running order in §8 was audited for narrative jumps and
early concepts before scripting. Fixes are implemented in
`47_talk_script_50min.md`; the presenter aid is
`48_run_sheet_relatore.md`; displaced detail is in
`49_appendice_tecnica.md`.

### Flow problems found → fixes applied

| # | Problem in the §8 sequence | Fix in the script |
|---|---------------------------|-------------------|
| F1 | Slide 3 plants the ball at minute 3 but it returns only at 43:00 — risk of a dangling thread | Explicit plant-and-return promise on slide 3 ("returns at minute forty-three"); callback opening on slide 15 |
| F2 | Cubical topology/FEEC/Hodge (22–27 min) precedes observation geometry — audience lacks the reason a discrete calculus matters | Slide 8 reframed as "the alphabet needs a calculus": motivated by the change/dynamics question, explicitly labelled machinery-not-claim; slide 9 is the dedicated epistemic firewall |
| F3 | Vesica at 27–30 min follows the whole discrete core and can read as a non-sequitur (or worse, as "Vesica generates Q6") | Slide 10 explicitly motivated as stratum C — the continuous geometry a code might encode. Revised after PR #1427: replaces the blanket "does not generate" with the precise distinction — no *direct* generation of T/Fano/Q6 (4 canonical points only), but a canonical eye-specific metric predicate `C1_sphere` can feed an algebraic binary completion; joint 64-state coverage stated as OPEN (12–20/64 measured) |
| F4 | Slides 13–14 (Fibonacci, C60/A5) risk a "catalogue of bridges" feel | Unified under one question — "does the Q6 alphabet resonate with other exact discrete structures?" — with the negative/positive contrast as the takeaway |
| F5 | Parallel-branches slide can become a laundry list | Three fenced lanes, one status line each, zero arrows into Q6; "methodological, not ontological" unification stated |
| F6 | Bridge-audit slide needs the recurring navigation, not a new diagram | Three-strata map recurs on slides 4, 9, 11, 16, 17; slide 17 compresses the 7-field bridge template (source/target/map/preserved/lost/status/next test) into one table |
| F7 | Closing must end on programme, not on "unification achieved" | Slide 18 ends with three takeaways + three falsifiable tests; the three final questions kept on screen |
| F8 | Notation order: F₂³, PG(2,2)/Fano vs Hamming, K'un, ANOVA, FEEC, horopter/Panum all needed first-use definitions | Each is defined at first use in slides 4–11; LMS/metamerism deliberately kept out of the main talk (appendix only) to protect the 50-minute budget |
| F9 | 49-sector is the most correction-sensitive content; must not be rushed or cut | Slides 5–7 carry it across 11 minutes; slide 6 is the talk's only full derivation; both required caveats (function space ≠ event census; 49 is largest, not residual) spoken verbatim |
| F10 | Timing realism unverified | Word budgets assigned per slide at ~135 wpm; measured scripted text ≈ 6,000 words ≈ 44 min speech + ~5 min transitions/pauses ≈ 49 min total — labelled estimate pending rehearsal; five-step cut ladder documented in the run sheet |

### Change log

- `47_talk_script_50min.md` — new: complete 18-slide script with
  spoken text, word budgets, verbatim transition cues, evidence notes.
- `48_run_sheet_relatore.md` — new: one-page timeline, per-slide
  objective/cue/cut, five-step cut ladder, pre-talk checklist.
- `49_appendice_tecnica.md` — new: displaced technical detail
  (cubical counts, GL(3,2) refinement caveat, Vesica/Eisenstein,
  VM/Panum parameters, Zernike–Hodge certificates, D6 sheaf results,
  Q6 dynamics summary, Fibonacci obstruction, Minkowski lattice,
  PR status table, CI note).
- `45_deck_unificato_baldi_guadagnuolo.md` — unchanged content;
- Slide-10 revision (post-#1427): the Vesica slide now presents the
  binary-completion result — `C1_sphere` as the unique canonical
  eye-specific third bit, the shared/complementary degeneracy of the
  other candidates, and the measured joint coverage (12–20/64,
  `NUMERIC`, full coverage OPEN). Slides 4, 5 and 17 updated:
  Fano-provenance paragraph, two-T-coordinates footnote, three new
  bridge-table rows. Run sheet and appendix updated accordingly.
  superseded for the 50-minute format by note 47 (header pointer
  added).
- This note — §9 added; §8 running order remains the timing
  authority.
- Talk-script v2 (17 Dec 2026, post-#1432): GazeBaseVR promoted to
  the experimental climax — new slide 15 "Il ritorno: dalla pallina
  ai dati oculari reali" (39:00–44:00) carries the ball negative
  result, the 63/64 occupancy, and the change-gated prediction
  (0.517 vs 0.287 acc, 0.905 vs 1.608 log-loss, 24 subjects 17/7
  split, explicitly NUMERIC). Slide 16 condensed to sheaf/D6/
  Weitzenböck incl. the learned-sheaf negative result (#1430) and
  A=B+F, F=0 (#1431). Slides 12–14 compressed to free ~4 min.
  Slide 17 bridge table gains two NUMERIC rows (GazeBaseVR→Q6,
  Q6→previsione). Slide 18 rewritten around the closing thesis
  "una struttura matematica diventa interessante quando ci permette
  di prevedere qualcosa che non abbiamo ancora osservato" + three
  falsifiable tests. Run sheet retimed, cut ladder reprioritised,
  delivery/music direction (57 BPM, Camelot 9B, double-time
  inserts) added. Appendix §F/§K updated for PRs #1427–#1431.

### Claims audit spot-check (issue requirement 6)

Every slide's evidence note in note 47 was checked against the
status labels: Q6 = encoding not predictive dynamics (slides 5, 9,
15); 49 ≠ measured physiological sector (slides 5–7); seven Zernike
modes = selected not canonical (slide 12); VM horopter ≠ Panum
tolerance (slide 11); Fibonacci–Q6 maps non-canonical (slide 13);
C60–A5 bijection exists, interpretation OPEN (slide 14); Minkowski–
Eisenstein, holography/Orch OR, PSU–Anti-Twin = parallel branches,
not consequences (slides 13–16). No OPEN result is presented as
established.
not consequences (slides 13–16). v2 additions: GazeBaseVR numbers are
NUMERIC on a 24-subject seeded ensemble, never physiological
validation (slide 15); learned sheaf worse than ordinary graph is
reported as a negative result, not hidden (slide 16);
Bochner–Weitzenböck F=0 stated as exact only for the tested
operator class (slide 16); persistence accuracy 0.887 is named
trivial and the gated comparison is the claim (slide 15). No OPEN
result is presented as established.
