# Adiprasito's g-theorem and the Q6 transfer audit

**Date:** 2026-12-09  
**Scope:** source audit of the proof of McMullen's g-conjecture, the exact hypotheses of Adiprasito's Theorem 9.2, and the status of the Q6 application.  
**Epistemic rule:** literature theorems, exact finite certificates, conditional transfers, and open proof obligations are kept distinct.

## 1. Primary literature: what actually proves the g-conjecture?

### A. Adiprasito (2018/2019): the general proof

Karim Adiprasito, *Combinatorial Lefschetz Theorems Beyond Positivity*, arXiv:1812.10454, first submitted 26 December 2018; the paper text is dated 1 July 2019.

- arXiv: https://arxiv.org/abs/1812.10454
- PDF: https://arxiv.org/pdf/1812.10454

The abstract states that the paper fully characterizes the possible face numbers of simplicial rational homology spheres, resolving McMullen's g-conjecture. The proof's central chain is:

1. biased Poincaré duality for generic Artinian reductions;
2. Hall–Laman non-degeneracy on squarefree monomial ideals and their annihilators;
3. a perturbation lemma for generic linear combinations of maps;
4. railway / octavian railway constructions to globalize the local argument;
5. the generic Lefschetz theorem, from which the g-vector constraints follow.

The paper explicitly says that the Hall–Laman relations are proved first and the Lefschetz theorem is obtained afterwards. See §§1.2, 1.3, 1.5, 5–8 and the final extension in §9.

### B. Papadakis–Petrotou (2020): an independent characteristic-two route

Stavros Argyrios Papadakis and Vasiliki Petrotou, *The characteristic 2 anisotropicity of simplicial spheres*, arXiv:2012.09815.

- arXiv: https://arxiv.org/abs/2012.09815
- PDF: https://arxiv.org/pdf/2012.09815

They prove generic anisotropy of every simplicial sphere over every field of characteristic 2: in a generic Artinian reduction, every nonzero homogeneous element in the stated degree range has nonzero square. Their §9 shows how anisotropy implies the Lefschetz properties; this yields a second proof of the g-conjecture. They explicitly leave generic anisotropy in dimensions at least 2 over characteristic different from 2 open in that paper. This is not a characteristic-zero replacement for Adiprasito's theorem.

### C. Adiprasito–Papadakis–Petrotou (2021): pseudomanifolds and cycles, any characteristic

Karim Adiprasito, Stavros Argyrios Papadakis and Vasiliki Petrotou, *Anisotropy, Biased Pairings, and the Lefschetz Property for Pseudomanifolds and Cycles*, arXiv:2101.07245.

- arXiv: https://arxiv.org/abs/2101.07245

This is an important bridge paper. It proves Hard Lefschetz for orientable connected pseudomanifolds and cycles in any characteristic, for an appropriate Artinian reduction, using the Gorensteinification / fundamental-class quotient and biased pairings. It also proves characteristic-two anisotropy for cycles. Its general pseudomanifold theorem is more relevant to possible Q6-derived cycle objects than the sphere-only characteristic-two paper, but it still requires an actual pseudomanifold/cycle and the specified algebraic hypotheses.

### D. Karu–Xiao (2023): further anisotropy results

Kalle Karu and Elizabeth Xiao, *On the anisotropy theorem of Papadakis and Petrotou*, Algebraic Combinatorics 6 (2023), no. 5, 1313–1330, DOI 10.5802/alco.298.

- Journal: https://www.numdam.org/articles/10.5802/alco.298/
- arXiv: https://arxiv.org/abs/2204.07758

They give an explicit description of the quadratic form, prove a conjecture of Papadakis–Petrotou, recover the characteristic-two anisotropy results for homology spheres and pseudomanifolds, and obtain anisotropy over Q for certain homology spheres by specialization. Do not overstate this as a proof of rational anisotropy for every simplicial sphere.

### E. A paper that must not be used as an established source

Adiprasito–Steinmeyer, *The Hard Lefschetz Theorem for PL spheres*, arXiv:1906.00737, is marked **withdrawn** (version 6 withdrawn 4 August 2019). Its abstract describes a Pachner-move simplification for PL spheres, but the withdrawn version must not be cited as an established independent proof. The valid primary proof remains Adiprasito's 1812.10454.

## 2. Exact content of Adiprasito's Theorem 9.2

In arXiv:1812.10454, §3.7 defines “manifold” in the paper's convention as closed, connected, orientable over Q, and combinatorial / PL. Theorem 9.2 then concerns a triangulated rational (d−1)-manifold M and its associated graded face ring.

It asserts that there are open dense sets of admissible Artinian/socle reductions and degree-one elements such that, for every k ≤ d/2, the generic Lefschetz map is an isomorphism:

\[
\ell^{d-2k}: B^k(M)\longrightarrow B^{d-k}(M),
\]

where the manifold algebra is understood with the relevant interior-socle quotient. For combinatorial M, the theorem also gives the stated biased Poincaré non-degeneracy on squarefree monomial ideals. The proof is not a one-line appeal to Hard Lefschetz: §9.3 modifies the railway conditions to the ambient manifold, and §9.4 reduces the proof to the corresponding biased Poincaré statement. In particular, the ambient homology injections (5′) and (6′) are explicit obligations.

Lemma 9.3 is the suspension / interior-socle reduction step. It identifies the Hall–Laman conditions in the suspension quotient with those for the relevant class in the original object. This is why an arbitrary pairing calculation on a small subcomplex is not, by itself, a proof of Theorem 9.2.

## 3. What Q6 is, and the topological obstruction to direct application

The repository's Q6 is the full cubical 6-cube, equivalently the Cartesian product of two 3-cube graphs with its standard cubical cells:

\[
Q_6=[0,1]^6,\qquad
(f_0,\ldots,f_6)=(64,192,240,160,60,12,1).
\]

The 64/192/240 data are only its 2-skeleton. The full cube is a PL 6-ball, not a closed 6-manifold. Its transverse cubical links are balls (for a k-face, a simplex of dimension 5−k), not the spherical links of a closed manifold. Therefore **Theorem 9.2 does not apply directly to the single Q6 cube or to its 2-skeleton**.

The repository has already constructed the topological double of the cube by gluing two copies along the entire boundary. This is a PL 6-sphere. For this doubled object, the ambient manifold dimension is 6, so the theorem parameter is d=7. The generic Lefschetz maps are therefore

\[
\ell^7:B^0\to B^7,\quad
\ell^5:B^1\to B^6,\quad
\ell^3:B^2\to B^5,\quad
\ell:B^3\to B^4.
\]

This is a legitimate topological domain for the theorem once the chosen simplicial triangulation and its face ring are fixed. It is not automatically the original cube's cubical cochain complex, nor does full-boundary doubling establish the proposed PSU throat gluing.

## 4. Existing exact Q6-derived certificates and their scope

The merged repository dossier research/Q6_CUBICAL_LINKS_DOUBLE_LEFSCHETZ_2026-12-08.md records:

- exhaustive enumeration of all 729 faces of the cube;
- exact cubical links and the PL-ball / topological-double distinction;
- mod-two cellular homology of the doubled simplex links;
- barycentric sphere models K_d = Susp(sd(∂Δ^d));
- exact rational Artinian Hard Lefschetz ranks for the **actual barycentric face rings** in dimensions d=0,1,2,3;
- an auxiliary cross-polytope toric sphere model with exact Hard Lefschetz and Hodge–Riemann certificates in dimensions 0 through 5.

The limits are equally important:

1. For the actual barycentric face rings, dimensions d=4,5 are not yet certified.
2. Primitive Hodge–Riemann signatures for those actual barycentric rings are not certified; the auxiliary cross-polytope HR certificate cannot be transferred automatically.
3. A deterministic rational Lefschetz witness is not a proof of the open-dense genericity statement by itself.
4. The local link calculations do not yet assemble into the complete global railway / métro proof for the chosen Q6 double.
5. The ambient homology injections corresponding to (5′) and (6′) must be verified for every required initial segment in the actual ambient manifold.

The prior C4 calculation is a useful exact control, not a Q6 proof: the degree-three pairing matrix B_K is 9×14 of rank 9 with a five-dimensional kernel; the recorded Artinian dimensions are dim A¹=9, dim A²=15, dim A³=1, and the selected Lefschetz determinant is −92/8775 ≠ 0. These facts certify that particular C4 algebra and pairing. They do not prove the Q6 manifold theorem or remove the Q6 railway obligations.

The conflict-resolved Q6/Adiprasito envelope PR #1147 was merged, but its own description correctly states that the full Q6 application of Theorem 9.2 remains open. Its railway, envelope and C4 certificates should be treated as partial infrastructure, not as completion of the theorem.

## 5. The five kernel vectors: what they do and do not establish

For the C4 matrix B_K, the five explicit rational kernel vectors span ker(B_K), since B_K has 14 columns and rank 9. The reported intersection dimension 5 with the radical calculation is consistent with that kernel certificate. The generic C4 Lefschetz determinant is nonzero.

The correct next algebraic task is to place this kernel inside the precise quotient and pairing used by the relevant theorem:

1. identify whether B_K is a presentation matrix for a squarefree monomial ideal, its annihilator, or a restricted biased pairing;
2. identify the map from the C4 algebra to the Q6/doubled-cube algebra (inclusion, link pullback, suspension, or quotient);
3. prove the map preserves the relevant grading, socle quotient, and pairing;
4. determine whether the five-dimensional kernel is intrinsic, is killed by the interior-socle quotient, or is an artifact of the chosen presentation;
5. only then test the Hall–Laman non-degeneracy condition.

No conclusion that the five vectors are “removed” or “obstructive” is licensed before this map is defined and checked. A kernel of one presentation matrix is not automatically the radical of the global Poincaré pairing.

## 6. Transfer matrix: current status

| Requirement | Evidence in repository / literature | Status |
|---|---|---|
| Original g-conjecture for simplicial rational homology spheres | Adiprasito 1812.10454 | Theorem in source |
| Independent characteristic-two sphere proof | Papadakis–Petrotou 2012.09815 | Theorem in source; characteristic 2 only |
| Pseudomanifold HL in any characteristic | Adiprasito–Papadakis–Petrotou 2101.07245 | Theorem in source; hypotheses must match |
| Theorem 9.2 for closed rational PL manifolds | Adiprasito 1812.10454 §9 | Theorem in source |
| Single Q6 cube is eligible for Theorem 9.2 | It is a 6-ball | No |
| Double of Q6 is a closed PL 6-sphere | Exact topological-double construction | Yes, topologically |
| Actual chosen triangulation and global face ring | Must use the declared barycentric / simplicial model, not an auxiliary replacement | Partially specified |
| Local actual-barycentric HL, dimensions 0–3 | Exact rational ranks in repository | Certified finite cases |
| Local actual-barycentric HL, dimensions 4–5 | Not yet certified | Open |
| Actual-barycentric Hodge–Riemann signatures | Not supplied by auxiliary cross-polytope model | Open |
| Global genericity and full Hall–Laman package | Requires proof, not a single rational witness | Open |
| Railway / métro conditions (5′), (6′) in the double | Must be checked for all initial segments | Open |
| Transfer of C4 kernel and determinant to Q6 | No established algebra map/pairing compatibility yet | Open |
| PSU throat interpretation | Full-boundary double is not the l=0 throat gluing | Open |

## 7. Concrete proof plan (no status inflation)

**Step 1 — Freeze the target object.** Declare whether the target is (a) the cubical 6-ball, (b) its full-boundary double S^6, or (c) a separately defined PSU gluing. Theorem 9.2 is applicable to (b), not (a) as a closed manifold.

**Step 2 — Freeze the simplicial model.** Use one explicit triangulation of the double (e.g. the barycentric subdivision of the doubled cubical face poset), with exact vertex/facet lists and orientation. Do not replace its face ring by a PL-equivalent cross-polytope ring without an explicit algebraic transfer theorem.

**Step 3 — Construct the face ring and socle quotient.** Give the Stanley–Reisner ideal, l.s.o.p., graded dimensions, interior-socle ideal and quotient B*. Prove the relevant Poincaré duality algebra statement exactly.

**Step 4 — Finish the actual local tests.** Extend the barycentric Artinian computations to dimensions 4 and 5, and compute primitive subspaces and exact rational Hodge–Riemann Gram signatures. Keep genericity separate from a single witness.

**Step 5 — Complete the railway proof.** For the selected Q6 double, give the hereditary octavian railway/métro and verify the ambient homology injections (5′) and (6′) for every initial segment. The existing Gray railway is only a certificate for the conditions it explicitly checks.

**Step 6 — Transfer the C4 certificate correctly.** Define the algebra map and pairing map first; then compute the image of the five kernel vectors in the Q6 quotient. If no such compatible map exists, record the C4 result as a control example only.

**Step 7 — Prove the generic statement.** Establish the open-dense set of reductions and Lefschetz elements by the perturbation / biased-pairing argument. Exact determinants at selected rational points are witnesses, not the proof of density or the complete Hall–Laman conditions.

## 8. Verdict

The g-conjecture for simplicial rational homology spheres is proved by Adiprasito's 2018/2019 paper. Theorem 9.2 is a separate generic Hard Lefschetz theorem for closed rational triangulated manifolds, using the interior-socle quotient and railway/métro argument.

For Q6, the correct bridge is the **topological double S^6 plus a fixed simplicial triangulation and its actual face ring**. The repository has substantial exact local and C4 infrastructure, but the full global Q6 application remains **OPEN** until the actual barycentric higher-dimensional HR tests, genericity argument, and (5′)/(6′) ambient homology injections are supplied. No claim of a completed Q6 proof is made here.
