# GEOM-NARESSI-27 — parity-compatible Z2 cohomology on Q6

## Question

Can the scalar Z2 defect cochain from the earlier Q6 construction be
restricted to the fermion-parity-positive sector and still produce a
nontrivial flat holonomy on the selected SU(2)23 logical doublet?

The coordinate order is fixed by the six-Majorana dossier and PR #2013:
\[
(x_1,x_2,x_3,x_4,x_5,x_0).
\]
In this convention
\[
P_f=-Z_4Z_5Z_0,
\qquad
P_f=+1 \iff x_4+x_5+x_0=1\pmod 2.
\]

## The induced parity-positive cubical subcomplex

An edge of Q6 changes one coordinate. Toggling any active coordinate
\((x_4,x_5,x_0)\) changes the parity condition, so no such edge lies
inside the induced parity-positive subcomplex. The only retained edges
toggle one of the spectator coordinates \((x_1,x_2,x_3)\).

The active occupation must therefore be one of
\[
100,\quad 010,\quad 001.
\]
For each fixed active occupation, the eight spectator assignments form
one copy of the full cubical 3-cube. The induced complex is consequently
the disjoint union
\[
K_+=Q_3^{(100)}\sqcup Q_3^{(010)}\sqcup Q_3^{(001)}.
\]

Each component has
\[
(V,E,F_2)=(8,12,6),\qquad
\beta_1(\text{1-skeleton})=12-8+1=5.
\]
The six square boundaries have rank five over \(\mathbb F_2\). Hence
\[
\dim H_1(Q_3;\mathbb F_2)=5-5=0.
\]
Since the three components are disjoint,
\[
(V,E,F_2)(K_+)=(24,36,18),\quad
\beta_1( K_+^{(1)})=15,\quad
\operatorname{rank} d_2=15,
\]
and
\[
\boxed{H_1(K_+;\mathbb F_2)=H^1(K_+;\mathbb F_2)=0.}
\]

The cohomology statement follows from duality of finite-dimensional
chain/cochain complexes over a field. Equivalently, every flat scalar
Z2 edge connection is a vertex gauge coboundary on each component.

## Restriction to the selected logical doublet

The PR #2013 logical doublet is the x4=0 sector with active occupations
\[
010,\quad 001.
\]
It is the disjoint union of two spectator cubes:
\[
K_{\mathrm{log}}=Q_3^{(010)}\sqcup Q_3^{(001)}.
\]
Its exact counts are
\[
(V,E,F_2)=(16,24,12),\quad
\beta_1( K_{\mathrm{log}}^{(1)})=10,\quad
\operatorname{rank}d_2=10.
\]
Thus
\[
\boxed{H^1(K_{\mathrm{log}};\mathbb F_2)=0.}
\]

**Consequence.** On this unpunctured parity-preserving cubical
subcomplex, there is no nontrivial flat scalar Z2 line character and
therefore no scalar Wilson sign that can induce a nontrivial logical
holonomy. Every flat edge sign assignment is gauge-equivalent to +1 on
each connected component. This is stronger than merely observing that
the particular PR #2014 negative edge lies outside the logical sector:
it rules out every flat scalar Z2 cohomology class on the specified
unpunctured logical subcomplex.

The SU(2)23 action mixes the two active basis states 010 and 001. The
cubical transport complex itself has no edges between these two
components. A matrix-valued transport that mixes them is additional
structure; it is not represented by a scalar Z2 edge cochain on
\(K_{\mathrm{log}}\). If such a transport is required to commute with
the irreducible SU(2)23 doublet, Schur's lemma restricts it to a scalar
operator, but it does not manufacture a nontrivial scalar line
character when \(H^1=0\).

## Reproducible exact certificate

Run:
- `python scripts/audit_geom_naressi_27_parity_z2_cohomology.py`
- `python -m unittest tests.test_geom_naressi_27_parity_z2_cohomology -v`

The audit uses only Python's standard library and exact arithmetic over
\(\mathbb F_2\). It checks each component's V/E/square counts, graph
cycle rank, rank of the square-boundary map, and the logical-doublet
restriction.

## What this does not prove

This is a no-go result for **flat scalar Z2 connections on the
unpunctured induced parity-positive cubical subcomplex**. It does not
exclude:
1. a punctured complex obtained by removing a symmetry-compatible set
   of faces/cells around a defect core;
2. a connection with nonzero curvature supported on a specified defect;
3. a matrix-valued connection with an explicit SU(2)23 intertwiner;
4. a physical nematic director connection or a Pin/Spin lift not
   identified with this scalar cochain;
5. a different parity-compatible defect construction with a canonical
   Fano/Q6 symmetry orbit.

In particular, it does not establish a physical Majorana braid, a
protected logical gate, or a microscopic Möbiuson Hamiltonian.

## Epistemic status

- **EXACT_CERTIFICATE:** \((V,E,F_2)=(24,36,18)\), cycle rank 15,
  boundary rank 15, and \(H_1(K_+;\mathbb F_2)=0\).
- **EXACT_CERTIFICATE:** logical doublet subcomplex counts
  \((16,24,12)\), cycle rank 10, boundary rank 10, and
  \(H^1(K_{\mathrm{log}};\mathbb F_2)=0\).
- **PROVED:** flat scalar Z2 gauge classes on a finite complex are
  classified by \(H^1(-;\mathbb F_2)\); therefore all such flat
  connections on these complexes are gauge-trivial.
- **OPEN:** symmetry-compatible punctures, defect curvature, a
  matrix-valued SU(2)23 transport, and physical director/Pin/Spin
  realization.

The result is a precise obstruction, not a claim that every possible
Möbiuson or every Q6 transport is trivial.
