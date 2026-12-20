# Q6 / torus face-ring bridge: exact combinatorial stage

## 1. Concrete triangulation

Use the 7-vertex Csaszar triangulation. Vertices are Z/7Z and its 14 facets are the translates of {0,1,3} and {0,2,3}:
\[
F=\{\{i,i+1,i+3\},\{i,i+2,i+3\}:i\in\mathbb Z/7\}.
\]
All indices are modulo 7. The 1-skeleton is K7: 21 edges, each in exactly two facets. Every vertex link is a connected 6-cycle. Thus the certificate gives a closed triangulated 2-manifold with Euler characteristic 7-21+14=0, i.e. the torus.

## 2. Stanley–Reisner face ring

Over a coefficient field k, define
\[
k[\Delta]=k[x_0,\ldots,x_6]/I_\Delta,\quad
I_\Delta=(x_ax_bx_c:\{a,b,c\}\notin F).
\]
Since every pair is an edge, the minimal nonfaces are exactly the 21 triples that are not facets. The Krull dimension is 3. The face-ring h-vector is
\[
h(\Delta)=(1,4,10,-1).
\]
The negative final entry matters: do not silently treat this torus face ring as the Cohen–Macaulay face ring of a sphere. This is the face ring before any Artinian or socle reduction.

## 3. Adiprasito Theorem 9.2: scope

For a 2-dimensional rational triangulated manifold, the theorem's dimension parameter is d=3, with relevant indices k=0,1. The Artinian reduction and interior-socle quotient have graded dimensions derived in Section 4. The generic Lefschetz theorem concerns an open-dense set of reductions and linear forms; it does not by itself certify the displayed fixed parameter matrix or a specific Lefschetz element.

## 4. Interior socle and quotient B

For the torus, \(\widetilde\beta_0=0\), \(\widetilde\beta_1=2\), \(\widetilde\beta_2=1\). Schenzel's formula gives \(\operatorname{Hilb}(A;t)=1+4t+10t^2+t^3\). Adiprasito Proposition 3.9 gives interior-socle dimensions 0 in degree 1 and 6 in degree 2; the degree-3 fundamental class is retained. Hence
\[
\boxed{\operatorname{Hilb}(B;t)=1+4t+4t^2+t^3.}
\]
The Lefschetz maps have dimensions 1x1 and 4x4. Their actual matrices/ranks for the displayed fixed l.s.o.p. have not been computed; the generic theorem applies on an open-dense set of reductions, and membership of this particular l.s.o.p. in that set is not proved.

## 5. Exact computation script (execution pending)

A SymPy script, `scripts/audits/q6_torus_lefschetz_exact_witness.py`,
now constructs the quotient relation matrices over Q, computes the
right kernel of the degree-three multiplication pairing as the
degree-two interior socle, and searches for a rational \(\ell\) with
nonzero determinant of \(Q_\ell=(\deg(x_i x_j\ell))\) and nonzero
\(\deg(\ell^3)\). It writes an exact JSON certificate containing the
socle basis, 4-by-4 matrix and rational determinants. The dedicated
Actions workflow has been added but has not yet produced a verified
run. No witness or determinant value is claimed until CI completes.

## 6. Comparison with Q6
For a 2-dimensional rational triangulated manifold, the theorem's dimension parameter is d=3, with relevant indices k=0,1. This identifies a framework to investigate generic Lefschetz maps after the required reduction data are specified. This audit does not choose an Artinian/socle reduction or a Lefschetz element, and computes no Lefschetz isomorphism.

## 4. Comparison with Q6

The 7-vertex triangulation has 7 vertices, 21 edges and 14 triangles. The separate 8-by-8 product cellulation has 64 vertices, 128 edges and 64 square faces. Q6 has 64 binary states and 192 hypercube edges. These are different complexes and different levels of description.

The Q6 quotient decomposition 60=6+6+6+6+36 is a representation-theoretic result from the separate GAP audit. No isomorphism between that quotient and a graded component, quotient, or Lefschetz module of k[Delta] is asserted. A meaningful comparison first requires specifying the coefficient field, reduction, grading, and maps on both sides.

## 7. Status

- Triangulation, face counts, links, minimal nonfaces, and face-ring presentation: **EXACT_COMBINATORIAL** (scripted certificate).
- Face-ring h-vector: **EXACT_COMBINATORIAL**.
- Explicit l.s.o.p. specified and facet restrictions algebraically certified by a Vandermonde argument; execution script added but not yet run.
- Hilbert function of A and graded dimensions of B from Schenzel/Novik–Swartz homology formulas: **EXACT_THEORETICAL_DERIVATION**.
- Exact quotient/socle/Lefschetz computation script and CI workflow: **ADDED; EXECUTION PENDING**.
- Explicit interior-socle basis, matrix and determinant values: **OPEN UNTIL CI CERTIFICATE**
- Generic theorem predicts full ranks 1 and 4 on its open-dense locus; an explicit rank certificate for this reduction remains **OPEN**.
## 5. Status

- Triangulation, face counts, links, minimal nonfaces, and face-ring presentation: **EXACT_COMBINATORIAL** (scripted certificate).
- Face-ring h-vector: **EXACT_COMBINATORIAL**.
- Concrete Artinian/socle reduction: **OPEN**.
- Lefschetz element and ranks/isomorphisms: **OPEN**.
- Comparison with the Q6 60-dimensional quotient: **OPEN**.
- Optical/physiological interpretation: **OPEN**.

Run the command: python3 scripts/audits/q6_torus_face_ring_audit.py. The standard-library script writes audits/Q6_TORUS_FACE_RING_AUDIT.json.
