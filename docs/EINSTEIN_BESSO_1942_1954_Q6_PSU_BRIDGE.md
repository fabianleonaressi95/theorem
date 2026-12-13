# Einstein–Besso 1942–1954: a mathematical bridge to Q6–PSU

**Status:** historical source review + research programme. This document does not claim that Einstein anticipated Q6, PSU, an Anti-Twin, or a traversable throat.

## 1. Scope and source discipline

The dossier follows three distinct questions visible in Einstein's correspondence with Michele Besso:

1. What geometric structure could carry gravity and electromagnetism?
2. When are field equations mutually compatible, and do they admit a sufficiently large solution space?
3. Can one establish globally regular, physically meaningful solutions?

The letters are primary historical evidence; the modern mathematical bridge below is our own proposed formalization.

### Sources located

- **August 1942, Einstein to Besso**, Correspondance 1903–1955, ed. Pierre Speziali (Hermann, 1972), letter no. 141. The letter discusses four complex coordinates (eight real dimensions) and a Hermitian metric. A detailed modern historical quotation is available in Goenner's review, *On the History of Unified Field Theories. Part II* (Living Reviews in Relativity, 2014): https://link.springer.com/article/10.12942/lrr-2014-5 ; open version: https://pmc.ncbi.nlm.nih.gov/articles/PMC5255905/ . Christie's catalogue describes the autograph letter as two pages in German: https://onlineonly.christies.com/s/einstein-letters-friend-part-i/dense-exposition-unified-field-theory-41/42239
- **15 April 1950, Einstein to Besso**, Speziali no. 172. Christie's identifies the autograph letter as 1½ pages in German and describes its discussion of field definition and the empirical bridge: https://onlineonly.christies.com/s/einstein-letters-friend-part-i/deep-thought-approach-god-45/42243 . Goenner's historical analysis also connects this date with Einstein's unresolved choice between weak and strong field equations and the compatibility question. These are related but should not be collapsed into a claim that the entire letter is exclusively about that technical issue.
- **14 May 1954, Einstein to Besso**, Speziali no. 206. Christie's describes a two-page German autograph letter, with a partial Italian translation, containing a mathematical exposition of geodesic motion in a weak gravitational field: https://onlineonly.christies.com/s/einstein-letters-friend-part-i/equations-case-general-relativity-50/42248
- **12 July 1954, Besso to Einstein** and **10 August 1954, Einstein to Besso**, Speziali no. 210 for the reply. The supplied audio transcript reproduces portions of both letters, but is a secondary Italian narration, not a facsimile or diplomatic transcription. The August reply's key issue is the existence/construction of regular solutions of nonlinear systems and the possibility that physics may not ultimately be founded on a continuous field.
- **August 1942 and 10 August 1954 original autographs** are catalogued as German-language letters. The latter is described as 2 2/3 pages with a separate partial transcription by Besso: https://www.lotsearch.de/lot/einstein-albert-1879-1955-autograph-letter-signed-a-e-to-michele-25828623?page=8

**Access limitation:** catalogue descriptions and scholarly quotations are not substitutes for complete critical transcriptions. No claim is made here to have obtained all original letter images or complete German texts.

## 2. 1942: Hermitian geometry, stated precisely

Einstein's reported proposal uses complex coordinates
\[
z^i=x^i+i y^i,\qquad i=1,\ldots,4,
\]
which amount to eight real coordinate functions, and a Hermitian tensor
\[
g_{i\bar k}=\overline{g_{k\bar i}}.
\]

In a local coordinate representation, write a Hermitian matrix as
\[
g=h+i b,
\]
where the Hermitian condition implies
\[
h^T=h,\qquad b^T=-b
\]
for real matrices h and b. In four complex dimensions this gives 10 real symmetric components and 6 real antisymmetric components at a point (before coordinate freedom, field equations, and constraints are taken into account).

This is a clean algebraic decomposition. It does **not** by itself identify b with the electromagnetic field, nor does it provide a unique tetrad, connection, or action. Those identifications require additional equations and transformation laws.

### Tetrad bridge (proposed, conditional)

A Hermitian metric may locally be represented by a complex coframe when a suitable nondegenerate Hermitian form exists:
\[
g_{i\bar j}=E_i{}^A\,\eta_{A\bar B}\,\overline{E_j{}^B}.
\]
This is a factorization/choice of frame, not a field equation. To obtain a real Lorentzian tetrad and a physical electromagnetic 2-form, one must specify a real slice, signature, gauge group, connection, and reality conditions. No unique reduction follows from the 1942 letter alone.

## 3. 1950: compatibility is not existence

The historical discussion distinguishes weaker and stronger versions of Einstein's generalized field equations. A variational derivation can establish a formal route to a weak system; stronger formal conditions may impose additional constraints. The key mathematical distinction is:

- **formal derivability:** equations follow from a stated variational or geometric prescription;
- **compatibility:** differential constraints do not overdetermine the system or force contradictions;
- **existence:** at least one solution satisfies the equations and constraints;
- **global regularity:** the solution extends over the full intended manifold without prohibited singularities;
- **physical adequacy:** the solution has the correct limiting behaviour and observable consequences.

These are separate proof obligations. In particular, a chain-complex identity such as
\[
D_1D_0=0
\]
is an exact algebraic compatibility identity for the chosen discrete boundary operators. It is not a proof that a nonlinear gravitational/electromagnetic PDE system has a solution.

## 4. 1954: regularity as a global problem

For a two-sided model with signed proper-distance coordinate l, the proposed throat conditions are
\[
r(0)=r_0>0,\qquad r'(0)=0,\qquad r''(0)>0,
\]
and a finite, nonzero lapse
\[
0<N(0)<\infty.
\]
These are geometric throat conditions for a chosen ansatz. They do not prove that the ansatz solves Einstein, Einstein–Cartan, teleparallel, or a nonlocal Frolov-type field equation.

For the PSU–Anti-Twin convention currently used in this project:
\[
l<0:\ \mathrm{AntiTwin},\qquad l=0:\ \mathrm{throat},\qquad l>0:\ \mathrm{PSU}.
\]

A genuine regularity audit must check, in a regular chart and frame:

1. nondegeneracy and signature of the metric;
2. finiteness of scalar polynomial curvature invariants and, where relevant, torsion invariants;
3. regularity of the tetrad/coframe and connection (not merely of coordinate components);
4. satisfaction of the field equations and constraint equations across l=0;
5. well-posed boundary/asymptotic conditions on both ends;
6. finite, conserved fluxes and matching conditions through the throat.

A coordinate divergence alone is not proof of a physical singularity; conversely, finite selected invariants alone do not prove global regularity or geodesic completeness.

## 5. Q6 bridge: what is exact and what remains open

The Q6 decomposition is
\[
64=1+7+7+49=(1+7)\otimes(1+7).
\]
It is a representation-space decomposition once the two 8-dimensional factors and their constant/orthogonal projectors are fixed.

The Hermitian 4-complex-dimensional tensor decomposition above has 10+6 real components. There is no dimension-preserving canonical identification between 1+7+7+49 and 10+6. Therefore this dossier does **not** assign the Q6 7-sectors to the symmetric/antisymmetric parts of the Hermitian metric. Any such map must be explicitly constructed, equivariant under the chosen symmetry groups, and checked for rank, kernel, and reality conditions.

### Proposed discrete-to-continuum data

Let Q6 carry its oriented chain complex
\[
C_2\xrightarrow{D_2}C_1\xrightarrow{D_1}C_0,
\qquad D_1D_2=0.
\]
Let P be a separately specified reconstruction/projection from discrete cochains to continuum fields. A meaningful bridge requires:

- explicit definition of P on vertices, edges, faces, and the 1+7+7+49 blocks;
- a commuting or controlled-commutator relation between discrete and continuum differential operators;
- metric/Hodge-star compatibility, including orientation and diagonal-edge weights;
- convergence or consistency estimates under refinement;
- preservation of constraints and flux conservation.

The already established identity D1D2=0 for the oriented square subdivision remains an exact combinatorial certificate. It is not yet a convergence theorem to a continuum field theory.

## 6. Four concrete proof obligations for this repository

| ID | Obligation | Required evidence | Status |
|---|---|---|---|
| EB-01 | Hermitian decomposition | Prove h symmetric and b antisymmetric from g†=g; test coordinate/frame transformation rules | **PROVED** (pointwise algebra only) |
| EB-02 | Hermitian-to-tetrad reduction | Specify real slice, signature, coframe, gauge group, connection, and reality conditions | **OPEN** |
| EB-03 | Discrete compatibility | Verify boundary-of-boundary identities and commuting projection diagram for the selected Q6 complex | **EXACT_CERTIFICATE** for existing D1D2=0; continuum compatibility **OPEN** |
| EB-04 | Regular two-ended solution | Solve a declared field system with throat matching, regular invariants, constraints, and asymptotics | **OPEN** |

No numerical or physical result is upgraded to a proof by inclusion in this historical dossier.

## 7. Immediate implementation sequence

1. Add a symbolic Hermitian-matrix audit for g=h+i b and its 10+6 real decomposition.
2. Define the real Lorentzian slice and tetrad ansatz independently of the Q6 identification.
3. Construct the explicit Q6-to-field reconstruction map P and test its equivariance and rank.
4. Only then couple the reconstructed fields to a declared action/equation set (Einstein–Cartan, teleparallel, or a specified nonlocal model).
5. Run a two-sided regularity and flux audit across l=0; keep all negative-l sectors signed.

## References

- H. Goenner, “On the History of Unified Field Theories. Part II. (ca. 1930–ca. 1965),” *Living Reviews in Relativity* 17 (2014), https://doi.org/10.12942/lrr-2014-5 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC5255905/
- A. Einstein and M. Besso, *Correspondance 1903–1955*, ed. Pierre Speziali, Hermann, Paris, 1972; relevant letters nos. 141, 172, 206, 210.
- Christie's catalogue records for the 1942, 15 April 1950, and 14 May 1954 autograph letters, linked above.
- User-supplied Italian audio transcript of the July/August 1954 Besso–Einstein exchange (conversation attachment, 13 December 2026); secondary source, not the original manuscript.
