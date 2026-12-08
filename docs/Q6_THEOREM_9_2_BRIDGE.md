# Q6 bridge to Adiprasito Theorem 9.2: dimension-three acceptance plan

**Status:** exact prerequisites are partly certified; the ambient triangulated 3-manifold and its Artinian certificate are not yet constructed. This note narrows the remaining work without promoting the graph-level checks to a theorem.

## 1. Correct target in dimension three

For a triangulated rational 3-manifold, the parameter in Theorem 9.2 is (d=4). The (k=1) Lefschetz map is therefore

\[
\mathcal B^1(M^3)\xrightarrow{\cdot\ell^2}\mathcal B^3(M^3).
\]

The test must be carried out after choosing an admissible Artinian reduction and quotienting by the interior socle. A witness for one fixed reduction establishes a nonzero determinant polynomial in \(\ell\) for that reduction; it does not, by itself, establish the open-dense statement in the space of Artinian reductions.

## 2. Topological input: what the railway conditions actually require

The Q6 graph has dimension one. In a combinatorial 3-manifold, this is at the threshold \(d/2-1=1\) in §9.3. The railway parameter in (5′)–(6′) is then \(k=2\), so the required homology injections are only through dimension

\[
k-2=0.
\]

Thus these two clauses require injectivity on \(H_0(-;\mathbb Q)\), not injections on \(H_1\) or \(H_2\). The remaining railway requirements are not optional: conditions (1)–(3), codimension-zero métro structure where applicable, the actual initial-segment neighborhoods and complementary manifolds, and their maps into the ambient manifold must be constructed and checked.

The existing binary-reflected Gray audit verifies that every coordinate-face restriction is a Gray Hamiltonian path and that its nonempty prefixes are connected. This is a useful graph-order certificate, but it does **not** identify those prefixes with the geometric objects \(N_{W'}/U\) and the complementary manifold in (5′)–(6′). Consequently it is not yet a §9.3 railway certificate.

Adiprasito §9.3 also states existence of hereditary octavian railways for every subcomplex of dimension at most \(d/2-1\) in a combinatorial \((d-1)\)-manifold. For Q6 this makes an explicit ambient triangulation plus an explicit railway construction the natural geometric target.

## 3. Ambient triangulation gate

The current exact twisted-cubic realization certifies a straight-line embedding of the abstract Q6 graph in \(\mathbb R^3\): distinct nonincident edge segments are disjoint, and incident edges meet only at their common endpoint. It does not provide a triangulation of \(S^3\) having the graph as a subcomplex.

The next geometric artifact must contain:
- a finite tetrahedral complex triangulating a closed PL 3-manifold (preferably \(S^3\) for the first test);
- an injective vertex map identifying the 64 Q6 vertices;
- the 192 Q6 edges as actual 1-simplices;
- exact face-incidence and link checks proving the ambient complex is a closed combinatorial 3-manifold;
- a proof/check that the embedded Q6 graph is the intended subcomplex, not merely an abstractly isomorphic graph elsewhere.

Until this gate passes, no Artinian calculation on a surrogate complex should be labelled the Q6 instance.

## 4. Exact algebraic certificate after the geometric gate

Given the resulting simplicial complex \(M\), construct over \(\mathbb Q\):

1. the Stanley–Reisner ideal \(I_M\), with all minimal nonfaces;
2. a rank-four linear system of parameters \(\Theta\), with an exact rank/regularity certificate;
3. graded bases and multiplication tables for \(A(M)=\mathbb Q[x_v]/(I_M+\Theta)\);
4. the interior socle in each relevant degree and the quotient spaces \(B^1(M),B^3(M)\);
5. the multiplication matrix \(L_{\ell^2}:B^1\to B^3\) for a rational \(\ell\).

The decisive fixed-reduction witness is

\[
\dim B^1=\dim B^3,\qquad
\det [x_i\ell^2]_{B^3}\ne0.
\]

For an equivalent pairing test, first certify that the relevant degree pairing identifies the target quotient with the dual of the source; then form the exact matrix of
\[
Q_{\ell}(a,b)=\deg(a b\ell^2),\qquad a,b\in B^1
\]
(or its correctly induced Artinian representatives). Do not assume this equivalence before the pairing and socle quotient have been checked.

To support the full open-dense conclusion in Theorem 9.2, retain the determinant as a polynomial in the coordinates of \(\ell\) and certify the admissible open set of Artinian reductions separately. A single rational \(\ell\) is a witness, not a substitute for that quantifier.

## 5. Biased Poincaré / Hall–Laman gate

Theorem 9.2's biased Poincaré clause applies for \(k<d/2\), hence includes \(k=1\) when \(d=4\). It must be audited separately from the Lefschetz determinant. For every relevant squarefree monomial ideal \(J\), the exact pairing map must have the required nondegeneracy on the first factor. The certificate should enumerate the relevant monomial supports (or give a mathematically justified symmetry reduction), report exact ranks, and include the annihilator/dual formulation where used by the proof.

## 6. Current evidence and scope

Already available on the PR branch:
- exact Q6 cubical chain-complex ranks and boundary identities;
- exact K'un-referenced split \(64=1+7+7+49\);
- rational straight-line graph embedding with exact pairwise edge checks;
- Gray-code coordinate-face/prefix connectivity audit;
- exact C4 surface Lefschetz witness and exact C4 envelope/stress checks.

Still open:
- explicit closed combinatorial 3-manifold triangulation containing Q6 as a subcomplex;
- explicit geometric railway/métro and its actual (5′)–(6′) maps;
- dimension-four Artinian/socle computation and \(\ell^2\) witness on that manifold;
- biased Poincaré nondegeneracy audit for the required squarefree monomial ideals.

**No full Q6 application of Theorem 9.2 is claimed by this plan.**

## References

Karim Adiprasito, *Combinatorial Lefschetz Theorems Beyond Positivity*, Theorem 9.2 and §§9.3–9.4 (especially the bound \(k-2\) in (5′)–(6′)).
