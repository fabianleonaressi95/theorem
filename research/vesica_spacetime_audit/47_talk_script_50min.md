# Talk script — 50-minute conference (issue #1424)
## Baldi–Guadagnuolo: one argument, eighteen slides

**Status:** presentation script v1 (17 Dec 2026). Governing brief:
`46_integrazione_Q6_raccolta_completa.md` §8. Supersedes `45_deck_unificato`
as the timing/sequence authority for the 50-minute format; note 45 remains
the source draft for slide content and the 10-minute Q&A bank.

**Evidence legend (shown on slide 2 and reused on every claim slide):**
`EXACT CERTIFICATE` · `NUMERIC` · `CONDITIONAL` · `OPEN` · `PHYSICAL HYPOTHESIS`.

**Recurring visual:** the three-strata map —
`A discrete geometry → B algebra of relations → C geometry of observation`,
with explicit *bridges* between them. Every bridge states: source, target,
map, preserved, lost, status, next test. It appears on slides 4, 9, 11, 16
and 17 — the audience should learn to navigate by it.

**Timing model (estimate, not rehearsal):** ~135 words/minute spoken.
Measured scripted text: ≈ 6,000 words ≈ 44 min of speech; plus ~18 slide
transitions and pauses ≈ 5 min → **≈ 49 min total (estimate)**. Per-slide
counts verified 17 Dec 2026 (range 77–117% of word budget; slide 2 runs
slightly over, slide 3/12 under — both within delivery tolerance). If
rehearsal shows overrun, apply the cut ladder in `48_run_sheet.md`.
Measured scripted text v2: ≈ 6,150 words ≈ 45–46 min of speech; plus
~18 slide transitions and pauses ≈ 4–5 min → **≈ 50 min total
(estimate)**. v2 (17 Dec 2026): GazeBaseVR promoted to the experimental
climax (slide 15), sheaf/D6/Weitzenböck condensed into slide 16,
slides 12–14 retimed to free 4 minutes. If rehearsal shows overrun,
apply the cut ladder in `48_run_sheet.md`.

---

## Slide 1 — Title and central question (00:00–01:30)

**On screen:** title; one image — a scene seen from two nearby viewpoints;
central question: *How can partial observations become one coherent
representation of the world?*

**Script (~190 words):**
> Good morning. I want to start with something that seems obvious and is
> actually a problem. When we look at the world, we experience one scene —
> objects with positions, distances, motion. But what reaches us is not one
> picture. We have two eyes in two different positions, receiving two
> different projections of the same world. Somewhere between the arrival
> of light and the experience of a scene, those two partial observations
> are combined into one coherent representation.
>
> My question today is: **how can partial observations be combined into a
> coherent representation — and how much of that representation can be made
> discrete, exact, and auditable?**
>
> I will argue that this is a problem of *maps*: every time we pass from
> the continuous world to a discrete code, we can state exactly what is
> preserved, what is lost, and what remains unproved. That discipline —
> auditing every transition — is the spine of the talk. Some of the
> mathematics will be exact; some will be numerical; and I will label
> every claim accordingly, because the difference between a theorem, a
> computation, and a hypothesis is the difference between knowledge and
> storytelling.

**Transition cue:** *"Before comparing observations, we need to be precise
about what an observation even is."*

**Evidence note:** framing only — no claim.

---

## Slide 2 — World → light → eyes → signals → reconstruction (01:30–03:00)

**On screen:** five-box flow: `world → light → eyes → signals →
reconstruction`. One line under each box, no formulas. Small evidence
legend in the corner.

**Script (~200 words):**
> Here is the pipeline I will keep returning to. The world contains objects
> in space and time. Light carries information about them to the eyes. The
> eyes — optics, retina, photoreceptors — convert that light into
> signals. And the brain reconstructs a scene from those signals.
>
> Two features matter for everything that follows. First, every stage is a
> *reduction*: the eye samples a continuous light field with a finite set
> of receptors — three cone types for colour, a mosaic for space. Second,
> every stage is a *choice*: someone — physics, anatomy, evolution, or the
> analyst — decided what to keep and what to discard.
>
> My claim is modest but checkable: if we write each stage as an explicit
> map, we can audit exactly what survives each passage — what information
> is preserved, what is lost, and what can never be recovered. The rest of
> the talk builds that audit, layer by layer, and labels every result with
> its evidence status.
>
> One concrete example of the kind of loss I mean. The eye has three cone
> types — short, medium, long wavelength — so colour vision is a
> three-dimensional projection of a spectrum that lives in dozens of
> dimensions. Two physically different spectra can produce identical cone
> responses: metamers. The information is not "wrong" — it is simply
> unrecoverable after the projection. Every stage in the pipeline does
> something like this, and the audit asks: exactly how much, and of what
> kind?

**Transition cue:** *"The first layer of the audit is geometry: what does
it mean for two observations to be 'of the same object'?"*

**Evidence note:** the five-stage flow is descriptive; "finite receptors"
is standard physiology, not a result of this programme.

---

## Slide 3 — Two viewpoints, triangulation, and the ball we will keep (03:00–08:00)

**On screen:** two eye positions, rays to one target; baseline *b*; the
ball icon marked **TEST OBJECT**. Bottom strip: the three-strata map, with
the ball pinned to stratum C→dynamics.

**Script (~650 words):**
> Consider the simplest possible observation problem. Two eyes, separated
> by a baseline *b*, each record the direction to a point *P*. One
> direction alone does not locate *P* — it defines a ray, an entire line
> of possible positions. Two rays, plus the known baseline, intersect:
> that is triangulation, and in the ideal geometric model it is exact.
> This is why we have two eyes and not one: a single image is
> fundamentally ambiguous about depth, and the second view resolves it.
>
> The famous locus associated with this geometry is the Vieth–Müller
> horopter: the set of points whose two projections carry zero disparity —
> points that appear single and undistorted even though they are not at
> the fixation distance. I will return to it properly in twenty minutes,
> because it carries a correction to a standard oversimplification. But
> notice already the pattern: it is a *locus*, a geometric object defined
> by an equation — not a statement about neurons.
>
> Now — the concrete test object I will use throughout: **a ball**. Why a
> ball? Three reasons. First, it is the simplest extended object with a
> non-trivial trajectory. Second, it is observed binocularly — two eyes,
> two projections, changing disparity over time. Third, and most
> important: it gives us something the abstract problem lacks — *time*.
> A moving ball produces a time-ordered sequence of observations, and any
> encoding of those observations can be asked a harder question than
> "does it classify?" — *does it predict the next observation?*
>
> Keep this ball in mind. It is the only dynamical element in the talk,
> and it returns near the end, at minute forty-three, as our first real
> test of whether a discrete encoding can do more than describe. When it
> returns, the verdict will be precise: encoding yes, prediction not yet.
> and it returns at minute thirty-nine — as the honest negative result
> that sets up the real-data test. When it returns, the verdict will be
> precise: a simulated trajectory visits five to seven of the
> sixty-four states and does not predict; real eyes visit sixty-three.
>
> Before we can encode anything, though, we need the alphabet. And the
> alphabet begins with the smallest possible structure: three binary
> coordinates — the space of eight states that will generate everything
> else.
>
> A word about why this detour through pure mathematics is worth your
> time. The history of stereopsis is instructive: Euclid already knew
> two eyes see differently; Wheatstone built the stereoscope in 1838 and
> showed that disparity — the difference between the two images — is the
> cue for depth. What we do not have, even today, is a *discrete,
> auditable* account of what survives that comparison. That is the gap
> this programme attacks — not by simulating the brain, but by writing
> the observation pipeline as explicit maps and certifying each step.
>
> Concretely, what does "two rays intersect" buy us? A point in three
> dimensions from two angular measurements — but only if we also know
> the baseline *b* and can identify which left feature corresponds to
> which right feature. The correspondence problem is the real
> perceptual crux: the geometry is easy, the *matching* is hard. Keep
> that in mind — it returns when we discuss what the discrete code
> actually preserves.
>
> And one practical remark about scale. The mathematics I will show is
> finite and elementary — vector spaces over two elements, products,
> tensor decompositions, boundary operators. No analysis, no
> measure theory, no neural modeling. If a construction can be checked
> by hand, it can be audited — and that auditability is the whole
> methodological point.

**Transition cue:** *"So: what is the smallest discrete structure that can
carry geometric information?"*

**Evidence note:** triangulation is exact geometry; horopter named but not
yet derived; ball is announced as test object — dynamics deferred, promise
made explicit.

---

## Slide 4 — The alphabet: T = F₂³ and the Fano plane (08:00–11:00)

**On screen:** three binary coordinates → 8 states; the seven nonzero
vectors drawn as the Fano plane (PG(2,2)); beside it the 3-cube graph
labelled "Hamming metric — different object". Three-strata map: stratum A
highlighted.

**Script (~400 words):**
> The smallest useful discrete structure is the vector space of three bits
> over the two-element field: F-two-to-the-third. It has eight elements —
> zero and seven nonzero vectors. Think of it as three binary coordinates:
> each state is a triple of zeros and ones.
>
> Those seven nonzero vectors have a second, different geometry: they are
> the points of the Fano plane, the projective plane of order two. Seven
> points, seven lines, three points per line — the smallest projective
> plane, and one of the most studied finite geometries. This is
> *incidence* geometry: the structure is which points lie on which lines.
>
> Nel nostro programma, la scelta delle tre coordinate è un passaggio
> distinto dalla costruzione di Fano. La nuova verifica propone, per
> ciascun occhio, due segni angolari e un predicato di appartenenza
> alla sfera della vesica. Una volta fissate le tre coordinate, i sette
> vettori non nulli generano il piano di Fano per la regola algebrica
> z=x+y modulo due. La Fano è quindi una struttura dell'algebra
> binaria, non un disegno nascosto nella vesica.
>
> Do not confuse it with the cube: the same eight elements also form the
> vertices of a cube, equipped with a *metric* — Hamming distance counts
> how many bits differ between two states. Same eight objects, two
> genuinely different structures: one about incidence, one about
> distance. Keeping them separate matters, because every decomposition we
> build later depends on which structure we mean.
>
> One more convention, stated now so it never ambushes us later: we choose
> one element — the zero vector — as the reference state. In the
> literature this reference is called K'un. It is a *chosen origin for
> measuring deviations*, not a claim that zero is physically special or
> privileged. Everything we decompose will be measured relative to it —
> and saying "relative to the reference" will be part of every precise
> statement.
>
> Why binary at all? Because the alphabet's job is not to measure — it is
> to *classify*. Eight zones per eye, three binary coordinates per zone:
> the exact values inside a zone are deliberately discarded, and what
> survives is which of eight regions the observation fell into. Coarse?
> Yes — and that coarseness is the object of study, not an accident. The
> whole programme asks what a maximally parsimonious code can still tell
> us.

**Transition cue:** *"Two copies of this eight-state alphabet is where Q6
comes from."*

**Evidence note:** `EXACT CERTIFICATE` for the set, the Fano incidence
and the product count; the choice of K'un is a convention, labelled as such.

---

## Slide 5 — Q6 = T × T: the 64-state product (11:00–15:00)

**On screen:** the 8×8 grid; rows = left channel, columns = right channel;
cell (0,0) marked as reference; the 7×7 mixed block outlined.
**Nota a piè di pagina:** «Due coordinate di T, due funzioni
diverse: la codifica a zone `{band_hi(|h|), band_lo(|h|), sgn(v)}`
è quella usata nella pipeline delle traiettorie; il completamento
vesica `{sgn(h_E), sgn(v_E), b_E(P)}` è una nuova proposta
geometrica da validare — non sostituire l'una con l'altra nei
risultati dinamici già ottenuti.»

**Script (~540 words):**
> Now the construction that gives the name of the programme. Q-six is the
> Cartesian product of the alphabet with itself: sixty-four ordered pairs
> of trigram states. One channel for the left eye, one for the right —
> or, more abstractly, any two eight-state observations paired together.
>
> Why a product and not, say, a list of sixty-four unrelated labels? Because
> the product *inherits structure*. Every function on this
> sixty-four-point set can be decomposed according to how it depends on
> the two factors — and that decomposition is exact, not approximate, not
> a fitting procedure. This is the payoff of choosing a product: the
> algebra of the parts dictates the algebra of the whole.
>
> Before the decomposition, one discipline that I will repeat at every
> stage: the sixty-four states are an *alphabet*, a set of possible
> labels. They are not claimed to be physiological states, neural states,
> or states that any trajectory must visit. Later we will see that tested
> trajectories occupy only five to seven of them. The alphabet's size and
> its usage are different questions — keep them separate, and the whole
> talk stays honest.
>
> On the grid, read it this way. The reference cell is (zero, zero) —
> K'un, the chosen origin. Move along a row with the column fixed: only
> the right channel changes — seven such single-factor directions.
> Move along a column with the row fixed: only the left changes — seven
> more. The remaining seven-by-seven block in the corner: *both* channels
> change together, in every combination. That block is the mixed sector,
> and it is the largest piece of the space — forty-nine of the
> sixty-four dimensions.
>
> Forty-nine is not a leftover. It is where any genuinely *binocular*
> structure — anything that requires both eyes at once — must live. The
> next two slides are devoted to it, because it is the part most easily
> misunderstood and most easily oversold.
>
> A concrete reading of the grid. Pick a cell — say row four, column
> six. That state says: left channel in state four, right channel in
> state six. The grid is not a picture of the visual field; it is a
> lookup table of *paired labels*. What the mathematics gives us is the
> rule for decomposing any function defined on those labels — and that
> rule is exact.
>
> It is worth pausing on why "ordered pairs" matters. The state
> (left=4, right=6) is a different label from (left=6, right=4) — the
> product remembers which channel is which. Any analysis that forgets
> the ordering — pooling both eyes into one set of eight — would
> destroy exactly the structure the next slides exploit. The product is
> not a convenience; it is the carrier of the two-channel distinction.

**Transition cue:** *"So where does sixty-four = one plus seven plus seven
plus forty-nine come from — and why must the forty-nine not be thrown
away?"*

**Evidence note:** product and count `EXACT`; "alphabet not physiological
states" is the standing caveat.

---

## Slide 6 — The partition: 64 = 1 + 7 + 7 + 49 (15:00–19:00)

**On screen:** the derivation on stage — the ONLY full derivation in the
talk. Function space on T×T = (functions on T) ⊗ (functions on T); each
factor splits as constants ⊕ seven-dim non-constant part; the product
gives 1 ⊕ 7_L ⊕ 7_R ⊕ 49. The 8×8 grid shaded accordingly.

**Script (~540 words):**
> Here is the central derivation, and I will do it slowly because
everything later depends on it.
>
> Take the space of functions on one eight-state channel. It splits
> exactly into two pieces: the constant functions — dimension one — and
> the functions with zero mean — dimension seven. That seven is just
> "eight minus one": the non-constant directions, the ways a signal can
> vary across the eight states while averaging to nothing.
>
> Now take functions on the *pair* of channels. Because the pair is a
> Cartesian product, its function space is the tensor product of the two
> function spaces — this is a theorem of linear algebra, not a modeling
> choice. Distribute the product:
>
> each channel contributes (1 ⊕ 7); two of them give
> (1 ⊕ 7) ⊗ (1 ⊕ 7) = 1 ⊕ 7-left ⊕ 7-right ⊕ 49.
>
> Read the four terms slowly. **One** is the joint constant — the
> reference component, the part of any signal that does not vary at all.
> **Seven-left** varies only the left channel. **Seven-right** varies only
> the right. **Forty-nine** is the tensor product of the two
> seven-dimensional spaces — every possible combination of a left
> variation and a right variation. It is the *mixed* sector: the part of
> the space that cannot be attributed to either channel alone.
>
> Two warnings, both essential. First: this is a decomposition of
> *function spaces* — of possible signals defined on the alphabet — not
> a census of events that a trajectory produces. The event partition that
> dynamics actually visits is a different object, and I will keep them
> separate throughout. Second: forty-nine is the *largest* sector, not a
> residual or an error term. Any story about binocular interaction lives
> mostly here — and any encoding that discards the mixed block discards
> most of the joint structure.
>
> The natural next question: what does this decomposition *do* — is there
> an exact discrete calculus behind it, and what does the mixed term mean
> when we take differences?
>
> One more way to hold the picture: imagine any measurement on the
> sixty-four states — say, how often each paired configuration occurs.
> That measurement is a function on the product. The decomposition says
> it splits into four orthogonal pieces: a baseline level, a left-only
> pattern, a right-only pattern, and a genuinely joint pattern. Nothing
> is lost in the split — the pieces recombine exactly. What the
> decomposition buys us is the ability to ask, quantitatively: *how much
> of this signal is binocular?* — and to get a number, not an impression.
>
> And here is the honest status of that number in our data: when we
> applied this decomposition to simulated trajectories, the mixed
> sector carried the large majority of the *change* energy — around
> sixty to seventy-five percent — while the two single-channel sectors
> each carried roughly eight to fourteen percent of the changes, with
> the remainder in the constant part. Those are numerical findings on
> declared ensembles, not laws — but they show the decomposition is
> not decorative: it measures something real about how the encoded
> signal actually varies.

**Transition cue:** *"The same tensor structure gives an exact Leibniz
rule — and then we need derivatives on a discrete space at all."*

**Evidence note:** `EXACT CERTIFICATE` for the tensor decomposition;
both warnings are required caveats (function space ≠ event census).

---

## Slide 7 — ANOVA and the discrete Leibniz identity (19:00–22:00)

**On screen:** the ANOVA projector diagram (V₀, V_L, V_R, V_M as
orthogonal subspaces); beside it the identity
Δ(fg) = (Δf)g + f(Δg) + (Δf)(Δg) with the mixed term boxed.

**Script (~400 words):**
> Statisticians call this decomposition ANOVA — analysis of variance —
> when it is applied to data. Mathematically it is the orthogonal split of
> functions on the product into the four pieces we just derived, via
> explicit projection operators. The important point for us: it is
> *orthogonal*. The components can be measured independently, their
> energies add, and "how much of a signal lives in the mixed sector" is a
> well-defined measurable quantity — not a metaphor.
>
> There is a second exact identity that makes the mixed sector concrete
> when we ask about *change*. On a discrete space, the difference
> operator satisfies a Leibniz rule — but with a correction term:
>
> delta of f-times-g equals delta-f times g, plus f times delta-g,
> **plus delta-f times delta-g**.
>
> In continuous calculus that last term vanishes, because infinitesimals
> multiply to zero. On a discrete alphabet it does not — and
> structurally, it is a *mixed* object: it involves the variation of both
> factors at once. It is tempting to identify this correction term with
> the forty-nine sector. I will not do that: the resemblance is
> structural, and a canonical identification has not been proved. What we
> *can* say is that the discrete world has an exact analogue of the
> product rule, with a genuinely two-factor correction — and that both
> the tensor sector and the Leibniz remainder are places where
> binocular interaction formally lives.
>
> A small worked example makes the mixed term tangible. Take two binary
> signals f and g on one channel, each flipping between zero and one.
> Their product flips only when *both* flip — and the discrete Leibniz
> correction is exactly the term that detects that joint flip. On a
> continuum, joint infinitesimal motion is invisible; on an alphabet,
> it is a first-class citizen. That is why the forty-nine sector keeps
> reappearing wherever we ask "what do the two channels do *together*?"
>
> One boundary I want to draw explicitly, because it will matter on the
> dynamics slide: the Leibniz mixed term and the ANOVA mixed sector are
> *both* genuine two-factor objects, but they live in different
> mathematical worlds — one is a difference-operator correction, the
> other a function-space projection. Their similarity is suggestive,
> not an identification. We keep both, and we claim neither as the
> other.

**Transition cue:** *"Once we take differences seriously, we need the
whole discrete calculus — and that is where topology enters."*

**Evidence note:** ANOVA decomposition `EXACT`; Leibniz identity `EXACT`
as algebra; the Leibniz-mixed ↔ 49 identification is explicitly **not
claimed** (note 46 §2B).

---

## Slide 8 — The discrete calculus: cubical chains, FEEC, Hodge (22:00–25:00)

**On screen:** the Q6 cubical counts (64 vertices, 192 edges, 240 squares);
∂∘∂ = 0; a small diagram of the Hodge Laplacian Δ = dδ + δd. Label:
"a calculus on the 64-state space — machinery, not yet a perceptual claim".

**Script (~400 words):**
> If states can differ, we want to differentiate functions on them —
> gradients, fluxes, Laplacians. The Q6 alphabet carries a natural
> cubical structure: sixty-four vertices, one hundred ninety-two edges,
> two hundred forty square faces — each square being a pair of
> single-channel moves that commute. On this complex the boundary
> operator squares to zero: the boundary of a boundary is empty. That is
> the discrete shadow of one of the deepest facts in geometry.
>
> From there, the finite-element exterior calculus — FEEC — builds
> discrete differential forms: discrete analogues of functions, vector
> fields, and fluxes, with a discrete Hodge decomposition and Laplacians
> that respect the geometry of the complex. The Hodge Laplacian combines
> the exterior derivative with its adjoint: delta equals d-dagger plus
> d-dagger-d — the same structure as the continuous Hodge Laplacian, but
> finite and exact.
>
> Honest status, stated now so it frames everything after: the *operators*
> are constructed and partially certified. Convergence results hold under
> stated hypotheses; the choice of connection and the symmetry group of
> the complex are still open questions. This slide is machinery — the
> calculus available *on* the alphabet. Whether it describes anything
> biological is a separate, later question — and slide nine handles
> exactly that separation.
>
> Why cubical and not the more familiar simplicial complexes? Because the
> alphabet is a product: moves in the left channel and moves in the
> right channel commute — you can change left-then-right or right-then-
> left and arrive at the same state. That commutativity is exactly what
> square faces encode. The cubical structure is not an arbitrary
> choice; it is the geometry the product forces on us.
>
> To be concrete about what "machinery" means here: on this complex one
> can define a gradient — how a function changes across edges — a
> curl — how it circulates around faces — and a Laplacian combining
> both. These are the discrete versions of the operators of vector
> calculus, built so that the exact sequence property holds: gradient
> then curl is zero, curl then divergence is zero — the same
> conservation structure as in continuous physics, but finite and
> checkable.

**Transition cue:** *"So what do the Hodge and sheaf results actually
buy us — and what do they not?"*

**Evidence note:** cubical counts and ∂²=0 `EXACT`; FEEC/Hodge =
constructed operators, convergence `CONDITIONAL`; no perceptual claim.

---

## Slide 9 — What the operator results do — and do not — say (25:00–27:00)

**On screen:** two-column split: LEFT "certified" (exact finite matrices,
orthogonal connection properties, cubical identities); RIGHT "open"
(learned sheaf gains, GazeBaseVR real-data benchmark, transfer to Q6,
physiological meaning). Three-strata map: bridge B→C marked "OPEN".

**Script (~270 words):**
> A fast, honest inventory — this slide is the talk's firewall, so I will
> be blunt.
>
> On the certified side: exact Gram, stiffness and Hodge mass matrices
> for Zernike modes on the hemisphere; exact cubical identities on Q6;
> a Bochner–Weitzenböck decomposition in which the curvature term
> vanishes *trivially* for the tested orthogonal connection — correct
> mathematics, but not a discovery of flatness.
>
> On the open side: learned non-orthogonal sheaf maps *worsened* the
> benchmark; constrained variants did not beat the ordinary baseline;
> GazeBaseVR is an ingestion protocol, not yet a real-data result; and no
> operator certificate transfers to Q6 or to perception.
>
> The rule I ask you to hold onto: **an exact operator is not a validated
> model.** Every certificate here says "this computation is correct".
> None says "this is how the eye works". The bridge from the algebraic
> stratum to the observational stratum is still open — and saying so
> precisely is the point of the whole exercise.
>
> A concrete instance of the discipline: when a learned sheaf map
> *worsened* the benchmark, we reported the worsening — with its
> confidence interval — rather than tuning until it looked better. A
> negative numerical result, honestly labelled, is worth more than a
> positive one obtained by moving the goalposts.
>
> This is also where I answer the question I expect: "so what is it
> *for*?" The honest answer: it is infrastructure. Exact matrices,
> audited benchmarks, and a protocol for real data are the floor on
> which a future claim — if one ever comes — must stand. We are not
> claiming the building; we are certifying the foundation.

**Transition cue:** *"If the discrete side is now mapped, the honest next
step is to look at the continuous geometry it would have to encode."*

**Evidence note:** every bullet carries its status label on slide; this is
the talk's epistemic firewall slide.

---

## Slide 10 — La vesica: da supporto metrico a completamento binario (27:00–30:00)

**On screen:** due sfere congruenti centrate nei due punti oculari
(E_L, E_R) con raggio R=|F−E_E|; la loro intersezione (la vesica)
evidenziata e, separatamente, le due regioni di appartenenza alle
sfere. Accanto: `C1_sphere: b_E(P) = 1{|P−E_E| ≤ R}`. Didascalia:
"costruzione euclidea esatta — fornisce un predicato geometrico,
non un generatore di T, Fano o Q6".

**Script (~430 parole):**
> La vesica piscis è la regione comune a due sfere congruenti,
> centrate nei due punti di osservazione. La costruzione geometrica
> è esatta. Ma dobbiamo distinguere due domande: quanti punti
> canonici produce la geometria e quale informazione binaria
> possiamo estrarre da essa.
>
> I lavori precedenti hanno stabilito un limite preciso: la
> costruzione Vieth–Müller fornisce quattro punti canonici, non
> sette. Non possiamo quindi ottenere direttamente il piano di
> Fano dalla figura, né identificare la Tetraktys con una
> configurazione Fano.
>
> La nuova verifica cambia il problema. Non chiediamo più alla
> vesica di generare sette punti. Le chiediamo se possa fornire un
> osservabile binario distinto per ciascun occhio.
>
> Il candidato più semplice è l'appartenenza alla sfera di
> fissazione:
>
> b_E(P) = 1{|P−E_E| ≤ R},   R = |F−E_E|.
>
> È un predicato geometrico senza una soglia aggiunta: per ogni
> occhio, dice se il punto osservato appartiene o meno alla sua
> sfera di riferimento.
>
> L'audit ha confrontato otto candidati. I predicati condivisi,
> come disparità, Panum, appartenenza all'orottero e profondità,
> non distinguono i due canali. Due altri candidati apparentemente
> specifici per occhio sono invece complementari: misurano lo
> stesso grado di libertà con segno opposto. Il candidato C1
> supera questa degenerazione mediante testimoni geometrici
> analitici.
>
> A questo punto possiamo affiancare il bit C1 a due coordinate
> angolari binarie per occhio. Otteniamo così una codifica a tre
> bit, cioè un alfabeto di otto etichette per canale. Da qui la
> costruzione algebrica di Fano e del prodotto Q6 segue
> esattamente.
>
> Ma attenzione al confine: l'esistenza geometrica del bit è
> certificata nel modello; che il sistema visivo lo utilizzi come
> osservabile neurale, e che la sottile regione di differenza sia
> psicofisicamente risolvibile, resta aperto. E una misura onesta:
> sull'ensemble di prova vicino alla fissazione, le coppie
> congiunte (T_L, T_R) realizzate sono una frazione delle 64 —
> i due canali sono troppo correlati per riempire il prodotto.
> La vesica non disegna Fano: fornisce un predicato geometrico
> che può entrare in un completamento binario.

**Transition cue:** *"Due sfere danno un bit; due occhi danno la
geometria esatta della visione binoculare."*

**Evidence note:** quattro punti canonici `EXACT` (PR #1352);
C1_sphere canonico, eye-specific, senza soglia — `NUMERIC` su
griglia + witness analitici; copertura congiunta (T_L,T_R)
12/64 su ensemble vicino-alla-fissazione — `NUMERIC`, copertura
piena OPEN; uso fisiologico del bit OPEN (nota 50, PR #1427).

---

## Slide 11 — Vieth–Müller, Panum, and triangulation (30:00–34:00)

**On screen:** two eye centres, fixation point F, the front VM arc
(δ = 0), and a visibly thicker Panum band around it; rays to a generic
target. Labels in plain language first, symbols second.

**Script (~540 words):**
> Here is the binocular geometry done properly — and it corrects a common
> oversimplification that even appears in older versions of this story.
>
> Each eye gives a viewing direction. Two directions plus the baseline
> give triangulation: exact reconstruction in the ideal model. But
> "zero disparity" — the condition for a point to project to
> corresponding retinal locations — is not satisfied only at the
> fixation point. In the symmetric geometry, the locus of zero disparity
> is a *circle*: the front arc of it is the Vieth–Müller horopter.
> Points on that arc are seen as single and undistorted even though they
> are not at the fixation distance. The classical statement "disparity
> grows as we move away from fixation" is only a *local* description —
> along the front horopter, disparity is exactly zero.
>
> Around that ideal locus sits a *tolerance band*: Panum's fusional
> area. Small nonzero disparities are still fused by the visual system.
> The horopter is the ideal; Panum is the tolerance. Conflating them is
> the standard error — and our audits use a numerical band of zero point
> zero two radians, which I stress is an *audit parameter*, not a
> universal constant of human vision.
>
> One more precision, connecting back to slide ten: the generic
> binocular triangle is **not** a Vesica. For an eccentric target, the
> two eye-to-target distances differ — the triangle has two different
> radii, not the equal radii the vesica requires. The vesica remains a
> suggestive geometric cousin, not the actual shape of stereopsis.
>
> So stratum C now has its exact backbone: two projections, a
> zero-disparity locus, a tolerance band, and a reconstruction
> principle. What it does not yet have is a demonstrated bridge to the
> discrete alphabet — and that bridge is precisely the sampling
> question.
>
> Let me put numbers on the horopter, because the geometry is more
> concrete than the name suggests. For a baseline of about six and a
> half centimetres — a typical human interpupillary distance — the
> Vieth–Müller circle passes through the fixation point and curves
> behind the head. Points on its front arc appear at the same depth as
> fixation even though they are physically nearer or farther; the visual
> system reads them as lying on a curved surface, not a plane. That
> curved "horopter surface" is one of the classical facts of
> physiological optics — and in our audit it appears as an *exact*
> zero-disparity locus, not an approximation.
>
> And the practical consequence for the encoding question: because the
> horopter is curved, a *fronto-parallel* sampling of space — treating
> all fixation-distance planes as equivalent — systematically
> mislabels the geometry. Any discrete code built on the wrong
> reference surface inherits that bias. The Vieth–Müller locus is the
> correct zero-disparity reference; using anything else is a choice
> that must be justified, not assumed.
>
> Which brings us back to representation: given continuous observations,
> how do we choose a finite basis to describe them?

**Transition cue:** *"Given continuous observations, how do we choose a
finite basis to describe them?"*

**Evidence note:** VM horopter `EXACT` in the specified symmetric model;
Panum band `NUMERIC` audit parameter; triangulation `EXACT` ideal model;
physiological fusion `MODEL TO TEST`.

---

## Slide 12 — Zernike modes and the certified finite matrices (34:00–39:00)
## Slide 12 — Zernike modes and the certified finite matrices (34:00–36:30)

**On screen:** a few Zernike modes on a disk; then three labelled matrix
blocks — Gram, stiffness, Hodge mass — with status tags. Caveat line:
"seven modes = chosen subset, not canonical truncation".

**Script (~680 words):**
> To compare what two eyes receive, we need a common basis for
> image-like functions — a way to decompose a retinal image into named,
> comparable components. Zernike polynomials are the standard choice:
> an orthogonal basis on the disk, indexed by radial order and angular
> frequency — the same family used for telescope mirrors and for
> ophthalmic aberration corrections. Each mode has a name and a shape;
> a retinal signal becomes a list of coefficients.
>
> Two honest caveats before the mathematics. First: "seven modes per
**Script (~340 words):**
> One precision before the mathematics, because it matters: Zernike
> modes are not measured directly — they are coefficients we compute.
> In optics, an aberrometer reconstructs the wavefront and we expand
> it in the Zernike basis; with eye-tracking, we measure gaze
> trajectories and project the resulting spatial fields — occupancy,
> velocity — onto the same orthogonal basis on the disk. In both
> cases the modes are a *representation* we choose, not a quantity
> the instrument reports.
>
> So the honest formulation for our data is: we measure eye
> trajectories; we project the resulting spatial fields onto the
> Zernike basis; and we compare that continuous representation with
> the discrete Q6 decomposition — 64 joint states versus a smooth
> modal expansion. Zernike polynomials are the standard choice for
> the continuous side: an orthogonal basis on the disk, indexed by
> radial order and angular frequency — the same family used for
> telescope mirrors and ophthalmic aberration corrections. Each mode
> has a name and a shape; a retinal signal becomes a list of
> coefficients.
>
> Two honest caveats before the result. First: "seven modes per
> channel" — a number that appears in earlier versions of this story —
> is **not** a natural Zernike truncation. Cutting at radial order two
> gives six modes; order three gives ten. Seven is a *selected* set; if
> we keep it, we must say openly that we chose it — a modeling decision,
> not a discovered law.
>
> Second caveat, then the result: exact mathematics now exists one level
> down. On the stereographic hemisphere — the natural geometry for a
> retina mapped onto a sphere — the Zernike Gram matrix, the Galerkin
> stiffness matrix, and the Hodge mass matrices in form degrees zero,
> one and two have been computed *exactly*: rational arithmetic and
> logarithmic terms, no floating-point approximation, every identity
> verified. That is a real certificate — finite matrices, exact
> entries, reproducible.
>
> What it is not — and I want this boundary as sharp as the result:
> it is not spectral convergence; it is not a compatible finite de
> Rham complex; it is not a transfer to Q6; and it is not a perceptual
> result. The eye does not come equipped with a Gram matrix. What the
> certificate gives us is a *rigorous finite representation* — a place
> where modal analysis of binocular data could one day be done exactly
> rather than approximately, and where the discrete Hodge machinery of
> slide eight meets continuous image analysis.
>
> To make the modes concrete: the lowest orders are the ones an
> ophthalmologist recognizes — piston and tilt, defocus, astigmatism,
> coma, spherical aberration. Each coefficient measures one named
> distortion of the wavefront. Comparing the left and right coefficient
> vectors is therefore a *structured* comparison of the two eyes'
> inputs — far more informative than comparing raw pixel intensities,
> and exactly the kind of representation where an exact Gram matrix
> earns its keep.
>
> Let me say what those three matrices *are*, because the names are
> opaque. The **Gram matrix** records inner products between basis
> modes — it tells you how to measure angles and lengths in coefficient
> space. The **stiffness matrix** is the Galerkin discretization of the
> Laplacian — it encodes how modes couple through gradients, the
> discrete analogue of "how much does this mode bend". The **Hodge mass
> matrices** do the same job for differential forms in degrees zero,
> one and two — functions, fluxes, and area densities respectively.
> Together they are the finite algebraic skeleton of calculus on the
> hemisphere: exact entries, verified identities, no approximation.
>
> And the reason the hemisphere matters: the stereographic projection
> maps the retinal sphere — minus a point — conformally onto the disk,
> preserving angles. Zernike orthogonality on the flat disk is *not*
> the spherical inner product; the certified matrices use the correct
> spherical measure, which is exactly the kind of subtlety that makes
> "exact" worth saying.
>
> Notice the pattern, because it is the pattern of the whole talk:
> exact object first, interpretation strictly afterwards. The matrices
> are certified; the claim that they describe vision is not — and we do
> not make it.

**Transition cue:** *"With a modal language for images and a discrete
alphabet for states, we can ask whether other exact discrete structures
> rather than approximately.
>
> The reason the hemisphere matters: stereographic projection maps the
> retinal sphere conformally onto the disk, preserving angles. Zernike
> orthogonality on the flat disk is *not* the spherical inner product;
> the certified matrices use the correct spherical measure — exactly
> the kind of subtlety that makes "exact" worth saying.
>
> Notice the pattern, because it is the pattern of the whole talk:
> exact object first, interpretation strictly afterwards.

**Transition cue:** *"With a modal language for images and a discrete
alphabet for states, we ask whether other exact discrete structures
resonate with Q6 — starting with the oldest one."*

**Evidence note:** Gram/stiffness/Hodge masses `EXACT_CERTIFICATE`
(#1417–#1419); "seven modes" `MODEL CHOICE`; convergence/transfer/real
data `OPEN`.

---

## Slide 13 — Fibonacci and Zeckendorf: encodings without a canonical law (39:00–41:00)
## Slide 13 — Fibonacci and Zeckendorf: encodings without a canonical law (36:30–37:45)

**On screen:** Fibonacci recurrence; a Zeckendorf expansion; eight Q6
labels; a **dotted** arrow marked "non-canonical encoding".

**Script (~270 words):**
> The first resonance test uses the oldest discrete structure in the
> story: Fibonacci numbers and Zeckendorf representations — the theorem
> that every positive integer is uniquely a sum of non-consecutive
> Fibonacci numbers. Beautiful, exact, and ancient.
>
> We have constructed explicit maps from these representations to the
> eight Q6 labels. The honest result is threefold. The maps exist — that
> part is exact. They are **non-canonical** — several incompatible
> choices work, and the obvious positional one is tautological: it just
> repackages the label, proving nothing. And the decisive obstruction:
> no constructed encoding preserves the group law of the alphabet — the
> carry structure of Fibonacci arithmetic does not match the binary
> structure of F-two-cubed, and a finite-state automaton preserving the
> operation does not exist in the tested family.
>
> So the correct sentence is not "Fibonacci is Q6". It is: *encodings
> exist; canonical algebraic compatibility remains open.* That negative
> result is itself informative — it tells us the alphabet's group
> structure is doing real work, and cannot be casually identified with
> any numeral system that happens to have eight symbols.
>
> It is worth being explicit about what would count as success here,
> because the standard is high by design. A *canonical* map would have
> to be forced by the structures themselves — defined without arbitrary
> choices, compatible with the group operation, and stable under the
> natural symmetries. None of the constructed encodings meets all three
> criteria. The search is now a precisely formulated obstruction
> problem, which is more valuable than a vague hope.
**Script (~180 words):**
> The first resonance test uses the oldest discrete structure in the
> story: Fibonacci numbers and Zeckendorf representations — every
> positive integer uniquely a sum of non-consecutive Fibonacci numbers.
> Beautiful, exact, ancient.
>
> We constructed explicit maps from these representations to the eight
> Q6 labels. The honest result is threefold: the maps exist; they are
> **non-canonical** — several incompatible choices work, and the obvious
> positional one is tautological; and no constructed encoding preserves
> the group law — Fibonacci carry structure does not match binary
> F-two-cubed, and no finite-state automaton preserving the operation
> exists in the tested family.
>
> So the correct sentence is not "Fibonacci is Q6". It is: *encodings
> exist; canonical algebraic compatibility remains open.* A negative
> result that tells us the alphabet's group structure is doing real
> work.

**Transition cue:** *"A second resonance test has a stronger — but
different — outcome."*

**Evidence note:** maps `EXACT` but non-canonical; tautology and
group-law obstruction documented (notes 14/19/24); automaton `OPEN`.

---

## Slide 14 — C60 and A5: a constructed bijection, an open meaning (41:00–43:00)
## Slide 14 — C60 and A5: a constructed bijection, an open meaning (37:45–39:00)

**On screen:** truncated icosahedron (60 vertices) ↔ A₅ (60 elements);
solid arrow "explicit bijection — PR #1349"; dotted arrow "interpretation
OPEN". Class sizes: 1+15+20+12+12.

**Script (~270 words):**
> The second resonance test involves the icosahedral structure — fitting,
> since our test object is a ball whose panels are pentagons and
> hexagons.
>
> The truncated icosahedron has sixty vertices; its rotational symmetry
> group, A-five, has sixty elements. Earlier versions of this story said
> the correspondence was not yet built. It now is: an explicit bijection
> between the vertex set and the group elements, with the conjugacy-class
> structure verified — and a correction worth stating: the twenty-four
> order-five rotations split into **two** classes of twelve, not one.
>
> What this is not: a claim that the ball *is* A-five, or that vertices
> correspond to group elements physiologically. A bijection between two
> sixty-element sets is a finite fact. Its meaning — dynamical,
> perceptual, or merely numerical — remains open. But it is the strongest
> *positive* discrete correspondence we have, and it stands in deliberate
> contrast to the Fibonacci case: there, encodings exist but none is
> canonical; here, one correspondence is constructed and its
> interpretation is the open part.
>
> A word on why this slide follows the Fibonacci one so directly: both
> are *resonance tests* — we take a second, independently famous
> discrete structure and ask whether Q6's alphabet resonates with it.
> Fibonacci answered "encodings exist, none canonical". The icosahedral
> group answers "a correspondence is constructed, its meaning is open".
> The two answers are deliberately different in kind — one negative,
> one positive-but-uninterpreted — and together they calibrate how much
> weight any single numerical coincidence deserves.

**Transition cue:** *"Both resonance tests are static. The ball was
promised as our dynamical test — here it returns."*
**Script (~160 words):**
> The second resonance test involves the icosahedral structure —
> fitting, since our test object is a ball whose panels are pentagons
> and hexagons.
>
> The truncated icosahedron has sixty vertices; its rotational symmetry
> group, A-five, has sixty elements. An explicit bijection between them
> is now constructed, with conjugacy classes verified — including a
> correction: the twenty-four order-five rotations split into **two**
> classes of twelve.
>
> What this is not: a claim that the ball *is* A-five. A bijection
> between two sixty-element sets is a finite fact; its meaning remains
> open. But it is the strongest *positive* discrete correspondence we
> have — deliberately contrasted with Fibonacci: there, encodings
> exist but none is canonical; here, one correspondence is constructed
> and its interpretation is the open part.

**Transition cue:** *"Both resonance tests are static. Now the question
changes: does any of this describe eyes that actually move?"*

**Evidence note:** bijection `EXACT`/constructed (#1349); class split
corrected; interpretation `OPEN`.

---

## Slide 15 — The ball returns: encoding versus prediction (43:00–46:00)

**On screen:** continuous trajectory with force arrows (gravity, drag,
Magnus); below it the same trajectory as Q6 labels; occupancy bar: ~5–7 of
64 states. Status banner: "encoding validated / prediction OPEN".

**Script (~400 words):**
> Remember the ball from minute three? Here is what the audits actually
> found — and I will be precise, because this is the result most easily
> oversold.
>
> The dynamical model is standard: gravity, quadratic drag, and a Magnus
> term for a spinning ball. The impulse relation — force integrated over
> time equals change in momentum — is exact. The coefficients need
> calibration; that part is engineering, not controversy.
>
> The Q6 question is different: feed the binocular observations of the
> trajectory into the zone code — the certified map from eight zones per
> eye to the F-two-cubed labels — and ask what the sixty-four-state
> sequence looks like. Answer: it is a valid encoding. It distinguishes
> different trajectories. It visits only about five to seven of the
> sixty-four states, because the quantization is coarse — and we showed
> that making the eye model spherical changes almost nothing; the
> bottleneck is the discretization itself, not the eye geometry.
>
> And the harder question — does the sequence *predict* the next state?
> Across five audits — threshold placement, extended state with
> transition variables, multi-scale refinement, coverage studies,
> seed replication — **no robust predictive gain**. The information
> content is real but small: a few tenths of a bit about phase. The
> one-eye-only change events exist but are rare and resolution-
> dependent — roughly one percent in the hundred-trajectory ensemble —
> so the mixed sector dominates observed dynamics without being the
> only possibility.
>
> The honest verdict: Q6 is a structured encoding of the observation,
> not yet a law of dynamics. The ball was the test; the test is
> reported, not hidden.
>
> And let me be equally precise about what *would* change the verdict,
> because a negative result without a falsification path is just a
> dead end. The prediction problem could yield to: richer trajectory
> ensembles that actually populate more of the sixty-four states;
> adaptive or finer zone boundaries; state variables that capture the
> continuous variation the quantization currently discards; or real
> binocular data where the statistics differ from simulation. Each is
> a concrete, testable direction — which is why I call this OPEN
> rather than FAILED.

**Transition cue:** *"Before the synthesis, one last look at the branches
that must not be mistaken for consequences."*

**Evidence note:** dynamics model `STANDARD`+calibration; zone→T map
`EXACT`; occupancy/prediction `NUMERIC`/`OPEN`; coupling rates `NUMERIC`
ensemble-dependent.

---

## Slide 16 — Parallel branches: visible, separate, not consequences (46:00–48:00)

**On screen:** the three-strata map centre; three side lanes —
(algebraic: Vesica/Eisenstein arithmetic, Q(ζ₁₅) Minkowski lattice) ·
(discrete resonances: Fibonacci/Zeckendorf, C60/A5) · (physical
hypotheses: holography/Orch OR, PSU–Anti-Twin). One line each. No arrows
into Q6.

**Script (~270 words):**
> I want to end the scientific content by fencing off three families of
> results, because the strongest temptation in this material is to connect
> everything into one story. Resist it — the fences are part of the
> science.
>
> **Algebraic branches:** the Vesica–Eisenstein arithmetic is exact but
> parallel — a norm computation, not a generator. The cyclotomic field
> Q-of-zeta-fifteen embeds in four complex dimensions with a certified
> Minkowski covolume — interesting lattice geometry, no map to Q6, no
> quasicrystal, no cut-and-project window.
>
> **Discrete resonances:** Fibonacci encodings are non-canonical;
> C60–A5 is a constructed bijection with open meaning. Both are *about*
> Q6, not *of* Q6.
>
> **Physical hypotheses:** holography, Orch OR, and the PSU–Anti-Twin
> ansatz are research hypotheses — physically motivated, mathematically
> unproved, and **not** consequences of anything certified here.
>
> The unification in this programme is methodological: explicit maps,
> audited losses, honest labels. Not ontological. That distinction is
> the difference between a research architecture and a claim of a final
> theory.
>
> Notice what is *absent* from this slide: no arrow from any parallel
> branch into the main chain, and no arrow from the main chain into the
> physical-hypothesis lane. Every connection we actually audited is on
> the centre map; everything here is a research direction that shares
> vocabulary with Q6 but has not been shown to share structure. Keeping
> that boundary visible is what makes the certified part of the talk
> trustworthy.

**Transition cue:** *"Which brings me to the map itself — the audit of
every bridge we crossed."*

**Evidence note:** every lane carries its status; no arrow implies
derivation.

---

## Slide 17 — The bridge audit: maps, losses, statuses (48:00–49:00)

**On screen:** the bridge table — one row per transition:

| Bridge | Map | Preserved | Lost | Status | Next test |
|---|---|---|---|---|---|
| world→light→eyes | physics+optics | radiometry | spectrum detail | model | — |
| eyes→signals | LMS/metamers | 3 cone dims | 78-dim kernel | EXACT (model) | real spectra |
| signals→geometry | triangulation | 3D position | image detail | EXACT (ideal) | noise/real data |
| geometry→zones | cyclopean sampling | zone labels | metric detail | NUMERIC | adaptive zones |
| zones→Q6 | zone→T map | F₂³ structure | within-zone info | EXACT_CERT | finer grids |
| Q6→dynamics | transition code | trajectory ID | predictive law | OPEN | independent ensembles |
| Q6↔Fibonacci | encodings | injectivity | group law | OPEN | canonical map? |
| C60↔A5 | bijection | set structure | interpretation | EXACT/OPEN | physical test |
| Vesica→bit per occhio | b_E(P)=1{|P−E_E|≤R} | appartenenza alla sfera di riferimento | distanza esatta e posizione interna | geometrico esatto nel modello | validazione psicofisica |
| Tre bit→T | (sgn h, sgn v, b_E) | tre etichette binarie | valori angolari e metrici | esatto come codifica; scelta fisiologica aperta | confronto con mappa zona→T |
| T→Fano→Q6 | somma in F₂³, prodotto | incidenza e partizione 1+7+7+49 | geometria euclidea diretta | CERTIFICATO ESATTO | copertura congiunta 64 stati |

**Script (~140 words):**
> Here is the whole talk compressed into its method. Every arrow we
> crossed is a map with a stated domain, a stated loss, and a stated
> status. Some are exact certificates; some are numerical findings on
> declared ensembles; some — the predictive dynamics, the canonical
> Fibonacci law, the meaning of A-five — are open.
>
> This table is the deliverable. Not a unified theory — an *audited*
> pathway, where every claim knows its evidence level.
>
> Read it as a research programme, not a scoreboard. Some rows are
> exact certificates — including the new algebraic completion from
> three bits to Fano and Q6; some are numerical findings on declared
> ensembles; some — the predictive dynamics, the canonical Fibonacci
> law, the meaning of A-five, the physiological status of the vesica
> bit — are open. The point is
> not that we have solved the pipeline; it is that we can now say,
> for every stage, precisely how far the evidence reaches.

**Transition cue:** *"And that is the programme I want to leave you
with."*

**Evidence note:** the table is the issue's required 7-field bridge audit
compressed; full version in appendix.

---

## Slide 18 — Closing: what is established, what comes next (49:00–50:00)

**On screen:** three takeaways + three falsifiable next tests.

**Script (~140 words):**
> Three takeaways. First: the discrete algebra is exact — the product,
> the partition, the calculus on sixty-four states; those are
> certificates, not analogies. Second: the observation geometry has an
> exact backbone — Vieth–Müller, Panum as tolerance, triangulation —
> but the bridge from continuous observation to discrete code is audited,
> not automatic. Third: the dynamics is the open frontier — Q6 encodes
> trajectories but does not yet predict them.
>
> The next tests are concrete: independent trajectory ensembles for
> predictive skill; real binocular data — the GazeBaseVR protocol is
> ready; and a canonical-map question for Fibonacci that is now precisely
> formulated. The programme continues where the certificates end.
## Slide 15 — Il ritorno: dalla pallina ai dati oculari reali (39:00–44:00)

**On screen:** top — the ball trajectory as a Q6 label strip (~5–7 of
64 states visited, greyed); bottom — GazeBaseVR pipeline diagram:
paired (L,R) gaze samples → per-eye deviation → certified zone→T map →
joint 8×8 state grid, occupancy bar **63/64**; result cards:
persistence 0.887 · gated Q6 0.517 vs marginal 0.287 · log-loss 0.905 vs
1.608. Status banner: "NUMERIC — 24 subjects, 17/7 split — not
physiological validation".

**Script (~720 words):**
> Ricordate la pallina del minuto tre? Ecco cosa hanno trovato davvero
> gli audit — e sarò preciso, perché questo è il risultato più facile da
> sovra-esporre.
>
> Il modello dinamico è standard: gravità, resistenza quadratica, un
> termine di Magnus per una palla rotante. La relazione impulso-forza è
> esatta; i coefficienti richiedono calibrazione — ingegneria, non
> controversia. La domanda Q6 era diversa: alimentare le osservazioni
> binoculari della traiettoria nella mappa zona→T certificata e
> chiedere che cosa appare la sequenza di sessantaquattro stati.
> Risposta: è una codifica valida, distingue traiettorie diverse — ma
> visita solo circa cinque-sette stati su sessantaquattro, perché la
> quantizzazione è grossolana. E il test predittivo, su cinque audit
> indipendenti: **nessun guadagno robusto**. Onesto: Q6 era una
> codifica strutturata, non ancora una legge della dinamica.
>
> Adesso la domanda vera. Qualcuno può legittimamente chiedere: tutto
> questo descrive mai occhi veri? Allora smettiamo di costruire
> esempi artificiali. Prendiamo un archivio reale di osservazioni
> oculari: **GazeBaseVR**.
>
> Oltre cinquemila registrazioni binoculari — quattromilaventidue
> file di dati — di **quattrocentosette partecipanti unici**,
> campionati a
> 250 hertz, in task di vergenza, inseguimento liscio e saccadi
> casuali. L'archivio è verificato: hash e CRC completi, provenienza
> Figshare documentata. Nessun dato grezzo nel repository — gli script
> leggono lo zip direttamente.
>
> La codifica è la cosa importante, e fatela con attenzione. Non due
> serie oculari indipendenti: **campioni binoculari appaiati**. Per
> ogni istante, l'occhio sinistro e il destro producono una
> deviazione rispetto allo stimolo; ogni deviazione attraversa la
> stessa mappa zona→T certificata — otto zone, otto etichette F₂³ —
> e la coppia di etichette forma lo stato congiunto Q6, da zero a
> sessanta-tré.
>
> E qui il primo risultato che cambia il quadro: **sessantatré stati
> su sessantaquattro vengono effettivamente visitati**. Nella
> simulazione erano cinque-sette. I dati reali esplorano lo spazio di
> stato in un modo che il nostro modello sintetico non riusciva nemmeno
> a immaginare. L'informazione mutua fra i due canali è bassa —
> zero virgola due bit — ma non nulla: i due occhi si parlano.
>
> Ora il test vero: Q6 riesce a prevedere dove si sposta lo sguardo?
> Serve distinguere tre problemi diversi, perché confonderli è il modo
> più facile di mentire a se stessi. Primo: prevedere che lo sguardo
> *rimanga* — banale, accuratezza zero virgola ottantanove, e non
> dice niente. Secondo: prevedere *che* avviene un cambiamento.
> Terzo — il interessante — prevedere *quale* stato arriva,
> sapendo che un cambiamento è avvenuto.
>
> Per il terzo costruiamo un predittore "change-gated": un Markov
> congiunto addestrato solo sulle transizioni di cambiamento, su uno
> split rigoroso per partecipante — diciassette soggetti per il
> training, sette mai visti per il test — e valutato esclusivamente
> sulle transizioni in cui lo stato cambia davvero.
>
> Il risultato: **accuratezza zero virgola cinquantasette contro zero
> virgola ventottootto del baseline marginale** — il prodotto delle
> statistiche dei due canali separati. In log-loss: zero virgola nove
> contro uno virgola sei. E il controllo negativo — mescolare il
> tempo, distruggere la struttura sequenziale — riporta le prestazioni
> al livello marginale. La struttura è reale, non un artefatto.
>
> E le precise, perché questo NON è il risultato che vorreste
> sentire travestito. Ventiquattro soggetti nell'ensemble selezionato,
> non i quattrocentosette: è un campione, non una validazione
> fisiologica. La codifica usa angoli con l'approssimazione κ —
> l'angolo di rotazione oculare è piccolo e approssimato. I bordi
> delle zone sono condizionali, non canonici. Due task — video e
> lettura — sono esclusi perché lo stimolo non ha coordinate
> confrontabili. La generalizzazione all'intero dataset e ad altri
> task è **aperta**.
>
> Ma il contrasto con la pallina è il punto: la simulazione visitava
> cinque-sette stati e non prediceva nulla; i dati reali visitano
> sessantatré stati e la codifica congiunta contiene informazione
> predittiva misurabile sulle transizioni. Non abbiamo dimostrato come
> funziona il cervello. Abbiamo ottenuto qualcosa di più interessante
> di un'analogia geometrica: **una prima evidenza quantitativa che la
> codifica congiunta può contenere informazione predittiva**.
> Adesso dobbiamo capire perché.

**Transition cue:** *"E per capire perché, dobbiamo costruire gli
operatori che muovono l'informazione fra gli stati — le sheaf."*

**Evidence note:** GazeBaseVR `NUMERIC` (PR #1432, audits/GAZEBASEVR_Q6.json):
63/64 states, MI 0.222 bit, 24 subjects 17/7 split, ~3.8M transitions,
gated acc 0.517 vs marginal 0.287, ll 0.905 vs 1.608, shuffle control
≈ marginal. Simulation occupancy 5–7/64 `NUMERIC`. κ-angle, CONDITIONAL
zone edges, VID/TEX excluded, generalization `OPEN`. Not physiological
validation.

---

## Slide 16 — Sheaf, D6 e Weitzenböck: l'aggiornamento più recente (44:00–47:30)

**On screen:** the D0–D6 level diagram (D0–D3 ordinary geometry · D4
Q6 discrete · D5 light propagation · D6 observation/reconstruction,
explicit operators between levels — "not seven spatial dimensions");
beneath it the sheaf cartoon: Q6 nodes, restriction arrows, Laplacian;
result strip: graph 12.1391% · spherical sheaf 12.1393% · **learned
sheaf 12.3406%** — worse. Then the Bochner–Weitzenböck box:
A = B + F, with F = 0, B = A for LC orthogonal transports. Status tags:
`NUMERIC negative result` / `EXACT for this operator class`.
New strip: degree-one covariant audit — D0/D1 on the 240 faces,
‖D1D0‖_F = face-holonomy defect; cube Bianchi product = identity on
all 160 cubes for SO(2) and SO(3) links.

**Script (~500 words):**
> Per capire perché la codifica congiunta contiene informazione, serve
> un linguaggio per il trasporto dell'informazione fra stati. È la
> domanda che ha guidato le ultime tre linee di lavoro — e una di
> esse ha prodotto un risultato che non dobbiamo nascondere.
>
> La prima è un'architettura, non un teorema. Abbiamo organizzato il
> programma in **sette livelli — D0 a D6**: D0–D3 geometria ordinaria,
> D4 la struttura discreta Q6, D5 la propagazione fisica della luce,
> D6 l'osservazione e la ricostruzione. Non sono sette dimensioni
> spaziali: sono livelli differenti collegati da operatori espliciti.
> Ogni freccia è una mappa auditata — la stessa disciplina della
> slide diciassette, applicata all'architettura.
>
> La seconda linea è la più concreta: una **sheaf binoculare**. In
> una sheaf, ogni nodo è uno stato Q6 e ogni collegamento trasporta
> informazione secondo regole di restrizione; il Laplaciano misura
> l'inconsistenza complessiva. Abbiamo costruito un benchmark
> sintetico — duemilaventicinque stimoli, cinquantotto stati su
> sessantaquattro osservati nel training, e circa il settantasette per
> cento della massa concentrata nel settore misto da quarantanove —
> e misurato l'errore di ricostruzione per tre modelli.
>
> Il risultato va detto con le parole giuste: **grafo ordinario,
> dodici virgola quattordici per cento di errore relativo medio;
> sheaf sferica, praticamente uguale; sheaf con restrizioni apprese
> dal dato — peggio, dodici virgola trentaquattro.** Abbiamo provato a
> rendere intelligente la rete — a imparare quali informazioni ogni
> collegamento deve trasportare — e la rete ha sbagliato di più.
>
> Non è un fallimento da nascondere. È un risultato che ci dice dove
> la nostra ipotesi non funziona: le restrizioni geometriche che
> avevamo scelto non catturano la struttura che i dati richiedono.
> E ci porta a una domanda più interessante: **quale struttura
> geometrica deve avere davvero un operatore perché migliori la
> ricostruzione?**
>
> La terza linea è il collegamento diretto con Guadagnuolo: la
> decomposizione di **Bochner–Weitzenböck**. Ogni Laplaciano si
> scrive come A = B + F — una parte di Bochner, legata alla
> curvatura, e una parte di Forman, legata alla combinatoria. Per il
> Laplaciano Q6 con trasporti ortogonali di Levi-Civita abbiamo
> dimostrato: **F = 0, quindi B = A**. Attenzione a cosa NON dice:
> non che la curvatura geometrica sia zero — dice che per questa
> particolare classe di operatori di grado zero, la decomposizione
> non produce un termine locale di Forman non banale. È un'identità
> strutturale esatta, e il punto in cui la nostra matematica incontra
> il linguaggio del vostro programma.
>
> E c'è un quarto risultato, piccolissimo e rigoroso. Sulla stessa
> struttura a cubi abbiamo costruito il **curl covariante di grado
> uno**: ogni faccia quadrata misura il difetto di olonomia dei
> trasporti lungo il suo bordo — ed è esattamente lì che vive la
> curvatura discreta. Poi abbiamo dimostrato la **identità di
> Bianchi cubica**: su ciascuno dei centosessanta cubi tridimensionali,
> i sei olonomi delle facce, riportati a un vertice comune con le
> coniugazioni giuste e moltiplicati nell'ordine del permutoedro,
> danno esattamente l'identità. Verificata su connessioni piatte,
> generiche e — il controllo che conta — su trasporti **SO(3)** non
> abeliani, dove l'ordine dei fattori è essenziale: invertito,
> l'identità fallisce su tutti i centosessanta cubi. Attenzione al
> confine: questa è un'identità di reticolo esatta, **non** la
> Bianchi del continuo, e non identifica nulla con la curvatura di
> Cartan. Ma è la prima volta che la nostra struttura discreta
> soddisfa un'identità esatta di olonomia — il precursore discreto
> delle identità covarianti del continuo, non l'identità differenziale
> vera e propria.
>
> E il recinto delle branche parallele resta: Fibonacci, C60,
> l'aritmetica di Vesica, le ipotesi fisiche — sono direzioni di
> ricerca che condividono vocabolario con Q6, non conseguenze di ciò
> che è certificato. I confini restano visibili.

**Transition cue:** *"Il quadro completo sta in una tabella — ogni
freccia, la sua mappa, ciò che conserva, ciò che perde, il suo
stato."*

**Evidence note:** D0–D6 `ARCHITECTURE` (#1429); sheaf benchmark
`NUMERIC` negative — learned sheaf worse (#1430); Bochner–Weitzenböck
F=0, B=A `EXACT for LC orthogonal transports on Q6` (#1431); degree-one
covariant curl + cubical Bianchi on all 160 cubes `NUMERIC` lattice
identity, SO(3) order control (#1448); parallel branches fenced.

---

## Slide 17 — La mappa dei ponti: mappe, perdite, stati (47:30–49:00)

**On screen:** the bridge table — one row per transition:

| Ponte | Mappa | Preserva | Perde | Stato | Prossimo test |
|---|---|---|---|---|---|
| mondo→luce→occhi | fisica+ottica | radiometria | dettaglio spettrale | modello | — |
| occhi→segnali | LMS/metameri | 3 dim coni | kernel 78-dim | EXACT (modello) | spettri reali |
| segnali→geometria | triangolazione | posizione 3D | dettaglio immagine | EXACT (ideale) | rumore/dati reali |
| geometria→zone | campionamento ciclopico | etichette zona | dettaglio metrico | NUMERIC | zone adattive |
| zone→Q6 | mappa zona→T | struttura F₂³ | info intra-zona | EXACT_CERT | griglie più fini |
| Q6→dinamica pallina | codice transizione | ID traiettoria | legge predittiva | OPEN | ensemble indipendenti |
| GazeBaseVR→Q6 | campioni appaiati→stati congiunti | 63/64 stati occupati | κ-angle, bordi condizionali | NUMERIC | tutti i 407 soggetti |
| Q6→previsione | Markov congiunto gated | 0.517 vs 0.287 | solo cambiamenti | NUMERIC | order-2, altri task |
| Q6↔Fibonacci | codifiche | iniettività | legge di gruppo | OPEN | mappa canonica? |
| C60↔A5 | corrispondenza biunivoca | struttura d'insieme | interpretazione | EXACT/OPEN | test fisico |
| Vesica→bit per occhio | b_E(P)=1{|P−E_E|≤R} | appartenenza sfera | distanza esatta | geometrico esatto | validazione psicofisica |
| Tre bit→T | (sgn h, sgn v, b_E) | tre etichette binarie | valori angolari | esatto come codifica | confronto mappa zona→T |
| T→Fano→Q6 | somma F₂³, prodotto | incidenza, partizione | geometria euclidea | CERTIFICATO ESATTO | copertura congiunta |

**Script (~200 words):**
> Ecco l'intero incontro compresso nel suo metodo. Ogni freccia che
> abbiamo attraversato è una mappa con dominio dichiarato, una
> perdita dichiarata e uno stato dichiarato. Alcune sono certificati
> esatti — comprese le righe nuove in basso: la codifica GazeBaseVR→Q6
> e la previsione gated, che sono **numeriche**, non certificate.
> Altre — la dinamica predittiva della pallina, la legge canonica di
> Fibonacci, il significato di A-cinque, lo stato fisiologico del
> bit di Vesica — sono aperte.
>
> Questa tabella è il deliverable. Non una teoria unificata: un
> percorso **auditato**, dove ogni affermazione conosce il proprio
> livello di evidenza. Si legge come programma di ricerca, non come
> tabellone — e le due righe centrali nuove, GazeBaseVR→Q6 e
> Q6→previsione, sono la prova che il programma ha cominciato a
> produrre numeri, non solo certificati.
>
> Guardate la colonna "Stato" dall'alto in basso: modelli, certificati
> esatti, numerica su ensemble dichiarati, ipotesi aperte. La
> transizione dal basso verso l'alto è il percorso che abbiamo
> percorso in questi cinquanta minuti — e la riga di previsione è
> l'unica che si è mossa grazie ai dati reali.

**Transition cue:** *"E questo è il programma che voglio lasciarvi."*

**Evidence note:** the table is the issue's required 7-field bridge
audit compressed; full version in appendix.

---

## Slide 18 — Chiusura: una struttura diventa interessante quando prevede (49:00–50:00)

**On screen:** the guiding sentence large; three experiments as three
cards: (1) GazeBaseVR completo — 407 partecipanti, task indipendenti;
(2) codifica Vesica/C1 vs standard; (3) Markov order-2 e modelli
temporali più ricchi. No victory lap — a research programme.

**Script (~140 words):**
> Abbiamo costruito un alfabeto. Abbiamo dimostrato come si
> organizza. Abbiamo trovato una geometria che può contribuire a
> definirne gli osservabili. Abbiamo costruito operatori per
> confrontare le informazioni. E abbiamo scoperto che la dimensione
> matematica dello spazio non coincide necessariamente con quella che
> le osservazioni riescono a esplorare.
>
> La domanda non è più soltanto come costruire sessantaquattro stati.
> È: quali di questi stati sono effettivamente accessibili, quali
> relazioni conservano informazione, quali operatori riescono a
> ricostruirla?
>
> **Una struttura matematica non diventa interessante quando riesce a
> rappresentare tutto. Diventa interessante quando ci permette di
> prevedere qualcosa che non abbiamo ancora osservato.**
>
> È qui che la matematica incontra l'esperimento — e i tre test sono
> concreti: ripetere su tutti i soggetti e task indipendenti;
> confrontare la codifica standard con quella di Vesica/C1; verificare
> se il vantaggio predittivo sopravvive a Markov di ordine due.

**Final questions on screen:**
1. Which information should a discretization preserve?
2. Which invariant certifies that preservation?
3. Can the representation predict transitions on independent data?

---

## Appendix pointer

Dense material displaced from the main talk — cubical chain details,
full Vesica/Eisenstein arithmetic, the GL(3,2) conditional refinement,
the complete PR-by-PR status table, speaker formula pronunciations,
and the 10-minute Q&A bank — lives in `49_appendice_tecnica.md` and in
note 45 §"discussion".
the issue-#1424 thread.
