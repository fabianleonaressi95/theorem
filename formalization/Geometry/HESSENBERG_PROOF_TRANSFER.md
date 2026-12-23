# Hessenberg proof transfer: Pappus implies Desargues

Date: 2026-12-23

## Status

This document transfers the complete proof architecture into the repository's incidence vocabulary. It is a proof-transfer specification, **not yet a locally checked proof**. The general theorem remains **OPEN in this repository** until every listed lemma and auxiliary configuration is discharged here.

Primary proof sources:
- Anthony Bordg, AFP, Projective_Geometry/Pappus_Desargues.
- Anthony Bordg, AFP, Projective_Geometry/Pappus_Property and Desargues_Property.
- Marc Bezem and Dimitri Hendriks, “On the Mechanization of the Proof of Hessenberg's Theorem in Coherent Logic”, JAR 40 (2008), 61–85; their Coq scripts mechanize Cronheim's complete proof.

## 1. Translate the incidence foundations

The repository has two types, Point and Line, and incidence Inc(P,l). Its five plane predicates are:
- JoinExists and JoinUnique for distinct points;
- MeetExists and MeetUnique for distinct lines;
- Nondegenerate, witnessed by four points with no three collinear.

The AFP proof uses three axioms: any two points have a common line; any two lines have a common point; and if two points lie on two lines, then either the points are equal or the lines are equal.

Prove the following adapters explicitly.

### J-total: join even when the points coincide

For A ≠ B use JoinExists. For A = B, take a point C distinct from A from the four-point nondegenerate witness and join A to C. This gives a line through A and hence through A,A.

### M-total: meet even when the lines coincide

The nondegenerate quadrangle gives two distinct lines, for example AB and AC. For arbitrary l, at least one of these two lines differs from l; meet l with that line. For l ≠ m use MeetExists directly. This proves that every line contains a point and supplies the equal-line case.

### U: incidence uniqueness

If P and Q lie on both l and m, split on P = Q. If P ≠ Q, JoinUnique gives l = m. Thus P = Q ∨ l = m.

These adapters are needed because the source defines collinearity and line/meet operations for repeated inputs. Do not silently identify the repository's five-predicate presentation with the AFP axioms.

## 2. Pappus correspondence

The repository configuration matches the source Pappus pattern as follows:

| Repository | Source |
|---|---|
| base.A, base.B, base.C | A, B, C |
| base.Aprime, base.Bprime, base.Cprime | A', B', C' |
| X = AB' ∩ A'B | P |
| Z = BC' ∩ B'C | Q |
| Y = AC' ∩ A'C | R |

The repository names the second and third intersections in the opposite order from the source. Collinearity is invariant under permutation, but the adapter must record this permutation.

The source's Pappus property allows a disjunction between six-point distinctness and the three cross-line distinctness conditions. The repository's PappusConfiguration.Data requires the stronger conjunction: six pairwise distinct points and all three cross-line pairs distinct. This stronger form is sufficient for the six Pappus applications below only after the six-point and line-distinctness obligations for each auxiliary configuration are proved individually.

## 3. Desargues configuration

Use:
- first triangle A,B,C;
- second triangle A',B',C';
- perspectivity center R;
- M = BC ∩ B'C';
- N = AC ∩ A'C';
- P = AB ∩ A'B'.

Adopt the AFP configuration class:
1. A,B,C,A',B',C',R are pairwise distinct;
2. A,B,C are noncollinear;
3. A',B',C' are noncollinear;
4. AA', BB', CC' are pairwise distinct and concurrent at R;
5. AB ≠ A'B', BC ≠ B'C', AC ≠ A'C';
6. M,N,P are the unique intersections of the corresponding side-line pairs.

The seven-point condition is part of this chosen theorem statement. It is not inferred from the projective-plane axioms. The weaker Cronheim starting conditions and further degeneracies are discussed by Bezem–Hendriks; this transfer first follows the exact AFP definition.

Target:
there exists a line incident with M, N, and P.

## 4. Elementary incidence library

Before the main argument, prove:
- cyclic and reversal permutations of collinearity;
- if A,B,C are collinear and the relevant points are distinct, their canonical join lines coincide;
- two lines containing the same two distinct points are equal;
- intersection witnesses are symmetric in their two lines;
- meet incidence implies collinearity with each endpoint pair;
- the two cyclic rotations of a Desargues configuration preserve the configuration and rotate M,N,P accordingly.

Port the source's twelve forbidden-collinearity lemmas as named statements. They exclude incidences that would collapse auxiliary joins or force two connector lines to coincide. Derive the rotated cases only after the rotation adapters are established.

## 5. Complete Hessenberg proof architecture

### H1 — first Pappus reduction

Assume a Desargues configuration and Pappus. Prove:

col(M,N,P) OR A lies on B'C' OR C' lies on AB.

If either exceptional incidence holds, the disjunction is immediate. Otherwise assume both fail and define:
- Q = AB ∩ B'C';
- E = AC ∩ RQ;
- X = AC' ∩ RB;
- F = A'C' ∩ RQ.

There are three successive Pappus applications:

1. Carrier triples C,C',R and Q,B,A yield col(X,E,M).
2. Carrier triples A',A,R and Q,B',C' yield col(P,X,F).
3. The auxiliary triples Q,E,F and X,C',A yield col(M,N,P).

For each application, prove before invoking Pappus:
- both carrier triples are collinear;
- all six points are pairwise distinct;
- each of the three endpoint pairs defining cross-joins is distinct;
- the three corresponding cross-join lines are pairwise distinct;
- the named intersection points satisfy the three intersection predicates.

The non-incidence assumptions are used in these distinctness arguments. Omitting them makes the construction incomplete.

### H1-rot — cyclic reduction

Apply H1 to both cyclic rotations. Obtain:

col(M,N,P) OR D1 AND D2 AND D3,

where:
- D1: A lies on B'C' OR C' lies on AB;
- D2: C lies on A'B' OR B' lies on AC;
- D3: B lies on A'C' OR A' lies on BC.

This is the source corollary_1.

### H2 — classify the exceptional branch

Assume D1, D2, D3. Using U and the twelve forbidden-collinearity lemmas, prove:

col(M,N,P) OR Circumscribes(ABC,A'B'C') OR Circumscribes(A'B'C',ABC).

Define Circumscribes(A'B'C',ABC) by:
A lies on B'C', C lies on A'B', and B lies on A'C'.

This is an eight-branch case split, one binary choice from each Di. The forbidden-collinearity lemmas eliminate mixed branches. The only surviving non-collinearity branches are the two reversed circumscription patterns. The repository transfer must expose the full case tree; a picture or an opaque automation call is not a proof.

### H3 — resolve one circumscription orientation

Assume Circumscribes(A'B'C',ABC). Define:
- S = C'P ∩ RA;
- T = C'P ∩ RB.

Three Pappus applications resolve the case:

1. Carrier triples R,C,C' and P,B,A yield col(N,S,B').
2. Carrier triples R,C,C' and P,A,B yield col(M,T,A').
3. Use the exact Pappus carrier triples S,A,A' and B,T,B'. Their three opposite-side intersections are P = ST ∩ BA, M = AB' ∩ TA', and N = SB' ∩ BA', yielding col(P,M,N).

Each invocation requires its own six-point distinctness, cross-join line inequalities, and intersection witnesses. The incidences S,A,A' and B,T,B' and the auxiliary meets must be established first.

### H3-rev — reverse orientation

If Circumscribes(ABC,A'B'C'), swap the two triangles. Prove that the swapped data still form a Desargues configuration and that the axis points are preserved up to permutation. Then apply H3.

### H — configuration theorem

Combine H1-rot and H2. The first disjunct gives the result directly. Otherwise H2 leaves one of the two circumscription orientations, resolved by H3 or H3-rev.

### Global Desargues property

Unfold perspective-from-a-point into two noncollinear triangles, seven distinct vertices plus center, and three distinct concurrent connectors. If all three corresponding side-line pairs are distinct, package the data as the configuration above and apply H. If any corresponding side-line pair is equal, the source perspective-from-a-line predicate is already satisfied through its implication side condition; no undefined intersection needs to be constructed for that pair.

## 6. Proof obligations and status

| Component | Status in this repository |
|---|---|
| J-total, M-total, U adapters | OPEN |
| cyclic/reversal incidence adapters | OPEN |
| Desargues configuration structure | SPECIFIED |
| twelve forbidden-collinearity lemmas | OPEN |
| H1 and its three Pappus instances | SPECIFIED, not proved locally |
| H1-rot | SPECIFIED, not proved locally |
| H2 eight-branch classification | SPECIFIED, not proved locally |
| H3 and its three Pappus instances | SPECIFIED, not proved locally |
| H3-rev | SPECIFIED, not proved locally |
| configuration-level Hessenberg theorem | SPECIFIED, not proved locally |
| global Desargues property | SPECIFIED, not proved locally |

There are six Pappus applications in the source proof: three in H1 and three in H3. A transfer that merely says “apply Pappus” without constructing the six-point data and proving the three line inequalities is incomplete.

## 7. Boundary and references

- The Fano audit is a finite exact certificate, not a proof of the general Hessenberg theorem.
- No Lean source, Lean compilation, or external proof-assistant import is added here.
- The Isabelle/Coq proofs establish the theorem in those systems; they do not count as a locally checked proof in this repository.
- The local theorem remains OPEN until all obligations above are discharged.

References:
- Bordg, AFP theory: https://isa-afp.org/browser_info/current/AFP/Projective_Geometry/Pappus_Desargues.html
- Bordg, Pappus property: https://isa-afp.org/browser_info/current/AFP/Projective_Geometry/Pappus_Property.html
- Bordg, Desargues property: https://isa-afp.org/browser_info/current/AFP/Projective_Geometry/Desargues_Property.html
- Bezem–Hendriks (2008), DOI: https://doi.org/10.1007/s10817-007-9086-x
- Bezem–Hendriks Coq files: https://argo.matf.bg.ac.rs/downloads/HessenbergsTheorem/
- Cronheim (1953), DOI: https://doi.org/10.2307/2031794
