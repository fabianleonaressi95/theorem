# Hessenberg theorem: literature audit and repository proof obligations

Date: 2026-12-23

## Executive result

The implication Pappus => Desargues is an established theorem, and complete machine-checked proofs exist in other proof assistants. The repository must still distinguish the theorem's established status in the literature from the proof obligations actually discharged in this project.

The finite Fano plane \(PG(2,2)\) is Desarguesian; a separate exact finite audit is recorded in formalization/Geometry/FANO_DESARGUES_FOUNDATION.md. That finite result does **not** prove the general Hessenberg implication. In particular, the Fano plane is too small to contain six distinct points on two carrier lines, so it has no nondegenerate standard Pappus configuration of the type encoded by the repository's six-point structure.

## Primary sources

1. **Anthony Bordg, “Projective Geometry”, Archive of Formal Proofs (AFP), Isabelle/HOL.**
   - Entry: https://isa-afp.org/entries/Projective_Geometry.html
   - Formal theory: https://isa-afp.org/browser_info/current/AFP/Projective_Geometry/Pappus_Desargues.html
   - Proof outline: https://isa-afp.org/browser_info/current/AFP/Projective_Geometry/outline.pdf
   - The entry explicitly states that it formalizes Hessenberg's theorem. Its theory proves a sequence of incidence lemmas, then lemma_1, lemma_2, lemma_3, pappus_desargues, and finally hessenberg_theorem.
   - This is a machine-checked reference in Isabelle/HOL, not a Lean proof in this repository.

2. **Marc Bezem and Dimitri Hendriks, “On the Mechanization of the Proof of Hessenberg's Theorem in Coherent Logic”, Journal of Automated Reasoning 40 (2008), 61–85.**
   - DOI: https://doi.org/10.1007/s10817-007-9086-x
   - Public paper and accompanying Coq files: https://argo.matf.bg.ac.rs/downloads/HessenbergsTheorem/
   - The authors formalize the complete proof in Coq, using coherent-logic proof search to handle degenerate cases. Their page states that the generated Coq scripts type-check (against Coq 8.4pl2).
   - This is the strongest source here for degeneracy analysis and the proof's case structure.

3. **A. Cronheim, “A proof of Hessenberg's theorem”, Proceedings of the American Mathematical Society 4 (1953), 219–221.**
   - DOI: https://doi.org/10.2307/2031794
   - This is the complete classical proof used by Bezem–Hendriks to repair the gap in Hessenberg's 1905 original argument.

4. **Adrien Deloro, “Affine and Projective Geometry”, §6.2.1 (2022 lecture notes).**
   - https://webusers.imj-prg.fr/~adrien.deloro/teaching-archive/Sirince-Geometry.pdf
   - Gives a compact geometric proof using four auxiliary points and three applications of Pappus. The author explicitly warns that degenerate cases are not handled and that the argument is not fully rigorous as written. Use it for geometric intuition, not as the complete proof.

5. **Gerhard Hessenberg, “Beweis des Desarguesschen Satzes aus dem Pascalschen”, Mathematische Annalen 61 (1905), 161–172.**
   - DOI: https://doi.org/10.1007/BF01457558
   - Historical source. Its original proof had a gap; Cronheim supplied the complete argument in 1953.

## What the complete proof must handle

The robust proof is not simply “turn each Desargues configuration into one Pappus configuration”. The AFP theory separates the argument into incidence and non-collinearity lemmas, handles exceptional incidences by case splits, and uses multiple Pappus applications. Its outline contains:

- lemmas deriving equality of lines from collinearity and uniqueness;
- lemmas excluding certain collinearities in a Desargues configuration;
- lemma_1: a Pappus application yielding the desired collinearity or an exceptional incidence;
- corollary_1 and lemma_2: organization of exceptional cases, including the case where one triangle circumscribes the other;
- lemma_3: treatment of the circumscribed-triangle case using Pappus;
- pappus_desargues: the configuration-level theorem;
- hessenberg_theorem: the global implication.

The Coq mechanization based on Cronheim is particularly valuable because it explicitly handles degeneracies rather than silently assuming all auxiliary points are distinct.

## Actual repository foundation

The base branch formalization/projective-pappus-synthetic contains formalization/Geometry/PappusSynthetic.lean. Its current declarations are:

- ProjectiveIncidence, with point, line, and incidence types;
- JoinExists, JoinUnique, MeetExists, MeetUnique, and Nondegenerate;
- ProjectiveIncidence.ProjectivePlane, defined by those five predicates;
- canonical joinLine and meetPoint choices with their incidence lemmas;
- PappusBase, which stores two distinct carrier lines and six pairwise distinct points, three on each line;
- PappusConfiguration.Data, which adds explicit distinctness of the three paired intersection lines;
- PappusConfiguration.X, .Y, .Z and their incidence facts;
- PappusConfiguration.Collinear;
- ProjectiveIncidence.PappusTheorem and PappianProjectivePlane.

The file labels the theorem status OPEN. It does **not** contain a Desargues configuration or a proof of Pappus => Desargues. The predicate PappusTheorem is an additional property assumed of a plane, not a theorem derived from the five projective-incidence predicates.

The earlier draft file PappusDesarguesAllInOne.lean and its Lean workflow were removed from PR #1493. They are not part of the current documentation/audit proposal. The separate Fano Lean draft PR #1698 was closed without merge; its CI was not accepted as a verification result.

## Exact boundary between Fano and Pappus

In \(PG(2,2)\), every line has three points and two distinct lines meet in one point. Therefore the union of two distinct lines has \(3+3-1=5\) points. The current PappusBase requires six pairwise distinct points, so it has no instance in the Fano plane. This is a structural cardinality obstruction, not a failed Pappus theorem.

Accordingly:

- the Fano incidence model and its Desargues audit are finite, exact results;
- they do not instantiate the repository's six-distinct-point Pappus structure;
- they cannot discharge the general Hessenberg theorem;
- the general proof must be developed in a sufficiently rich projective incidence plane and must handle the exceptional cases in the cited proof.

## Recommended mathematical work sequence

1. Keep the current ProjectiveIncidence and PappusBase foundations stable; do not silently strengthen their public hypotheses.
2. Write the Desargues configuration independently, with explicit non-collinearity, connector, side-line, and intersection hypotheses.
3. Prove the elementary join/meet adapters needed to translate between the repository's Pappus formulation and the AFP/Coq formulations. Record every distinctness obligation.
4. Follow Cronheim/Bezem–Hendriks or the AFP case split for the general Pappus-to-Desargues proof. Do not use the generic four-auxiliary-point sketch as a complete proof.
5. Keep the general theorem OPEN until every degenerate case is covered by a readable proof or a machine-checked formalization. A finite Fano enumeration is a separate certificate, not a replacement.

## Conclusion

The project now has a clean separation: the Fano plane is constructed directly as \(PG(2,2)\) and its finite Desargues configurations are exhaustively audited; the general Pappus-to-Desargues implication remains a separate Hessenberg proof obligation. This prevents a finite example, a conditional wrapper, or an external formalization from being misreported as a proof in this repository.


## Case-by-case transfer added

The detailed transfer specification is now tracked separately:

- formalization/Geometry/HESSENBERG_PROOF_TRANSFER.md gives the incidence adapters, the explicit Desargues configuration class, the three exceptional proof stages H1/H2/H3, the cyclic and reversed cases, and the global perspective conversion.
- formalization/Geometry/HESSENBERG_PAPPUS_CALL_LEDGER.md fixes the exact carrier triples and output intersections for all six Pappus invocations.
- formalization/Geometry/HESSENBERG_PROOF_TRANSFER.json records the dependency outline in machine-readable form.

This is still a transfer specification, not a local proof certificate. The general theorem remains OPEN until the adapter lemmas, forbidden-collinearity lemmas, eight-branch classification, and all six concrete Pappus configurations are proved in this repository.
