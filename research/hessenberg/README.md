# Hessenberg theorem: synthetic incidence proof dossier

**Status: PROVED by Cronheim's cited theorem; this branch records a transparent reconstruction and proof-map audit, not a new proof-assistant formalization.** The argument uses points, lines, incidence and Pappus only: no Lean, coordinates, determinants or field coordinatization.

## Theorem

Every projective plane satisfying Pappus' axiom satisfies Desargues' theorem.

A projective plane has a unique line through two distinct points, a unique
intersection of two distinct lines, and a quadrangle (four points, no three
collinear). Write (PQ) for the line through P,Q and (lm) for the
intersection of lines l,m.

Pappus: given two distinct collinear triples P,Q,R and P',Q',R', the
three cross-side intersections
(QR')∩(Q'R), (RP')∩(R'P), (PQ')∩(P'Q) are collinear, whenever the
configuration is determinate. Every application must discharge these
distinctness and determinacy conditions.

A Desargues configuration consists of triples A1,A2,A3 and B1,B2,B3,
a point S with S,Ai,Bi collinear, and Pi=(AjAk)∩(BjBk) for cyclic
(i,j,k). The goal is collinearity of P1,P2,P3.

## Cronheim's three-lemma architecture

Hessenberg's original abbreviated argument has a genuine exceptional case.
Bezem–Hendriks identify it precisely: in the first construction Q=F=B3
or Q=E=A1 can occur, invalidating the final generic Pappus application.
The correct first lemma retains two extra incidence alternatives.

### Lemma 1 — generic case plus exceptional incidences

For a Desargues configuration, at least one holds:
- P1,P2,P3 are collinear;
- A1 lies on (B2B3);
- B3 lies on (A1A2).

In the branch where the two exceptional incidences are absent, construct
Q=(A1A2)∩(B2B3),
X=(A1B3)∩(SA2),
E=(A3A1)∩(SQ),
F=(B3B1)∩(SQ).

Cronheim's proof trace records the construction sequence:
meet(A1A2,B2B3,Q);
join(A1,B3,A1B3);
meet(SA2,A1B3,X);
join(S,Q,SQ);
meet(A3A1,SQ,E);
meet(B3B1,SQ,F).

It then uses three Pappus consequences, recorded as:
pappus(P1,E,X);
pappus(P3,F,X);
pappus(P1,P2,P3).

The exceptional alternatives cannot be discarded: if B3 lies on (A1A2),
then Q=F=B3; if A1 lies on (B2B3), then Q=E=A1. The generic
justification of the last Pappus step is then unavailable. Lemma 1
therefore returns the disjunction above rather than claiming collinearity
in every case.

### Lemma 2 — reduce the remaining alternatives

Apply Lemma 1 to the three cyclic rotations. If collinearity has not
already been obtained, the alternatives are:
- A1 on (B2B3) or B3 on (A1A2);
- A2 on (B3B1) or B1 on (A2A3);
- A3 on (B1B2) or B2 on (A3A1).

Cronheim's combinatorial incidence lemma, which does not use Pappus,
reduces this to two symmetric cases:
- B1B2B3 circumscribes A1A2A3, i.e. Ai lies on (BjBk) for all cyclic
  (i,j,k); or
- A1A2A3 circumscribes B1B2B3.

The reduction uses the three cyclic rotations; swapping the two triangles
accounts for the opposite permutation parity.

### Lemma 3 — circumscribed (Cevian) case

Assume B1B2B3 circumscribes A1A2A3. Construct
Q1=(B3P3)∩(SA1) and Q2=(B3P3)∩(SA2).

The proof trace records:
meet(B3P3,SA1,Q1);
meet(B3P3,SA2,Q2);
pappus(P2,Q1,B2);
pappus(P1,Q2,B1);
pappus(P1,P2,P3).

The first two Pappus consequences provide the incidence data for the
final collinearity. The other circumscription case is symmetric under
interchange of A and B. As above, the full proof must check that every
Pappus configuration is determinate; the published Cronheim case analysis
is the reference for these side conditions.

### Assembly

For an arbitrary Desargues configuration:
1. apply Lemma 1 to each cyclic rotation;
2. stop if any application yields the perspectivity axis;
3. otherwise apply Lemma 2 to obtain one of the two circumscription cases;
4. apply Lemma 3, swapping the triangles if necessary.

This is the incidence-only proof architecture for Pappus ⇒ Desargues.

## Verification boundary

- **PROVED (literature theorem):** Hessenberg's implication, via Cronheim's
  complete 1953 proof.
- **EXACT_REFERENCE_CERTIFICATE:** Bezem and Hendriks (2008) reconstruct
  Cronheim's three lemmas and report independently checked Coq proof files
  for the three subproofs and their assembly. These are external evidence,
  not imported into this repository.
- **THIS_BRANCH_AUDIT:** Python tests check the cyclic case list, the
  triangle-swap involution, the listed construction/Pappus trace lengths,
  and the assembly dependencies. They do not claim to machine-check
  incidence geometry or replace the published case analysis.
- **OPEN (local expansion):** this note does not independently expand
  every side condition in the six Pappus applications and all equality
  subcases. A standalone certificate independent of Cronheim and
  Bezem–Hendriks remains a separate proof-engineering task.

## Independent cross-check

Anthony Bordg's Archive of Formal Proofs entry Projective Geometry (2018)
contains a separate proof of Hessenberg's theorem in its Pappus_Desargues
development. This is a second formalization reference, not the basis of
the synthetic argument here. No Isabelle or Lean source is added.

## Bibliography

1. A. Cronheim, “A Proof of Hessenberg's Theorem,” Proceedings of the
   American Mathematical Society 4 (1953), 219–221.
   DOI: 10.2307/2031794.
2. M. Bezem and D. Hendriks, “On the Mechanization of the Proof of
   Hessenberg's Theorem in Coherent Logic,” Journal of Automated Reasoning
   40 (2008), 61–85.
3. A. Bordg, “Projective Geometry,” Archive of Formal Proofs (2018),
   entry Projective_Geometry, theory Pappus_Desargues.
4. A. Deloro, Affine and Projective Geometry, §6.2 (2022 lecture notes).
   Used only as a comparison; the notes themselves warn that the abbreviated
   Hessenberg argument there does not handle all degeneracies.

## Reproduce

    python scripts/audits/audit_hessenberg_synthetic_trace.py
    python -m unittest discover -s tests -p 'test_hessenberg_synthetic_trace.py'
