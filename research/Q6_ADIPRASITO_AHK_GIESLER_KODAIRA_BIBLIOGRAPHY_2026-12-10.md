# Q6 bibliography and hypothesis audit: Adiprasito, AHK, toric Hodge theory, Giesler and PL topology

**Date:** 2026-12-10  
**Purpose:** primary-source bibliography and transfer-hypothesis checklist for the Q6 Adiprasito programme and its separate AHK–Giesler toric branch.  
**Status:** literature audit; not a proof of the Q6 metro, the S6 homology injections, or an algebra comparison.

## 1. Executive map

The literature supports several rigorous but distinct packages:

1. **Adiprasito:** a generic combinatorial Lefschetz theorem for specified Artinian/socle reductions, with a railway/metro construction and homological hypotheses in the manifold version.
2. **Adiprasito–Huh–Katz (AHK):** Hard Lefschetz and Hodge–Riemann for the Chow ring of a matroid.
3. **Batyrev–Cox / Giesler:** primitive Hodge pieces of toric hypersurfaces and interior Jacobian modules; Giesler's Kodaira–Spencer paper is a separate deformation-theoretic result.
4. **Reisner / Hochster / Novik–Swartz:** local link conditions, Cohen–Macaulayness, face rings, socles and Gorenstein quotients.
5. **Rourke–Sanderson / Pachner:** PL regular neighbourhoods, shellings and bistellar methods.

These packages are not interchangeable. In particular, a theorem about the AHK Chow ring or a primitive Hodge module does not imply the Adiprasito S6 statement unless a concrete map/correspondence is defined and its products, degrees, Lefschetz class and pairing/socle compatibility are proved.

## 2. Primary sources and precise use

### A. Karim Adiprasito — combinatorial Lefschetz theorem

**Karim Adiprasito**, “Combinatorial Lefschetz Theorems Beyond Positivity,” arXiv:1812.10454v4 (2 July 2019).  
Primary source: https://arxiv.org/abs/1812.10454  
PDF: https://arxiv.org/pdf/1812.10454

- **Theorem 9.2:** generic Lefschetz isomorphism for the paper's specified Artinian/socle reductions of the face ring of a triangulated rational manifold, in the stated degree range; in the combinatorial case it also gives the corresponding biased Poincaré-duality nondegeneracy on squarefree monomial ideals. Use the theorem's exact quantifiers and definitions, not an informal slogan.
- **§7.1:** defines the railway structure. In particular, the prefix neighbourhood is built from unions of stars and must satisfy the regular-neighbourhood, boundary and terminal-link conditions in the definition. A list of PL links alone is not the railway.
- **§9.3:** in the manifold version the spherical acyclicity assumptions are replaced by the two inclusion-injectivity conditions (5′) and (6′), in the range through degree k−2. For the present S6 target (d=7,k=3), this means H0 and H1. For the distinct M3 target (d=4,k=2), it means H0 only.
- **Q6 consequence:** selected 4D/5D link shellings are local PL input only. They do not prove the actual prefix-neighbourhood identities or the S6 H0/H1 maps.

**Publication/status caution.** The cited source is the arXiv v4 manuscript. The author's research page notes that the work was not resubmitted and that the current version, to the author's knowledge, corrects an earlier issue concerning integral tropical Hodge groups; it also describes parts as overtaken by later developments. Do not describe this as an Annals-published theorem. Author page: https://www.math.uni-bonn.de/people/adiprasito/ (research/publications page; verify the current note before making a status claim).

### B. Adiprasito–Huh–Katz — matroid Chow ring

**Karim Adiprasito, June Huh, Eric Katz**, “Hodge Theory for Combinatorial Geometries,” *Annals of Mathematics* **188** (2018), no. 2, 381–452. DOI: https://doi.org/10.4007/annals.2018.188.2.1  
Preprint: https://arxiv.org/abs/1511.02888  
Journal: https://annals.math.princeton.edu/2018/188-2/p01

- Establishes Poincaré duality, Hard Lefschetz and Hodge–Riemann relations for the Chow ring of a matroid, with the hypotheses and ample classes specified in the paper.
- This is a peer-reviewed, published theorem and is the strongest established Lefschetz package in the Q6 toric/matroid branch.
- **Non-transfer:** it is a theorem about the matroid Chow ring. It is not automatically a theorem about the Artinian/socle algebra B^k(M) in Adiprasito's Theorem 9.2. A transfer requires a constructed graded map/correspondence and proof of compatibility with multiplication, degree, Lefschetz element and pairing/socle.

### C. Batyrev–Cox — toric hypersurface Jacobian rings and Hodge structure

**Victor V. Batyrev, David A. Cox**, “On the Hodge Structure of Projective Hypersurfaces in Toric Varieties,” *Duke Mathematical Journal* **75** (1994), no. 2, 293–338. DOI: https://doi.org/10.1215/S0012-7094-94-07509-1  
Preprint: https://arxiv.org/abs/alg-geom/9306011

- The paper relates graded pieces of toric Jacobian rings to primitive Hodge pieces for quasi-smooth ample hypersurfaces in complete simplicial toric varieties.
- **Use Theorem 10.13 with care:** the middle-index statement includes an exact-sequence formulation; do not replace it indiscriminately by a plain isomorphism. Check the paper's dimension, quasi-smoothness, ampleness and grading conventions against the exact hypersurface under study.
- This is a foundational source for the toric Jacobian/Hodge bridge, independent of Giesler's later formulation for nondegenerate minimal toric hypersurfaces.

### D. Julius Giesler — Kodaira–Spencer map (distinct from the Hodge-module theorem)

**Julius Giesler**, “The Kodaira–Spencer map for minimal toric hypersurfaces,” arXiv:2203.01092 (2022).  
https://arxiv.org/abs/2203.01092

- **Theorem 6.1:** under the stated hypotheses on the lattice polytope (including positive interior lattice-point count, with an additional restriction in dimension two), the kernel of the Kodaira–Spencer map is identified with the Lie algebra of the automorphism group of the ambient toric variety.
- **Corollary 1.2:** in the stated dimension range n≥4, infinitesimal deformations of the hypersurface are accounted for by the Kodaira–Spencer image together with deformations of the ambient toric variety.
- **Use:** deformation-theoretic control and infinitesimal Torelli context. It is not, by itself, the citation for every identification between mixed-Hodge components and interior Jacobian modules.
- **Q6 correction:** cite this paper for the Kodaira–Spencer kernel/deformation statements only. Do not attribute the full interior-Jacobian/mixed-Hodge identification to this article alone.

### E. Julius Giesler — mixed Hodge components and interior Jacobian modules

**Julius Giesler**, *Hodge Theory of Nondegenerate Minimal Toric Hypersurfaces*, doctoral dissertation, University of Tübingen, 21 December 2023. DOI: https://doi.org/10.15496/publikation-90141  
University record: https://publikationen.uni-tuebingen.de/

- Chapter 7 treats Hodge components and Jacobian rings.
- The dissertation states the identification of weight-(n−1) mixed-Hodge components of the hypersurface complement with the corresponding interior Jacobian modules, with its precise grading and hypotheses. In the notation used there, the relevant components are of the form H^{n−k,k−1} at weight n−1.
- The dissertation also warns that in higher degrees certain proposed generators are not linearly independent; quotient-space descriptions remain valid, but one must not infer a basis or dimension from the naive generator list.
- **Q6 correction:** cite this dissertation, together with Batyrev–Cox where appropriate, for the mixed-Hodge/interior-Jacobian statement. Keep it separate from the 2022 Kodaira–Spencer paper.

### F. Danilov–Khovanskii — Newton polyhedra and Hodge–Deligne numbers

**V. I. Danilov, A. G. Khovanskii**, “Newton Polyhedra and an Algorithm for Computing Hodge–Deligne Numbers,” *Mathematics of the USSR-Izvestiya* **29** (1987), no. 2, 279–298. DOI: https://doi.org/10.1070/IM1987v029n02ABEH000970

- Gives an algorithmic framework for Hodge–Deligne numbers of varieties defined by Newton-polyhedron data, including toric settings.
- Useful as an independent numerical/dimension cross-check for Hodge data.
- It does not by itself produce explicit residue representatives, normalized polarization matrices, or an algebra map to the Adiprasito S6 ring.

### G. Reisner and Hochster — Stanley–Reisner rings and Cohen–Macaulayness

**Gerald A. Reisner**, “Cohen-Macaulay Quotients of Polynomial Rings,” *Advances in Mathematics* **21** (1976), 30–49.

**Melvin Hochster**, “Cohen-Macaulay Rings, Combinatorics, and Simplicial Complexes,” in *Ring Theory II*, Lecture Notes in Pure and Applied Mathematics **26** (1977), 171–223.

- Reisner's criterion characterizes when a simplicial complex's Stanley–Reisner ring is Cohen–Macaulay through reduced homology/cohomology vanishing of links.
- Hochster gives the foundational combinatorial-algebraic treatment, including the relation between face rings and homology spheres.
- **Q6 use:** link homology and PL link recognition can support a Cohen–Macaulay gate when all hypotheses and coefficient conventions are met. CM alone is not Gorenstein, does not establish the required socle quotient, and does not imply the Lefschetz map.

### H. Novik–Swartz — face rings of manifolds and Gorenstein quotients

**Isabella Novik, Ed Swartz**, “Gorenstein Rings through Face Rings of Manifolds,” *Compositio Mathematica* **145** (2009), no. 4, 993–1000. DOI: https://doi.org/10.1112/S0010437X09004138  
Preprint: https://arxiv.org/abs/0806.1017

- Theorem 1.3 gives the socle dimensions of an l.s.o.p. Artinian reduction in terms of the reduced Betti numbers: `dim Soc(k(Δ))_i = binom(d,i) β̃_{i−1}(Δ)` for a connected orientable homology manifold without boundary of dimension d−1.
- Theorem 1.4 proves that quotienting by the sum of socle components in degrees below d gives a Gorenstein algebra.
- For a homology sphere, all reduced Betti numbers below the top degree vanish, so the lower socle ideal is zero: the l.s.o.p. reduction is already Gorenstein.
- **Q6 relevance:** this is a key reference for the Artinian/socle audit, but applicability must be checked against the exact object: homology manifold without boundary, coefficient field, generic parameters, and the precise quotient. Do not apply it automatically to a manifold-with-boundary selected subcomplex or to a different algebra.

### I. Karu — Hard Lefschetz for nonrational polytopes

**Kalle Karu**, “Hard Lefschetz Theorem for Nonrational Polytopes,” *Inventiones Mathematicae* **157** (2004), 419–447. DOI: https://doi.org/10.1007/s00222-004-0358-3  
Preprint: https://arxiv.org/abs/math/0112087

- Proves a Hard Lefschetz theorem for the combinatorially defined intersection cohomology of general, possibly nonrational, polytopes.
- Conceptual bridge between toric and combinatorial Hodge theory.
- It does not supply the Q6 railway, the actual S6 homology injections, or an identification with Adiprasito's specific Artinian/socle algebra.

### J. Rourke–Sanderson — PL regular neighbourhoods

**Colin P. Rourke, Brian J. Sanderson**, *Introduction to Piecewise-Linear Topology*, Springer Study Edition, 1982.  
https://link.springer.com/book/10.1007/978-3-642-81735-9

- Standard reference for PL complexes, regular neighbourhoods, isotopy and handle theory.
- Relevant to proving that a candidate star-union is a regular neighbourhood and that its boundary/complement have the required PL properties.
- It does not certify that a particular Q6 union of closed stars satisfies Adiprasito's railway identities; those must be proved for the actual tabula and prefix.

### K. Pachner — shellings and bistellar operations

**Udo Pachner**, “Shellings of simplicial balls and P.L. manifolds with boundary,” *Discrete Mathematics* **81** (1990), 37–47. DOI: https://doi.org/10.1016/0012-365X(90)90178-K

- Establishes relevant shelling/bistellar techniques for simplicial balls and PL manifolds with boundary.
- A successful shelling order can serve as a finite certificate for a ball under the stated shelling criterion.
- Failure of a particular greedy search to find a shelling is inconclusive; not every simplicial ball is shellable.

## 3. Classical Hodge, Kodaira and Torelli references

### Kodaira vanishing is not Kodaira–Spencer

- **Kodaira vanishing:** for a smooth projective complex variety X and an ample line bundle L, the classical statement is H^q(X,K_X⊗L)=0 for q>0. Every use must state X, L, ampleness and q. A PL S6 with no complex structure and no line bundle does not satisfy these hypotheses by implication.
- **Kodaira–Spencer:** the map measures infinitesimal deformation classes. Giesler's 2022 paper is relevant here. It is not a vanishing theorem.

Useful standard sources:
- Akhil Mathew, *Notes on the Kodaira Vanishing Theorem*: https://amathew.wordpress.com/ (lecture notes; use the precise version and hypotheses).
- Claire Voisin, *Hodge Theory and Complex Algebraic Geometry I*, Cambridge University Press, 2002.

### Period maps and infinitesimal Torelli

- **Phillip A. Griffiths**, “On the Periods of Integrals on Algebraic Manifolds,” *Rice University Studies* **54** (1968), no. 4, 21–38.
- **James Carlson, Mark Green, Phillip Griffiths, Joe Harris**, “Infinitesimal Variations of Hodge Structure (I),” *Compositio Mathematica* **50** (1983), 109–205.
- **Ron Donagi**, “Generic Torelli for Projective Hypersurfaces,” *Compositio Mathematica* **50** (1983), 325–353.

These are foundational deformation/period-map/Torelli references. They are relevant to the toric hypersurface branch but do not prove the Q6 S6 metro or an Adiprasito–Giesler ring comparison.

## 4. Q6-specific transfer checklist

Before promoting any bridge from one package to another, require:

1. **Objects:** exact source and target (simplicial face ring, Artinian reduction, socle quotient, matroid Chow ring, interior Jacobian module, primitive cohomology).
2. **Map:** explicit formula on generators/bases, coefficient field and grading.
3. **Algebra:** product compatibility if a ring map is claimed; otherwise state clearly that the map is only linear/module-level.
4. **Lefschetz:** identify the source and target Lefschetz classes and prove they correspond.
5. **Pairing/socle:** prove degree/polarization compatibility and identify kernels/cokernels.
6. **Hypotheses:** verify smoothness, projectivity, ampleness, nondegeneracy, simpliciality, homology-manifold and genericity assumptions as applicable.
7. **Exactness:** provide rational/exact matrices and reproducible rank/determinant certificates where finite computations are claimed.
8. **Scope:** state whether the result concerns M3 (d=4,k=2) or S6 (d=7,k=3); never transfer M3 H0 evidence to S6 H1.

## 5. Q6 status ledger (as of 2026-12-10)

| Claim | Status | What the literature supplies | What Q6 still needs |
|---|---|---|---|
| AHK matroid Chow ring HL/HR | ESTABLISHED in its own object | Published AHK theorem | No transfer to B^3(S6) without a map |
| Toric primitive Hodge/Jacobian relation | ESTABLISHED under toric hypotheses | Batyrev–Cox; Giesler dissertation | Verify exact Q6 hypersurface hypotheses and explicit representatives |
| Giesler Kodaira–Spencer kernel | ESTABLISHED under stated polytope hypotheses | Giesler 2022, Theorem 6.1 | Check hypotheses for the exact Q6 polytope |
| Face-ring CM/socle tools | ESTABLISHED under their hypotheses | Reisner; Hochster; Novik–Swartz | Apply to the exact S6 object and quotient |
| PL shelling/regular-neighbourhood theory | ESTABLISHED as general theory | Rourke–Sanderson; Pachner | Prove actual Q6 prefix neighbourhood and complement statements |
| Adiprasito S6 railway and (5′),(6′) | OPEN | Adiprasito gives the theorem and hypotheses | Actual railway plus H0/H1 inclusion maps |
| S6 Artinian face-ring structure | PROVED / EXACT_CERTIFICATE | Combinatorial S6 + Vandermonde l.s.o.p. + Novik–Swartz | Explicit quotient bases, multiplication matrices, degree functional and Lefschetz maps remain OPEN |
| AHK/Giesler ↔ Adiprasito comparison | OPEN | No cited source supplies this Q6-specific map | Construct and prove a compatible comparison theorem |

## 6. Immediate research priorities

1. **S6 Artinian algebra computation:** the ambient combinatorial S6 and rational 7×538 Vandermonde l.s.o.p. are now exact certificates. Novik–Swartz proves the resulting Artinian reduction is Gorenstein with Hilbert vector `(1, 531, 6081, 16427, 16427, 6081, 531, 1)`. The degree-two quotient dimension is certified exactly by a modular rank witness, and an explicit 6,081-monomial basis of A_2 is committed. Next construct quotient bases in the remaining degrees, multiplication matrices and the degree functional, then compare the resulting algebra with Adiprasito's B^3(M). Do not assume they are identical.
2. **Batyrev–Cox/Giesler hypothesis audit:** record the precise lattice polytope, nondegeneracy, smooth ample toric closure and grading conventions; distinguish the 2022 KS theorem from the 2023 mixed-Hodge/Jacobian statement.
3. **AHK–Giesler ring-level gap:** test whether the recorded vector-space/Hodge identifications can be upgraded to a product-compatible map. If not, record a precise obstruction.
4. **S6 railway remains first bottleneck:** local link shellings do not replace the prefix regular-neighbourhood and H0/H1 injection proofs.

## 7. Repository anchors

- Adiprasito theorem bridge: `theorems/Q6_ADIPRASITO_GIESLER_KODAIRA_THEOREM_BRIDGE.md`
- AHK permutohedral theorem: `theorems/Q6_FULL_HODGE12_AHK_PERMUTOHEDRAL_THEOREM.md`
- AHK–Giesler integration branch / PR #1228: https://github.com/fabianleonaressi95/theorem/pull/1228
- Adiprasito bridge PR #1248: https://github.com/fabianleonaressi95/theorem/pull/1248
- Issue #1230 (H1–H4 diagnostic programme): https://github.com/fabianleonaressi95/theorem/issues/1230

**No status is promoted by this bibliography.** In particular, the S6 railway, the two H0/H1 inclusions, the S6 Artinian/socle algebra, the S6 Lefschetz map, and all AHK/Giesler-to-Adiprasito comparison maps remain OPEN until their own hypotheses and certificates are supplied.
