# Hessenberg theorem: literature audit and Lean transfer plan

Date: 2026-12-18

## Executive result

The implication Pappus => Desargues is an established theorem, and complete machine-checked proofs already exist in other proof assistants. The current Lean file is a useful incidence-geometry foundation, but it does **not** yet contain the Hessenberg proof. We should transfer a published/formalized proof, not restart the foundations and not treat the current `PappusReduction` record as a proof.

## Primary sources

1. **Anthony Bordg, “Projective Geometry”, Archive of Formal Proofs (AFP), Isabelle/HOL.**
   - Entry: https://isa-afp.org/entries/Projective_Geometry.html
   - Formal theory: https://isa-afp.org/browser_info/current/AFP/Projective_Geometry/Pappus_Desargues.html
   - Proof outline: https://isa-afp.org/browser_info/current/AFP/Projective_Geometry/outline.pdf
   - The entry explicitly states that it formalizes Hessenberg's theorem. Its theory proves a sequence of incidence lemmas, then `lemma_1`, `lemma_2`, `lemma_3`, `pappus_desargues`, and finally `hessenberg_theorem`.
   - The proof is useful as a machine-checked reference, but it is Isabelle/HOL source, not Lean code.

2. **Marc Bezem and Dimitri Hendriks, “On the Mechanization of the Proof of Hessenberg's Theorem in Coherent Logic”, Journal of Automated Reasoning 40 (2008), 61–85.**
   - DOI: https://doi.org/10.1007/s10817-007-9086-x
   - Public paper and accompanying Coq files: https://argo.matf.bg.ac.rs/downloads/HessenbergsTheorem/
   - The authors formalize the complete proof in Coq, using coherent-logic proof search to handle the many degenerate cases. Their page states that the generated Coq scripts type-check (against Coq 8.4pl2).
   - This is the strongest source for the degeneracy analysis and the proof's case structure.

3. **A. Cronheim, “A proof of Hessenberg's theorem”, Proceedings of the American Mathematical Society 4 (1953), 219–221.**
   - DOI: https://doi.org/10.2307/2031794
   - This is the complete classical proof used by Bezem–Hendriks to repair the gap in Hessenberg's 1905 original argument.

4. **Adrien Deloro, “Affine and Projective Geometry”, §6.2.1 (2022 lecture notes).**
   - https://webusers.imj-prg.fr/~adrien.deloro/teaching-archive/Sirince-Geometry.pdf
   - Gives a compact geometric proof using four auxiliary points and three applications of Pappus. However, the author explicitly warns that degenerate cases are not handled and that the argument is not fully rigorous as written. Use it for geometric intuition and a diagram, not as the formal proof to port.

5. **Gerhard Hessenberg, “Beweis des Desarguesschen Satzes aus dem Pascalschen”, Mathematische Annalen 61 (1905), 161–172.**
   - DOI: https://doi.org/10.1007/BF01457558
   - Historical source. Its original proof had a gap; Cronheim supplied the complete argument in 1953.

## What the formalized proof actually does

The robust proof is not simply “turn each Desargues configuration into one Pappus configuration”. The AFP theory separates the argument into incidence and non-collinearity lemmas, handles exceptional incidences by case splits, and uses multiple Pappus applications. Its outline contains:

- lemmas deriving equality of lines from collinearity and uniqueness;
- lemmas excluding certain collinearities in a Desargues configuration;
- `lemma_1`: a Pappus application yielding the desired collinearity or an exceptional incidence;
- `corollary_1` and `lemma_2`: organization of the exceptional cases, including the case where one triangle circumscribes the other;
- `lemma_3`: treatment of the circumscribed-triangle case using Pappus;
- `pappus_desargues`: the configuration-level theorem;
- `hessenberg_theorem`: the global implication.

The Coq mechanization based on Cronheim is particularly valuable because it explicitly handles degeneracies rather than silently assuming all auxiliary points are distinct.

## Comparison with the current Lean file

Current source: `PappusDesarguesAllInOne.lean`.

Already represented:
- a two-sorted point/line incidence structure;
- existence and uniqueness predicates for joins and meets;
- non-degeneracy of a projective plane;
- canonical join and meet constructions;
- a six-point Pappus configuration and its three intersection points;
- a perspectivity-from-a-point Desargues configuration and its three side intersections;
- the configuration-level collinearity predicates.

Differences that must be resolved before transferring the proof:

1. **Desargues hypotheses.** The AFP formalization explicitly requires both triangles to be non-collinear and imposes a carefully selected distinctness condition on the seven vertices/centre, alongside distinct corresponding side lines. The current `DesarguesConfiguration.Data` has pairwise distinct vertices within each triangle and distinct corresponding side lines, but does not explicitly require `¬ Collinear A B C` and `¬ Collinear Aprime Bprime Cprime`, nor does it state the same seven-point distinctness package. We must decide whether to strengthen the current definition or prove the missing conditions from its existing assumptions (do not assume they follow without proof).

2. **Pappus formulation.** The current `PappusConfiguration.Data` stores a six-point base with two carrier lines and three explicit distinctness conditions on the paired intersection lines. The AFP proof uses a more general intersection/collinearity formulation, including an alternate `is_pappus2` predicate and explicit “proper intersection” side conditions. We need a proved equivalence/adapter, not a notational identification.

3. **Degenerate configurations.** The short four-auxiliary-point proof in Deloro's notes assumes a generic situation and explicitly leaves degenerate cases untreated. The formal port must follow the Cronheim/Bezem–Hendriks or AFP case analysis. We must not add global distinctness assumptions merely to make the proof easy if the theorem statement is intended to cover all admissible Desargues configurations.

4. **Current `PappusReduction`.** Its field `collinear_of_pappus` already assumes exactly the implication needed to conclude Desargues collinearity. Therefore `desargues_of_pappus` is a valid conditional wrapper, but constructing `PappusReduction` is not yet a geometric reduction. It is essentially the theorem packaged as a structure. It should remain marked as an obligation or be replaced by concrete intermediate Pappus configurations and proved incidence lemmas.

## Recommended Lean implementation sequence

1. Freeze the verified current file as the baseline; do not rewrite its foundations.
2. Add explicit lemmas for collinearity/line equality and intersection uniqueness, reusing existing join/meet lemmas.
3. Align the Desargues configuration hypotheses with the robust formal source. First document the exact difference; only strengthen the public structure if the mathematical statement and downstream uses warrant it.
4. Introduce a general Pappus predicate in terms of six collinear points and three proper intersections, then prove that the current `PappusConfiguration.Data` supplies it. Keep the adapter theorem explicit.
5. Port Cronheim's proof in stages: generic configuration, exceptional-incidence alternatives, circumscribed-triangle case, and final assembly. Each Pappus application should be a separate Lean lemma with all distinctness/proper-intersection obligations visible.
6. Only after the configuration-level theorem compiles, prove the global `PappusImpliesDesargues` theorem. Remove the assumption `hImp` from the current wrapper only when the actual theorem has been established.
7. Keep the theorem status OPEN until Lean checks the complete proof with no `sorry`, `admit`, or unproved axioms.

## Conclusion

We do not need to start over. The incidence foundation and configuration vocabulary already in the repository can be retained. The next mathematical task is a controlled port of the complete Cronheim proof, cross-checked against the Isabelle AFP formalization. The compact four-point construction is useful as a guide to the geometry, but is not sufficient for a rigorous Lean proof because its published exposition omits degenerate cases.
