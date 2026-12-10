# Q6: theorem bridge between Adiprasito, AHK, Giesler and Hodge–Kodaira theory

**Status:** OPEN — synthesis/dependency specification. This document does not claim that Adiprasito Theorem 9.2 has been proved for Q6. It separates established results, verified results in distinct theories, conditional transfers and open bridge lemmas.

**Scope:** the Q6 Adiprasito programme, with explicit cross-references to the AHK–Giesler primitive-Hodge programme. The two constructions are not identified unless a map with the required algebraic/topological properties is constructed.

## 1. Executive conclusion

There are three mathematically distinct objects in the current repository:

1. **The Adiprasito object:** a triangulated rational homology manifold (in the current S6 target, a PL 6-sphere) together with the métro/railway data, its hereditary local structure, Artinian reductions, socle quotients and Lefschetz element.
2. **The AHK object:** the Chow ring of the rank-six Q6 represented matroid / type-A5 braid fan. This is a five-dimensional smooth projective toric situation with a proven Hard Lefschetz and Hodge–Riemann package.
3. **The Giesler object:** interior Jacobian modules of a nondegenerate Laurent hypersurface in the permutohedral toric fivefold, identified with primitive Hodge components of a smooth projective fourfold.

The second and third objects have a substantial exact bridge in the repository (PR #1228, merged into `main` on 10 December 2026). The first object remains a separate topological and combinatorial construction. No theorem currently identifies its Artinian/socle algebra with either the AHK Chow ring or a Giesler interior Jacobian module.

The right strategy is therefore **not** to add more unrelated numerical audits. It is to prove the missing maps and implication lemmas in the dependency chain below, while preserving separate status labels for each object.

## 2. Adiprasito Theorem 9.2: target and current Q6 instances

Primary source: Karim Adiprasito, *Combinatorial Lefschetz Theorems Beyond Positivity*, Theorem 9.2 and §§7, 9.3–9.4, [arXiv:1812.10454](https://arxiv.org/abs/1812.10454).

The theorem concerns a triangulated rational (d−1)-manifold M, the specified generic Artinian reductions and socle quotients B^k(M), and a generic degree-one Lefschetz element. Its conclusion is the relevant Lefschetz isomorphism
\[
B^k(M)\xrightarrow{\;\ell^{d-2k}\;}B^{d-k}(M)
\]
in the range and under the hypotheses stated in the paper. The manifold version in §9.3 replaces the spherical acyclicity assumptions by the two inclusion-injectivity conditions (5′) and (6′), together with the railway and hereditary hypotheses. The exact theorem statement, quantifiers and definitions must always be checked against the primary source; this summary is a dependency guide, not a substitute for that transcription.

Two Q6 targets must not be mixed:

| Target | Parameters | Homology required by (5′)–(6′) | Current scope |
|---|---:|---|---|
| Cubical handlebody double / M3 | d=4, k=2 | Through degree k−2=0: H0 | Earlier 3D handlebody/railway model |
| Current S6 republic target | d=7, k=3 | Through degree k−2=1: H0 and H1 | Current 6D PL-link and railway programme |

The M3 H0 certificates do not establish the S6 H1 conditions. The abstract S6 injections are guaranteed by the final existence statement in §9.3; local H1-vanishing in links does not by itself provide the explicit chain maps for a finite Q6 witness.

### 2.1 The railway obligations

For the S6 target the proof obligations include:

- the §9.3 hereditary octavian metro (abstract existence is supplied by the paper's final §9.3 statement for \(\dim\Gamma\le d/2-1\)); an explicit finite witness and tabula order are still needed for a reproducible repository certificate;
- Conditions (1)–(3) of the railway construction, including regular-neighbourhood and terminal-link statements;
- hereditary validity of the local link constructions;
- the two specified homology inclusions in (5′) and (6′), through H1 (abstract existence is supplied by §9.3; explicit chain maps are still needed for a finite repository witness);
- the required generic Artinian reductions, socle quotients and Lefschetz element.

**Definition precision:** §7.1 distinguishes a full *railway* (Conditions (1)–(4)) from a *métro* (Conditions (1)–(3)). In §9.3 the manifold métro is specified by Conditions (1)–(3) and (5′)–(6′). Condition (4), the degree-k envelope identity, is an additional full-railway requirement and must not be reported as a necessary métro gate.

Adiprasito's §9.3 existence statement already guarantees an abstract metro for this combinatorial S6 and 2-dimensional tabula. A selected subcomplex being a PL manifold with boundary is only one possible intermediate lemma for an explicit witness; it does not by itself prove the required regular-neighbourhood identities, complementary-piece topology, or the actual chain-level injection maps.

## 3. Geometric PL layer: what the 4D/5D audits contribute

The selected-link shelling programme addresses local PL recognition for the prefix-selected subcomplexes. The dimensions 4 and 5 here are dimensions of links, not cohomological degrees H4 or H5.

A successful shelling of a proper selected state by attaching d-simplices along nonempty proper unions of boundary facets certifies a PL d-ball; the full selected state is separately checked against the full ambient link. Together with lower-dimensional link certificates, this is intended to feed an all-face PL link-recognition theorem.

Relevant repository chain (each PR's base branch must be checked when integrating):

- PR #1155: Gray-prefix/suffix H1 checks in ambient links; these are local certificates, not the global inclusion maps of (5′)–(6′).
- PR #1167: codimension-two link intervals and cap homology.
- PR #1176: codimension-three selected link disks/spheres.
- PR #1186: all-face recognition for selected 3D links, conditional on its lower-dimensional gates.
- PR #1217: global diagnostics for selected 3D links; diagnostic only.
- PR #1225: selected 3D link shelling certificates.
- PR #1236: theorem note for the selected 3D shelling criterion.
- PR #1237: selected 4D/5D link shelling audit; merged into its stacked base branch, not by itself evidence that the full S6 railway is complete.

**Critical limitation:** even if all link dimensions 0–5 are certified and the all-face recognition theorem applies, the conclusion is a PL-manifold-with-boundary statement for the selected complex. §9.3 already guarantees abstract existence of the required metro; what remains separate is an explicit finite Q6 witness with its neighbourhood identities, regularity, complementary-piece triangulations, hereditary links and chain-level H0/H1 maps.

## 4. AHK layer: established toric Lefschetz package

Repository theorem: `theorems/Q6_FULL_HODGE12_AHK_PERMUTOHEDRAL_THEOREM.md`.

The exact Q6 Hodge-12 representation gives six parallel classes of size 32 and a rank-six represented matroid whose simplification is U_{6,6}. Its lattice of flats is the Boolean lattice B6. The fine Bergman fan is the type-A5 braid fan, whose toric variety is the smooth projective five-dimensional permutohedral variety.

The matroid Chow ring has Hilbert vector
\[
(1,57,302,302,57,1)
\]
and the ample toric divisor gives the usual Hard Lefschetz and Hodge–Riemann relations. This is a genuine established Lefschetz package for the AHK Chow ring.

**Non-transfer statement:** this result does not prove Lefschetz for the Adiprasito Artinian/socle algebra. Such a transfer requires an explicitly defined graded map or correspondence and proof of the relevant compatibility: grading, products, Lefschetz class, socle/pairing, and injectivity or surjectivity in the required degrees. Matching Hilbert dimensions or sharing the label Q6 is insufficient.

## 5. Giesler / Kodaira–Spencer / primitive Hodge layer

Relevant repository work was integrated by PR #1228, *Q6 — exact AHK–Giesler primitive Hodge bridge* (merged into `main` on 10 December 2026), including:

- `research/Q6_GIESLER_RESIDUE_POLARIZATION_AND_ADIPRASITO_GATE_2026-12-10.md`;
- `theorems/Q6_AHK_GIESLER_PRIMITIVE_HODGE_ISOMORPHISM.md`;
- `theorems/Q6_AHK_GIESLER_AMBIENT_COHOMOLOGY_BRIDGE.md`;
- `theorems/Q6_AHK_GIESLER_TORUS_RESTRICTION_OBSTRUCTION.md);
- exact AHK degree-five vector and facet-resolved degree-two data.

The claimed geometric setting in that branch is a smooth ample fourfold Y in the smooth projective permutohedral toric fivefold X, cut out by a generic nondegenerate Laurent polynomial. The primitive middle cohomology is identified with the relevant weight-four cohomology of the open hypersurface, and Giesler's mixed-Hodge result identifies primitive Hodge components with interior Jacobian modules. The recorded primitive Hodge vector is
\[
(560,23289,67984,23289,560).
\]
The transported primitive Poincaré pairings are proved abstractly perfect with Hodge–Riemann sign pattern (+,−,+) on types (4,0), (3,1), (2,2). Explicit residue representatives, normalization constants and entrywise pairing matrices remain OPEN according to the cited research note.

This is a strong and mathematically meaningful algebraic-geometric result. It is **not** the Adiprasito theorem: it concerns a complex projective fourfold and primitive Hodge cohomology, whereas the S6 metro target concerns a triangulated PL 6-manifold with railway data and a different Artinian/socle construction.

### 5.1 What “Kodaira” can and cannot mean here

The relevant established structures are Hodge decomposition, Poincaré duality, hard Lefschetz and Hodge–Riemann bilinear relations for the smooth projective toric/hypersurface objects. Kodaira vanishing or other coherent-sheaf vanishing theorems may be used only after specifying the complex projective variety, line bundle, positivity hypotheses and sheaf cohomology group.

The current S6 PL object has no complex structure specified. Therefore no Kodaira theorem applies to it merely because the AHK/Giesler auxiliary model is toric or Kähler. A transfer would require a separately constructed geometric realization and a theorem relating its relevant cohomology/algebra to the Adiprasito object.

### 5.2 The algebra comparison is genuinely open

The Giesler interior Jacobian modules, the AHK Chow ring, and the Adiprasito B^k(M) are three different graded objects. The repository's Giesler note explicitly warns that the Hodge-component identifications are vector-space/Hodge-component identifications, not a ring isomorphism with the interior Jacobian module. It also explains why the ambient AHK quotient does not automatically map to the primitive quotient.

A valid comparison must specify:
1. source and target graded algebras or modules;
2. the degree of the map and its kernel/cokernel;
3. product compatibility, if a ring map is claimed;
4. the image of the Lefschetz class;
5. compatibility with the degree/pairing and socle;
6. exact hypotheses under which the map is injective, surjective or an isomorphism.

Until such data are supplied and proved, mark the comparison OPEN.

### 5.3 Novik–Swartz audit for the S6 face ring

The applicability audit is recorded in `research/Q6_S6_NOVIK_SWARTZ_FACE_RING_APPLICABILITY_AUDIT_2026-12-10.md`; the proved structural result is formalized in `theorems/Q6_S6_ARTINIAN_GORENSTEIN_LSOP_THEOREM.md`.

For the actual ambient triangulated S6, the Stanley–Reisner ring has Krull dimension 7. The ambient construction is now fixed as the suspension of the recursively face-centred boundary of the 6-cube, with exact f-vector `(538, 9288, 54832, 153600, 222720, 161280, 46080)` and h-vector `(1, 531, 6081, 16427, 16427, 6081, 531, 1)`. A rational 7×538 l.s.o.p. is committed with column `v` equal to `(1,v+1,...,(v+1)^6)^T`; all 46,080 facet restrictions have nonzero Vandermonde determinants. The degree-two parameter-relation matrix has exact rational rank 3,745, certified by a nonzero modular pivot minor over \(\mathbb F_{1,000,003}\) and the Cohen–Macaulay upper bound; hence \(\dim A_2=6,081\). The pinned pivot-pair digest is `277ca6be5fed947fa968dadca20d1c6cfedfc812640932ef05af41b90de11fae`. The exact S6 audit workflow passed five regression tests. Since this is a combinatorial S6, Novik–Swartz Theorems 1.3–1.4 give a **PROVED** structural conclusion: the lower socle components vanish and the Artinian reduction is Gorenstein of socle degree 7. The degree-two quotient also has a committed 6,081-edge-monomial rational basis in `data/q6_s6_artinian_A2_basis.csv` (digest `b833b5912af571acf31be353c7f34a08ceab55901e9803f6b03fefea41cbd8e0`).

This does **not** prove the S6 Lefschetz maps, biased Poincaré pairings, or railway. The 304-vertex face-centre republic is only the 2-dimensional core and must not be used as the ambient S6 face ring. Explicit quotient bases, multiplication matrices and a degree functional remain to be computed.

The separate M3 manifold has nonzero lower socle predicted by the same theorem: for \\(\\#^{129}(S^1\\times S^2)\\), the l.s.o.p. socle dimensions in degrees 2, 3, 4 are 774, 516, 1 respectively. This is a separate algebraic task and cannot be substituted for S6.

## 6. Dependency DAG and theorem/test matrix

\[
\boxed{\text{PL links}}
\Longrightarrow
\boxed{\text{actual metro + regular neighbourhoods}}
\Longrightarrow
\boxed{\text{(5′),(6′): H}_0,\text{H}_1\text{ injections}}
\Longrightarrow
\boxed{\text{Adiprasito hypotheses}}
\Longrightarrow
\boxed{\text{Adiprasito Lefschetz conclusion}}
\]

In parallel:
\[
\boxed{\text{Q6 Hodge-12 matroid}}
\Longrightarrow
\boxed{\text{AHK Chow ring}}
\Longrightarrow
\boxed{\text{permutohedral toric Lefschetz}}
\Longrightarrow
\boxed{\text{Giesler primitive Hodge bridge}}
\]
The two paths meet only at a future, explicitly proved comparison theorem; no such edge is currently established.

| Gate | Exact object / decisive test | Current status | Evidence / next obligation |
|---|---|---|---|
| PL links | Every nonempty face link of each selected prefix is a PL sphere or ball of the correct dimension | PARTIAL / PR-chain | Complete and reconcile all link-dimension audits; apply the all-face theorem with all hypotheses checked |
| Railway geometry | §9.3 guarantees an abstract hereditary octavian metro; explicit N_W U identities, boundary regularity and terminal-link triangulations (1)–(3) | PROVED (abstract) / OPEN (explicit) | Produce one finite Q6 witness; do not infer it from link recognition alone |
| Homology | §9.3 guarantees the abstract H0/H1 injections (5′),(6′); explicit maps for a finite Q6 witness | PROVED (abstract) / OPEN (explicit) | Export chain maps for the chosen neighbourhood and complement; verify injectivity over the specified coefficients |
| Artinian/socle | S6 face ring after the committed 7-form l.s.o.p.; Hilbert vector, Gorenstein structure, degree-two quotient dimension and an explicit degree-two basis | PROVED / EXACT_CERTIFICATE | f/h, l.s.o.p. and modular degree-two rank certificates plus Novik–Swartz; quotient bases outside degree two, multiplication matrices and degree functional remain OPEN |
| Lefschetz | Multiplication by the required generic degree-one class on B^k | OPEN for S6 | Exact determinant/rank certificates in the actual S6 algebra |
| AHK | Rank-six matroid Chow ring, degree and HL/HR | ESTABLISHED in its own object | Existing exact theorem and tests |
| Giesler | Primitive Hodge components / interior Jacobian modules | BRIDGE RECORDED; see PR #1228 | Verify PR checks and retain OPEN labels for residue matrices and unproved refinements |
| AHK–Giesler ring comparison | Graded algebra map with product and pairing compatibility | OPEN | Construct explicit map/correspondence or prove an obstruction |
| Adiprasito–AHK/Giesler comparison | Map from the S6 Artinian/socle algebra to a toric/Hodge object | OPEN | First finish the S6 algebra; then define and test a candidate map |
| Kodaira/coherent vanishing | A specified coherent sheaf on a specified complex projective variety | NOT AN S6 HYPOTHESIS | Use only where a precise complex-geometric application is stated |

## 7. Relationship to Issue #1230 (H1–H4)

Issue #1230 requests a decisive-test programme for four proposed diagnostics: orbifold fixed sectors/centralisers (H1), Borel equivariant cohomology with V6 coefficients (H2), a specified Leray–Serre fibration (H3), and a PSU metric/operator with a commutator/intertwining test (H4).

These are not standard hypotheses of Adiprasito Theorem 9.2 as stated in the paper. They must therefore be treated as a **separate proposed realization/diagnostic layer**, not silently inserted into the theorem's assumptions. For each H-test, first identify the exact mathematical object and prove why it is necessary for the chosen Q6 realization. In particular:
- do not posit an orbifold action, coefficient system, fibration or PSU operator without defining it;
- do not infer a spectral-sequence survivor from an E2-page dimension;
- do not identify equivariant, orbifold, Borel, ordinary, primitive and PSU cohomology;
- do not use H1–H4 as substitutes for the railway conditions (1)–(3),(5′),(6′).

The H1–H4 work may provide an additional physical/geometric realization of the construction, but the primary theorem target remains Adiprasito 9.2. If a proposed H-test has no demonstrated logical dependency on 9.2, label it AUXILIARY rather than a theorem hypothesis.

## 8. Prioritized execution plan

1. **Close the PL gate:** poll and archive the exact 4D/5D audit result; complete all-face recognition across dimensions 0–5; keep selected-manifold recognition distinct from regular-neighbourhood identification.
2. **Construct an explicit finite S6 metro witness:** abstract existence is guaranteed by §9.3; the repository still needs a common triangulation and verified Conditions (1)–(3) for all prefixes and terminal links.
3. **Export the two H0/H1 inclusion maps:** build chain matrices for the explicit N_{W'}U and its complement in U. §9.3 gives abstract injectivity; local link Betti numbers are not explicit maps.
4. **Compute the explicit S6 quotient:** construct rational bases and multiplication tables for the now-fixed face ring/l.s.o.p.; verify the Hilbert vector and degree functional, then audit the biased pairings.
5. **Prove the S6 Lefschetz map:** exact determinant or rank certificates for the required generic class, with invariance checks.
6. **Only then attempt an algebraic comparison:** test whether the AHK/Giesler structures provide a model or obstruction. Do not force a map by matching dimensions.
7. **Keep H1–H4 separate until their logical role is proved:** define the orbifold/group action, Borel coefficient system, actual fibration and PSU operator before computing.

## 9. Status vocabulary and promotion rules

Use the repository's required labels consistently:

- **PROVED:** a complete mathematical proof with all hypotheses stated.
- **EXACT_CERTIFICATE:** finite exact data plus a reproducible verifier (for example rational matrices, exact ranks, Smith normal form, exact shelling orders).
- **NUMERIC:** numerical evidence only; never use it as an exact proof.
- **CONDITIONAL:** conclusion follows only under an explicitly listed set of assumptions.
- **OPEN:** a missing construction, implication, computation or proof.
- **AUXILIARY:** a result that may support a realization but is not a hypothesis/conclusion of Adiprasito 9.2.

A CI pass validates the encoded tests and artifacts, not an unstated theorem. A theorem's status is promoted only when its mathematical assumptions and conclusion are exactly represented by the checked certificate/proof.

## 10. References and repository anchors

The full source-by-source bibliography, theorem/hypothesis audit and transfer checklist are in `research/Q6_ADIPRASITO_AHK_GIESLER_KODAIRA_BIBLIOGRAPHY_2026-12-10.md`. In particular, keep the following sources distinct:

- Adiprasito, *Combinatorial Lefschetz Theorems Beyond Positivity*, Theorem 9.2 and §§7, 9.3–9.4: https://arxiv.org/abs/1812.10454
- AHK, *Hodge Theory for Combinatorial Geometries*, Annals 188 (2018), 381–452: https://doi.org/10.4007/annals.2018.188.2.1
- Batyrev–Cox, *On the Hodge Structure of Projective Hypersurfaces in Toric Varieties*, Duke Math. J. 75 (1994), 293–338: https://doi.org/10.1215/S0012-7094-94-07509-1
- Giesler, *The Kodaira–Spencer map for minimal toric hypersurfaces* (2022): https://arxiv.org/abs/2203.01092 — cite for the Kodaira–Spencer kernel/deformation statements.
- Giesler, *Hodge Theory of Nondegenerate Minimal Toric Hypersurfaces* (Tübingen dissertation, 2023): https://doi.org/10.15496/publikation-90141 — cite, together with Batyrev–Cox as appropriate, for the mixed-Hodge/interior-Jacobian module identification. Do not attribute this entire identification to the 2022 Kodaira–Spencer paper.
- Novik–Swartz, *Gorenstein Rings through Face Rings of Manifolds*, Compositio Math. 145 (2009), 993–1000: https://doi.org/10.1112/S0010437X09004138
- Karu, *Hard Lefschetz Theorem for Nonrational Polytopes*, Invent. Math. 157 (2004), 419–447: https://doi.org/10.1007/s00222-004-0358-3
- Rourke–Sanderson, *Introduction to Piecewise-Linear Topology* (1982): https://link.springer.com/book/10.1007/978-3-642-81735-9
- Pachner, *Shellings of simplicial balls and P.L. manifolds with boundary*, Discrete Math. 81 (1990), 37–47: https://doi.org/10.1016/0012-365X(90)90178-K
- Reisner, *Cohen-Macaulay Quotients of Polynomial Rings*, Adv. Math. 21 (1976), 30–49; Hochster, *Cohen-Macaulay Rings, Combinatorics, and Simplicial Complexes* (1977).
- PR #1228, exact Q6 AHK–Giesler primitive Hodge bridge (merged into `main`): https://github.com/fabianleonaressi95/theorem/pull/1228
- Novik–Swartz S6 face-ring applicability audit: `research/Q6_S6_NOVIK_SWARTZ_FACE_RING_APPLICABILITY_AUDIT_2026-12-10.md`
- Issue #1230, Adiprasito Theorem 9.2 métro–railway programme (H1–H4 decisive tests): https://github.com/fabianleonaressi95/theorem/issues/1230
- `theorems/Q6_FULL_HODGE12_AHK_PERMUTOHEDRAL_THEOREM.md`
- `research/Q6_GIESLER_RESIDUE_POLARIZATION_AND_ADIPRASITO_GATE_2026-12-10.md` (in PR #1228 branch)
- `docs/ADIPRASITO_C4_GENERIC_LEFSCHETZ.md`: exact rational witness for a separate 2D toroidal example; not the S6 target.
