# GEOM-NARESSI-28 — Fano-subgroup-symmetric punctures and logical holonomy

## Purpose

GEOM-NARESSI-27 proved that the unpunctured parity-preserving logical
complex has no nontrivial flat scalar Z2 character. We now ask whether
a puncture pattern invariant under the coordinate-permutation subgroup
of the Fano linear group can create a nontrivial scalar holonomy on the
logical SU(2)23 doublet.

Each of the two logical basis states, with active occupations 010 and
001, carries a spectator cube Q3 on coordinates (x1,x2,x3). The group
S3 permuting these three coordinates is a subgroup of GL(3,2), the
Fano linear group.

## Why a single square is not enough

The spectator cube has
\[
(V,E,F_2)=(8,12,6),\qquad
\dim Z_1=E-V+1=5.
\]
The six square boundaries have rank five, with their sole relation
being the sum of all six boundaries. Removing only one square leaves
the other five boundaries, which still have rank five. Thus
\[
\dim H_1=5-5=0.
\]
A single missing square does **not** create a homology class. This
corrects the tempting but false "one-face puncture" argument: the
boundary of the missing square is still the sum of the five retained
square boundaries.

## Orbit punctures and the exact symmetry test

First remove one S3 orbit of faces, namely the three faces xi=0, while
retaining the three faces xi=1. The retained square-boundary rank is
three, so
\[
\dim H_1=5-3=2.
\]
But an exhaustive cochain calculation modulo vertex gauge finds no
nonzero S3-invariant class in H^1. Therefore this smaller S3-invariant
puncture pattern does not support a nontrivial scalar character that
is itself S3-equivariant.

Now remove the full set of six square 2-cells, retaining all twelve
edges and eight vertices. This is the full S3-symmetric puncture of the
spectator cube. Its exact counts are
\[
(V,E,F_{2,\mathrm{retained}})=(8,12,0),\qquad
\dim H_1=5.
\]
The script enumerates all 4096 edge 1-cochains, all 128 vertex-gauge
coboundaries, and the six coordinate permutations. It tests invariance
of a cohomology class by requiring the transformed cochain difference
to be a vertex coboundary (not by demanding a strictly invariant
representative). The result is
\[
\boxed{\dim H^1(Q_3^{(1)};\mathbb F_2)^{S_3}=1.}
\]
There is exactly one nonzero S3-invariant scalar cohomology class.

The audit provides an explicit representative supported on four
spectator edges and an explicit square boundary on which it evaluates
to one. Hence its Wilson sign on that puncture loop is
\[
W=-1.
\]
The class is invariant under S3 up to vertex gauge, which is the
correct notion of equivariance for a line-bundle connection.

## Logical doublet

Use the same S3-invariant cohomology class in both logical spectator
fibres, active states 010 and 001. Since the scalar transport is
identical on both components, its induced holonomy on the logical
doublet is
\[
\boxed{U_{\mathrm{log}}=\operatorname{diag}(-1,-1)=-I_2.}
\]
This is central and commutes with the irreducible SU(2)23 action.

**It is not a nontrivial projective single-qubit gate.** On an isolated
qubit, -I2 is a global phase:
\[
U_{\mathrm{log}}X_MU_{\mathrm{log}}^{-1}=X_M,\qquad
U_{\mathrm{log}}Z_MU_{\mathrm{log}}^{-1}=Z_M.
\]
It could be observable only as a relative phase against another
coherent sector/reference in a specified interferometric protocol.

Schur's lemma explains the limitation: any holonomy commuting with the
full irreducible SU(2)23 action is scalar. Thus a noncentral projective
logical gate requires relaxing full SU(2) equivariance, the scalar
Z2-only model, or the irreducible-doublet assumption.

## Fano symmetry: exact scope

The coordinate-permutation S3 is a genuine subgroup of GL(3,2), so
this construction is equivariant under that Fano subgroup. However,
the full GL(3,2) does not act by automorphisms of the cubical Q3 graph.
A linear graph automorphism must send each weight-one vector to another
weight-one vector; hence its matrix must be a permutation matrix. The
intersection of GL(3,2) with the linear automorphism group of the
spectator cube is therefore S3.

Full GL(3,2) Fano covariance would require a separately defined
transport graph or a different adjacency structure. It must not be
claimed for the present cubical graph.

## Reproducible certificate

Run:
- `python scripts/audit_geom_naressi_28_punctured_logical_holonomy.py`
- `python -m unittest tests.test_geom_naressi_28_punctured_logical_holonomy -v`

The audit performs exact enumeration over F2, computes graph cycle
rank and square-boundary ranks, enumerates cochains and vertex gauges,
checks S3-invariance modulo gauge, and finds a Wilson-minus-one
puncture-boundary witness.

## Epistemic status

- **EXACT_CERTIFICATE:** one S3 orbit of three punctures gives H1
  dimension two but no nonzero S3-invariant scalar class.
- **EXACT_CERTIFICATE:** the full six-face puncture gives H1 dimension
  five and exactly one nonzero S3-invariant scalar class.
- **EXACT_CERTIFICATE:** the explicit invariant class has a
  Wilson-minus-one square-boundary witness; identical copies induce
  U_log=-I2.
- **PROVED:** -I2 is projectively trivial on an isolated qubit;
  Schur's lemma excludes a noncentral holonomy commuting with the
  irreducible SU(2)23 doublet.
- **OPEN:** physical realization and energetic stability of the
  six-face defect core; extension from Fano S3 to full GL(3,2) using
  another transport graph; relative-phase interferometry; a
  noncentral projective gate after symmetry relaxation.

No physical Majorana braid or protected nontrivial logical gate is
claimed.
