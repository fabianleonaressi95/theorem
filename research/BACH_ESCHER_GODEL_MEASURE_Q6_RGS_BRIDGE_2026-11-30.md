# Bach–Escher–Gödel–Measure bridge for Q6–RGS

**Date:** 2026-11-30  
**Status:** research specification; finite selector obstruction is an exact certificate; continuum claims remain OPEN.  
**Scope:** formalize the distinction between recursive generation, local/global extension, formal provability, measurable selection, and invariant measure. This document does not claim to solve Banach–Tarski or eliminate the Axiom of Choice.

## 1. Mathematical separation

Let a group (G) act on a set or standard Borel space (X).

- **Algebraic layer:** orbits (Gx), stabilizers (G_x), and the quotient relation (E_G).
- **Descriptive-set layer:** whether (E_G) admits a Borel (or otherwise regular) transversal/selector.
- **Measure layer:** whether a specified sigma-algebra carries a countably additive invariant measure, or whether only a finitely additive invariant mean is available.
- **Foundational layer:** the ambient theory (ZF, ZFC, ZF+AD, etc.) and the exact choice principles used in each construction.

These layers are related but not interchangeable. In particular, amenability concerns invariant means; it does not by itself provide a Borel transversal. A finite group is amenable, yet a nontrivial transitive action need not admit an equivariant section of the orbit map.

## 2. Bach: recursive generation (formal target)

A recursive system is a tuple ((S,T,s_0)), with state space (S), transition (T:S	o S), and seed (s_0). Its generated orbit is (s_n=T^n(s_0)).

**Bach–Recursion target (OPEN):** specify effective encodings and prove that every generated finite-stage object is computable without invoking a choice function over an uncountable family. A recursion on a fixed, effectively presented sequence is not a general replacement for AC.

Q6 realization: vertices are bit strings in ({0,1}^6); all 64 states and finite transformations can be enumerated exactly.

## 3. Escher: local-to-global obstruction (formal target)

For a cover ({U_i}), local data (s_i) glue only if they agree on overlaps and satisfy the relevant cocycle/compatibility conditions. In geometric settings, obstruction classes (for example Čech cohomology classes) can prevent global extension.

**Escher Local-to-Global target (OPEN):** identify the carrier, cover, coefficient object, overlap maps, and obstruction class for each proposed Q6/RGS gluing problem. A picture of an impossible staircase is not itself a proof of an obstruction.

Q6 realization: finite incidence and face-gluing checks are decidable; they do not prove that a continuum carrier is a manifold.

## 4. Gödel: formal systems and choice

Gödel's constructible universe gives the relative consistency result that if ZF is consistent, then so is ZF+AC (more precisely, (L\models ZFC)). Cohen's forcing established the independence of AC from ZF, relative to consistency assumptions.

The correct statement is not that ZF proves either AC or its negation. Under the standard relative-consistency framing, if ZF is consistent then ZF proves neither AC nor ¬AC.

**Gödel–Choice Independence target (OPEN as a project deliverable):** maintain a formal dependency ledger for each theorem: base theory, choice principle used, regularity assumptions, and whether the statement is known independent. We do not re-prove Gödel/Cohen.

## 5. Measure and selection: precise distinctions

A Borel selector for an equivalence relation (E) on (X) is a Borel map (s:X/E\to X) choosing one representative from each class (with the quotient measurable structure specified carefully). For a group action, an equivariant section (s:X/G\to X), where (G) acts trivially on (X/G), must satisfy
(s([x])=g\,s([x])) for every (g\in G). Thus its selected point must be fixed by all of (G). A nontrivial transitive orbit with no global fixed point has no equivariant section. This is a simple obstruction, not a general theorem about all Borel selectors.

**Equivariant Regular Selector target (OPEN):** state the category (Borel, analytic, Lebesgue measurable), action, quotient sigma-algebra, and equivariance requirement before asserting existence. The finite Q6 certificate below checks one explicit action only.

Amenability of (G) means existence of an invariant mean on an appropriate function space. It does not imply existence of a countably additive invariant probability on every space or a Borel selector for every orbit equivalence relation.

**Amenability–Measure target (OPEN):** prove only implication statements with explicit hypotheses on the group, action, topology, sigma-algebra, and measure class. Keep invariant means (finitely additive) separate from countably additive probability measures.

## 6. Exact finite Q6 certificate

Let (X=\{0,1\}^6) and (G=(\mathbb Z/2\mathbb Z)^6) act by coordinatewise XOR:
(g\cdot x=x\oplus g).

This action is regular and transitive: (|X|=|G|=64), every orbit has 64 elements, and the only point fixed by every group element would have to be fixed by all bit flips, which is impossible. Therefore the orbit map (X\to X/G) has no (G)-equivariant section.

The implementation in `audits/bach_escher_godel_measure_bridge.py` enumerates all states and group elements and computes the fixed-point set exactly. The result is a finite combinatorial certificate, not an appeal to floating-point numerics and not a statement about the continuum.

## 7. Six deliverables and epistemic status

| Deliverable | Precise target | Status |
|---|---|---|
| Bach–Recursion | Effective finite-stage generation with explicit encoding | OPEN |
| Escher Local-to-Global | Explicit gluing complex and obstruction class | OPEN |
| Gödel–Choice Independence | Dependency ledger; classical independence theorem cited, not reproved | CONDITIONAL / OPEN |
| Equivariant Regular Selector | Existence/nonexistence under stated descriptive-set hypotheses | OPEN; one finite obstruction certified |
| Amenability–Measure Compatibility | Separate invariant means from countably additive measures | OPEN |
| Q6 Continuum Regularity | Prove a specified convergence/regularity theorem for a specified sequence of carriers/measures | CONJECTURE |

No item is labelled PROVED as a new general theorem. The finite XOR-action result is labelled EXACT_CERTIFICATE.

## 8. Continuum bridge: what must be supplied

A valid continuum-limit theorem must specify at least:
1. a sequence of finite carriers (X_n), embeddings/projections, and compatible group actions;
2. the topology and sigma-algebras on the limiting space;
3. the measures (mu_n), their normalization and tightness/compactness assumptions;
4. the mode of convergence (weak, setwise, projective, or another explicit topology);
5. invariance and measurability properties that are stable under that convergence;
6. whether selectors are required to be Borel, measurable, equivariant, or merely set-theoretic.

Finite enumeration alone does not establish any of these continuum properties.

## 9. References

- K. Gödel, *The Consistency of the Axiom of Choice and of the Generalized Continuum-Hypothesis with the Axioms of Set Theory*, Annals of Mathematics Studies 3, Princeton (1940).
- P. J. Cohen, *The Independence of the Continuum Hypothesis*, Proc. Natl. Acad. Sci. USA 50 (1963), 1143–1148; and *The Independence of the Continuum Hypothesis, II*, 51 (1964), 105–110. The forcing method also yields the standard independence framework for AC.
- S. Banach and A. Tarski, *Sur la décomposition des ensembles de points en parties respectivement congruentes*, Fundamenta Mathematicae 6 (1924), 244–277.
- J. von Neumann, *Zur allgemeinen Theorie des Masses*, Fundamenta Mathematicae 13 (1929), 73–116.
- A. S. Kechris, *Classical Descriptive Set Theory*, Springer (1995).
- A. L. T. Paterson, *Amenability*, American Mathematical Society (1988).

## 10. Reproducibility

Run:
```bash
python -m unittest tests.test_bach_escher_godel_measure_bridge -v
python audits/bach_escher_godel_measure_bridge.py
```

Expected exact audit:
```json
{"equivariant_section_exists": false, "global_fixed_points": 0, "group_order": 64, "orbit_size": 64, "status": "EXACT_CERTIFICATE", "vertices": 64}
```
