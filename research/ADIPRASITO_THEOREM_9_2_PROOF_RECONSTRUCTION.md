# Adiprasito Theorem 9.2 — proof reconstruction and obligation ledger

**Primary source:** K. Adiprasito, *Combinatorial Lefschetz Theorems Beyond Positivity*, v4 (2 July 2019), §§3, 5–9; especially Theorem 9.2, §§9.3–9.4, Lemma 9.3, Lemma 7.5, Theorem 7.3, and the inductive argument in §8.

**Status:** source-checked proof reconstruction. This document does **not** claim a new proof independent of Adiprasito. It expands the reductions that are compressed in §9.4, records the exact dependency chain, and marks the points that still require a line-by-line derivation before this repository can claim an independently checked proof.

## 1. Exact target and quantifiers

Let \(M\) be a triangulated rational \((d-1)\)-manifold and \(\mathbb R[M]\) its face ring. Let \(\mathcal R\) denote the admissible Artinian/socle reductions used in the paper, and let \(\mathcal B^*(M)\) denote the quotient of the Artinian reduction by the interior socle.

The Lefschetz assertion is:

- there is an open dense subset \(\mathcal R^\circ\subseteq\mathcal R\);
- for every \(\mathcal A(M)\in\mathcal R^\circ\), there is an open dense subset \(\mathcal L_{\mathcal A}\subseteq\mathcal A^1(M)\);
- for every \(k\le d/2\) and every \(\ell\in\mathcal L_{\mathcal A}\), multiplication induces an isomorphism
  \[
  \ell^{d-2k}:\mathcal B^k(M)\longrightarrow\mathcal B^{d-k}(M).
  \]

The second assertion is distinct. The biased Poincaré non-degeneracy on squarefree monomial ideals is asserted under the source's additional qualification: \(\Sigma\) combinatorial, or \(k<d/2\). Do not silently remove that qualification, and do not replace the \(\mathcal B\)-groups in the Lefschetz map by \(\mathcal A\)-groups.

The phrase “open dense” is part of the theorem, not a numerical genericity heuristic. The proof must exhibit non-vanishing conditions in the relevant parameter spaces and establish that the admissible parameter locus is the one being used.

## 2. Logical architecture of the proof

The source's proof architecture is:

1. **Face-ring/socle algebra (§3).** Identify the interior socle with the appropriate manifold homology contribution and define the quotient \(\mathcal B^*(M)\). The Ishida and partition complexes relate the face-ring algebra to simplicial homology.
2. **Biased pairing and its characterization (§5).** Replace signature/positivity by non-degeneracy on squarefree monomial ideals. Theorem 5.15 translates the required biased pairing into an ambient Lefschetz condition for a suitable hypersurface/envelope.
3. **Perturbation (§6).** The critical perturbation argument constructs a full Lefschetz element by adding vertex variables successively. At each step the transversal-prime condition is the condition that permits a generic perturbation without losing the required rank.
4. **Railways (§7).** A railway supplies a hypersurface envelope with an order on its tabula. Theorem 7.3 converts the railway's algebraic conditions into biased Poincaré duality for the target ideal.
5. **Induction on links and métros (§8).** The hereditary/octavian properties reduce each new vertex step to lower-dimensional links. The inductive hypotheses are used to establish the transversal-prime properties and the two hypotheses of Theorem 7.3.
6. **Manifold adaptation (§§9.2–9.4).** Replace the sphere's acyclicity conditions by injections into the ambient manifold, and quotient by the interior socle. Suspension plus Lemma 9.3 reduces the general degree to the middle pairing; radial projection transports the railway conditions back to \(M\).

This list is a dependency graph, not a substitute for proving its arrows. In particular, the phrase “the remainder proceeds as before” in §9.4 refers to the substantive §7–8 argument.

## 3. Manifold railway: the exact replacement

For a railway in a triangulated rational \((d-1)\)-manifold \(M\), retain Conditions (1)–(4) from §7.1 and replace the last two acyclicity conditions by:

- (5′) for every initial segment \(W'\), the map \(N_{W'}U\to M\) induces injections in rational homology through degree \(k-2\);
- (6′) the complementary manifold piece, mapped into \(M\), induces injections in rational homology through degree \(k-2\).

A codimension-zero métro is a railway satisfying (1)–(3), (5′), and (6′). In particular, Condition (4) is retained for a railway but is not included in the stated definition of a métro in §9.3. The paper states that hereditary octavian railways exist in combinatorial \((d-1)\)-manifolds for every subcomplex of dimension at most \(d/2-1\).

The logical role of (5′)–(6′) is ambient: they control the homology terms appearing in the face-ring-to-homology comparison. They are not equivalent to connectedness unless \(k=2\), and cannot be discharged by an \(H_0\)-only check when \(k\ge3\).

## 4. Lemma 9.3: suspension reduction

Write \(\operatorname{susp}^i M\) for the \(i\)-fold suspension, \(n_i\) for the \(i\)-th north pole, and \(\Delta_{i-1}\) for the simplex on the preceding north poles. Assume \(k+i\le d/2\).

Lemma 9.3 identifies two Hall–Laman problems:

\[
\overline{\mathcal K}^{k+1}
  (\operatorname{susp}^i M,\Delta_i*M)
\quad\text{with respect to }x_{n_i},
\]
and
\[
\overline{\mathcal K}^{k}
  (\pi\operatorname{susp}^{i-1}M,\pi\Delta_{i-1}*M)
\quad\text{with respect to }\vartheta.
\]

Here \(\pi\) is projection along the new suspension direction and \(\vartheta\) is the corresponding height class. The bars and the \(\mathcal K\)-notation are those defined in §§3 and 5 of the source; they must be retained, not replaced by ordinary cohomology groups.

### 4.1. Interior-socle decomposition

The source defines
\[
\mathcal B^*(\operatorname{susp}^iM)
=\mathcal A^*(\operatorname{susp}^iM)/
  (\operatorname{Soc}^{\circ})^*(\operatorname{susp}^iM),
\]
where the interior socle ideal is generated by socle elements in degrees strictly below the top degree \(d+i\).

The key input recalled in §9.4 is
\[
(H^{k-1})^{(d)}_{(k)}(M)\cong
(\operatorname{Soc}^{\circ})^k(M).
\]
With suspension vertices chosen colinearly, projection from the suspension point gives the two direct-sum splittings
\[
\mathcal A^k(\operatorname{susp}\Delta,
 \partial\operatorname{susp}\Delta)
\cong
\mathcal A^k(\Delta,\partial\Delta)
\oplus
\mathcal A^k(\operatorname{st}^{\circ}_{n}
 \operatorname{susp}\Delta,
 \operatorname{st}^{\circ}_{n}
 \partial\operatorname{susp}\Delta),
\]
and
\[
\mathcal A^k(\operatorname{susp}\Delta)
\cong
\mathcal A^k(\Delta)
\oplus
\mathcal A^k(\operatorname{st}^{\circ}_{n}
 \operatorname{susp}\Delta).
\]

These splittings commute with the decomposition into socles. Consequently the interior socle satisfies the graded decomposition
\[
(\operatorname{Soc}^{\circ})^*(\operatorname{susp}^iM)
\cong
(\operatorname{Soc}^{\circ})^*(\operatorname{susp}^{i-1}M)
\oplus
x_{n_i}(\operatorname{Soc}^{\circ})^*(\operatorname{susp}^{i-1}M).
\]

This is the essential correction needed for manifolds: the suspension argument must be performed after tracking the interior socle, not merely on the unreduced face ring.

### 4.2. Pairing and Lefschetz-map comparison

For one suspension, the model calculation is Lemma 7.5. After choosing coordinates so that
\(\vartheta=x_n-x_s\), the relevant diagram has top map
\[
\mathcal A^k(\pi\Sigma)
\xrightarrow{\ \vartheta^{d-2k}\ }
\mathcal A^{d-k}(\pi\Sigma)
\]
and bottom map
\[
\mathcal A^{k+1}(\operatorname{susp}\Sigma,s*\Sigma)
\xrightarrow{\ x_n^{d-2k-1}\ }
\mathcal A^{d-k}(n*\Sigma).
\]
The left vertical map is the composition of cone maps
\[
\mathcal A^k(\pi\Sigma)
\cong\mathcal A^k(n*\Sigma)
\xrightarrow{-x_n}
\mathcal A^{k+1}(\operatorname{susp}\Sigma,s*\Sigma),
\]
and the right vertical map is the cone isomorphism. The diagram commutes by the relation \(x_n-x_s=\vartheta\) in the chosen linear system. Thus the two multiplication maps are conjugate by isomorphisms. Restricting this diagram to the relevant ideals and their Poincaré-dual subspaces gives the corresponding Hall–Laman equivalence.

For Lemma 9.3 the same comparison is repeated with the interior-socle decomposition in §4.1 inserted at each suspension stage. The source's final sentence “the lemma follows as before” is precisely this iteration.

### 4.3. Quotient consequence of the socle splitting

Set
\\[
A_i=\\mathcal A^*(\\operatorname{susp}^iM),\\qquad
S_i=(\\operatorname{Soc}^{\\circ})^*(\\operatorname{susp}^iM).
\\]
The source gives compatible direct-sum decompositions
\\[
A_i=A_{i-1}\\oplus x_{n_i}A_{i-1},\\qquad
S_i=S_{i-1}\\oplus x_{n_i}S_{i-1}.
\\]
It follows, as a purely linear-algebraic quotient identity, that
\\[
A_i/S_i\\cong
(A_{i-1}/S_{i-1})\\oplus x_{n_i}(A_{i-1}/S_{i-1}).
\\]
The isomorphism sends the class of (a+x_{n_i}b) to (([a],[b])). It is well-defined by the displayed decomposition of (S_i); its kernel is exactly (S_i), and it is surjective by choosing representatives in each summand. Thus the interior-socle quotient respects the suspension splitting at the level of graded vector spaces.

**Boundary of this deduction:** this identity does not by itself prove that the cone maps in Lemma 7.5 induce isomorphisms on the particular barred Hall–Laman subspaces. One must still identify those subspaces inside the two summands and check that each vertical cone map preserves the corresponding intersection with the interior socle.

### 4.4. The induced left cone map, and the remaining right-map test

The one-suspension diagram of Lemma 7.5 has left vertical map
\\[
\\phi_i=x_{n_i}\\circ c_i:
A_{i-1}^r\\longrightarrow
A_i^{r+1}(\\operatorname{susp}^iM,s_i*\\operatorname{susp}^{i-1}M),
\\]
where (c_i) is the cone-I identification with the north-pole star. The degree (r) is the degree in the relevant instance of Lemma 7.5; it is not being identified here with the target degree of Theorem 9.2.

The socle splitting from §9.4 gives a quotient statement for the multiplication part. Under the natural face-ring identification on the first suspension summand, the cone-I map identifies its socle subspace with the corresponding socle subspace in the north-pole star. Thus
\\[
\\phi_i(S_{i-1})=x_{n_i}S_{i-1}
= S_i\\cap x_{n_i}A_{i-1}.
\\]
Since the suspension splitting is direct, the induced map
\\[
A_{i-1}/S_{i-1}
\\longrightarrow A_i/S_i,qquad
[a]\\longmapsto[x_{n_i}c_i(a)]
\\]
is injective and has image exactly the (x_{n_i})-summand of the quotient. It is an isomorphism onto that summand, not onto the entire quotient (A_i/S_i). This is the precise quotient statement for the left vertical arrow.

**Right vertical arrow — exact missing check.** The other vertical arrow in Lemma 7.5 is cone lemma I,
\\[
A^{r}(\\operatorname{lk}_{n_i}X)
\\xrightarrow{\\sim}
A^{r}(\\operatorname{st}_{n_i}X).
\\]
To obtain the barred diagram, one must prove that this link-to-star isomorphism carries the relevant interior-socle subspace of the link module onto the intersection of the interior socle of the suspension module with the star summand. The global splitting in §9.4 says that the suspension splitting commutes with the decomposition into socles, but the paper does not spell out this particular relative link/star identification. It remains a naturality lemma to establish, not a consequence of dimension equality.

Once that identification is proved, the quotient diagram follows formally: if an isomorphism (f:V\\to W) satisfies (f(S_V)=S_W), then ([v]\\mapsto[f(v)]) is a well-defined isomorphism (V/S_V\\to W/S_W). Commutativity survives quotienting when every arrow preserves the indicated socle subspace.

**Status:** left vertical arrow — proved on the suspension summand under the natural cone identification; right vertical arrow — OPEN pending the relative link/star socle-naturality lemma. The Hall–Laman restriction additionally requires checking that the ideal and its Poincaré-dual subspace descend to the corresponding quotient subspaces.

**Proof obligation still OPEN:** write the commutative diagram on the barred \\overline{\\mathcal K}-spaces and verify that both vertical cone maps descend to isomorphisms after quotienting. The source's two direct-sum decompositions prove the quotient identity above, but do not, without this subspace check, complete the barred diagram.
## 5. How the suspension reduction is used for non-middle degrees

There is a distinction between the sphere reduction in §9.1 and the manifold iteration in Lemma 9.3. In §9.1 Adiprasito explicitly chooses
\\[
i=d-2q
\\]
to reduce the map from degree (q) to degree (d-q) to a middle-degree biased-pairing problem on the ((d-q-1))-skeleton of \\(\\partial\\Delta_i*\\Sigma\\) inside \\(\\operatorname{susp}^i\\Sigma\\). This is a source-stated formula for the sphere argument.

For manifolds, Lemma 9.3 is stated with its own local index (k) and hypothesis
\\[
k+i\\le d/2,
\\]
and compares degree (k+1) on the (i)-fold suspension with degree (k) after projection to the previous suspension. Therefore the original target degree (q), the lemma's local index (k), and the suspension stage (i) must not be conflated. Substituting (i=d-2q) directly into the local inequality is not justified: the lemma is applied iteratively with shifted degree and ambient dimension.

The proof expansion must provide an explicit induction table with, at stage (r), the ambient dimension, original target degree (q), local Lemma-9.3 index (k_r), relevant \\(\\Delta_r\\), Lefschetz/height power, and the condition (k_r+r\\le d/2). The sphere formula (i=d-2q) is an endpoint check; the manifold index table remains OPEN until every iteration is matched to the source's conventions.
For the geometric half, §9.4 modifies the railway in a subdivision of (operatorname{susp}^iM): it is a singular hypersurface with boundary that is a rational manifold away from the suspension points. The radial projection
\[
\psi:\operatorname{susp}^iM\setminus\{\text{suspension points}\}\to M
\]
is used in (5′)–(6′). The proof must verify that the railway pieces avoid the singular points where required and that the composites with \(\psi\) induce precisely the ambient homology injections. The source states that the remainder proceeds as in §§7–8; this compatibility check is not omitted from the proof obligation.

## 6. The inductive engine that “as before” invokes

The following implications are the non-optional core of the cited earlier proof.

1. **Railway existence:** Proposition 7.1 supplies a hereditary octavian railway with prescribed tabula, subject to its stated dimensional and inductive hypotheses.
2. **Algebraic transfer:** Theorem 7.3 says that if (a) the projected height map gives the specified isomorphism from the ambient \(\mathcal B_k\)-space to the relative \(\mathcal A_{k-1}\)-space and (b) the map from the doubled railway algebra onto the indicated homology/stress space is surjective, then biased Poincaré duality holds for the target ideal. Conversely, under (a), biased duality implies (b).
3. **Link induction:** §8 proves the two hypotheses of Theorem 7.3 by induction over the railway order. The induction uses biased Poincaré duality in lower-dimensional links, the middle Lefschetz isomorphism there, the hereditary/octavian link conditions, and the transversal-prime property.
4. **Transversal-prime step:** Lemmas 8.2–8.4 identify the relevant orthogonal complements and approximate the kernels by stress subspaces; the biased pairing in lower dimension supplies the needed non-degeneracy.
5. **Homology comparison:** §§8.3–8.4 identify the algebraic quotient with the relevant simplicial homology/stress quotient. This is where the injection/surjection hypotheses on the railway pieces are used; a dimension count alone is insufficient.
6. **Perturbation:** Theorem 6.3 and the perturbation machinery of §6 turn the biased-pairing/transversal-prime statements into the generic Lefschetz element. The open-dense conclusion follows from the non-vanishing of the relevant determinant/rank conditions in the admissible parameter spaces.

This is the proof chain to expand, not six independent assumptions that may be asserted without proof. In particular, §8.1 explicitly lists lower-dimensional biased duality, lower-dimensional middle Lefschetz, and transversal-prime properties for sufficiently fine métros as inductive inputs. Their derivation must be included when presenting a self-contained proof.

## 7. Application ledger for Q6 — do not conflate carriers

Two repository targets remain distinct:

- **Track A:** the genus-129 3-manifold double, with \(d=4\), core dimension \(1\), railway parameter \(k=2\), and ambient homology injections only through \(H_0\).
- **Track B:** the 6-sphere double with the cubical 2-skeleton, with \(d=7\), core dimension \(2\), railway parameter \(k=3\), and ambient injections through \(H_1\).

Track A cannot certify Track B. A cubical CW chain computation cannot replace the simplicial face ring of the same triangulation used for the railway. Neither a toric Chow ring nor the Hesse/Fermat Jacobian ring is the \(\mathcal B^*(M)\) in Theorem 9.2 without a separately proved graded comparison map.

## 8. Exact status

| Item | Status | Reason |
|---|---|---|
| Statement and quantifiers of Theorem 9.2 | SOURCE-VERIFIED | Transcribed from v4, §9.2. |
| Manifold railway replacement (5′)–(6′) | SOURCE-VERIFIED | Transcribed from §9.3; scope distinguished from métro definition. |
| Suspension splitting and interior-socle recursion | SOURCE-VERIFIED | Displayed explicitly in §9.4. |
| One-suspension cone comparison | SOURCE-VERIFIED | Lemma 7.5 gives the commutative multiplication-map comparison. |
| Full barred quotient diagram for Lemma 9.3 | OPEN | Must verify induced cone maps remain isomorphisms after quotient by the interior socle. |
| Radial railway compatibility at suspension singularities | OPEN | §9.4 states the modification; complete geometric verification remains to be written. |
| Full expansion of §8 induction in the manifold setting | OPEN | Requires all link, transversal-prime, homology-comparison and perturbation steps with exact hypotheses. |
| Independent proof of Theorem 9.2 in this repository | OPEN | No claim of completion until all preceding obligations are discharged. |

## 9. Primary source locations

- Adiprasito v4, Theorem 9.2 and §§9.3–9.4: pp. 80–82.
- Lemma 9.3 and the interior-socle suspension decomposition: §9.4, pp. 81–82.
- One-suspension cone comparison: Lemma 7.5, p. 63.
- Railway-to-biased-duality transfer: Theorem 7.3, p. 62.
- Inductive railway/link argument: §§8.1–8.4, pp. 64–76.
- Perturbation engine: §6, pp. 47–55.
- Source PDF: https://webusers.imj-prg.fr/~karim.adiprasito/bpa.pdf

**Conclusion:** the suspension reduction and the dependency chain are now recorded with their exact scope. Theorem 9.2 is not marked proved by this document. The next mathematical task is to complete the quotient-level commutative diagram in Lemma 9.3, then expand the §8 inductive transfer with every lower-dimensional hypothesis discharged.


## 10. Correspondence with Karim Adiprasito — constraints on the Q6 interpretation

**Email source:** Karim Adiprasito, reply dated 10 December 2026, subject “Re: Combinatorial Hodge theory and discrete cohomology of the Q6 complex”. These are comments on the Q6 note and its possible Lefschetz interpretation; they are not an endorsement or a proof of Theorem 9.2.

Adiprasito's mathematical comments, recorded without strengthening their scope:

1. **Topology of Q6.** He confirms the cellular computations and identifies Q6 as the 2-skeleton of the 6-cube. It is simply connected, has free (H_2) of rank 111, and is homotopy equivalent to a wedge of 111 two-spheres; there is no torsion.
2. **Hodge decomposition.** It holds for every finite cochain complex equipped with positive-definite inner products. No simpliciality, regularity, or shellability assumption is needed for that finite-dimensional Hodge decomposition.
3. **Metric/product Laplacians.** With product inner products, the degree-0 and degree-1 Laplacians agree with those of the full product (T\times T) and split as tensor sums. The degree-2 Laplacian does not agree, because the 2-skeleton omits the contribution of the 3-cells.
4. **Lefschetz scope.** Ordinary cohomology of the truncated Q6 complex has no Poincaré duality ((b_0=1), (b_2=111)); therefore hard Lefschetz should not be expected on that ordinary cohomology. Lefschetz may instead apply to intersection cohomology, or linkwise to links of faces.
5. **Invitation.** If we formulate a precise Lefschetz question in one of those settings, Adiprasito is willing to look at it.

### Consequences for this proof reconstruction

- Do not use the cubical 2-skeleton Q6 itself as though it were the triangulated rational manifold (M) in Theorem 9.2. The theorem's face-ring, manifold, and interior-socle hypotheses must be verified for an actual simplicial manifold carrier.
- The email supports applying combinatorial Hodge theory linkwise; it does **not** assert that Theorem 9.2 automatically applies to Q6, nor that ordinary Q6 cohomology has a hard Lefschetz structure.
- Any proposed Q6 Lefschetz statement must specify its carrier (intersection cohomology or individual face links), coefficient field, grading, pairing, and multiplication operator. It must then prove the comparison maps; analogy is not a transfer theorem.
- Keep the degree-2 Laplacian separate from the full product tensor-sum formula. The missing 3-cell term is structural, not a numerical discrepancy.
- These email comments do not close the open Lemma 9.3 quotient diagram, the radial railway conditions, or the §8 induction. They constrain the eventual application and prevent an invalid shortcut from Q6 cellular calculations to Theorem 9.2.

**Separate correction in the same email, not part of Theorem 9.2:** Adiprasito also flagged a missing antisymmetry sign in the T217 exterior-algebra stabilizer calculation: (a_j\wedge a_i=-a_i\wedge a_j). With the sign included, ω_all is fixed only by (\pm1) in (B_3\times B_3), giving orbit size 1152; in (B_6), the stabilizer is cyclic of order 12, generated by (a_1\mapsto a_2\mapsto\cdots\mapsto a_6\mapsto -a_1). He noted that the earlier 144 count ignored the sign, and that (144\times32=4608), not 2304. He separately noted that T216 already settles the stated (H^2) equivariant-vanishing question over complex coefficients, (H^*_{G_0}(T^6;V_6)\cong\operatorname{Hom}_{G_0}(V_6,H^*(T^6;\mathbb C))), which vanishes because the representations are self-dual and T216 establishes the absence of (V_6) in that cohomology. This correction is retained as a separate audit constraint and is not used in the proof of Theorem 9.2.


## 11. Refinement of the right-cone socle obligation using §3.7–3.9

The right-cone issue in §4.4 can be sharpened using the source's partition-complex description. This is a genuine reduction of the open obligation, but it does not yet identify the specific cone-I map in Lemma 7.5 with the required chain map.

### 11.1. Two source-level descriptions of the interior socle

For a triangulated rational manifold \(N\), Proposition 3.9 identifies the kernel of the local-star restriction map degree by degree:
\[
0\longrightarrow (H_{k-1})^{\binom d k}(N)
\longrightarrow A^k(N)
\longrightarrow \bigoplus_{v\in N^{(0)}} A^k(\operatorname{st}_vN).
\]
Equivalently, the kernel is the corresponding degree component of \(H^d(P_\bullet(N))\), where \(P_\bullet(N)\) is the partition complex. For a closed manifold, Lemma 3.7 identifies the full socle with \(H^d(P_\bullet(N))\), and the interior socle is its part in degrees at most \(\dim N\).

The proof of Proposition 3.9 is not merely a dimension count: it computes the two filtrations of the double complex \(K^\bullet(\Theta)\otimes Pf_\bullet(N)\). In the \(Pf\)-direction, exactness in positive degree leaves the degree-zero contribution; in the Koszul direction, the star terms are Cohen–Macaulay, so their homology is concentrated in the final component. This gives the stated identification with partition-complex homology.

The source also gives a useful deletion diagram in the proof of Corollary 3.10: the horizontal rows
\[
0\to (H^d)^\circ(P_\bullet(N-v))\to A^*(N-v)\to B^*(N-v)\to0,
\]
\[
0\to (H^d)^\circ(P_\bullet(N))\to A^*(N)\to B^*(N)\to0
\]
are exact by definition, and the left vertical map is an isomorphism by Proposition 3.9. The snake lemma then proves the corresponding exactness for the open star. This is the source's explicit model for socle naturality under deletion/localization.

### 11.2. Algebraic criterion that would close the cone map

Let \(C:A^*(L)\to A^*(S)\) be the graded cone-I isomorphism in the right arrow of the Lemma 7.5 diagram, with \(L=\operatorname{lk}_vX\) and \(S=\operatorname{st}_vX\). If the actual map \(C\) is an isomorphism of graded algebras and carries the positive-degree (irrelevant) ideal \(\mathfrak m_L\) onto \(\mathfrak m_S\), then
\[
C(\operatorname{Soc} A^*(L))
=C(0:_{A(L)}\mathfrak m_L)
=0:_{A(S)}\mathfrak m_S
=\operatorname{Soc} A^*(S).
\]
Because \(C\) is graded, it also preserves the truncation to degrees strictly below the relevant top degree. Under these two hypotheses, it preserves the interior-socle subspace and therefore descends to the quotient. This implication is a complete elementary proof; no rank comparison is needed.

**What must be checked in the source construction:** Lemma 3.2 states the degreewise cone-I isomorphism \(A^k(\operatorname{lk}_vX)\cong A^k(\operatorname{st}_vX)\), but the statement as printed does not itself spell out, in the notation of Lemma 7.5, that the chosen vertical arrow is multiplicative and identifies the irrelevant ideals. We must verify this from the defining face-ring/linear-system maps, rather than silently promote a graded vector-space isomorphism to a ring isomorphism.

### 11.3. Partition-complex criterion, if multiplicativity is unavailable

A second sufficient route is to construct a map of partition complexes
\[
P_\bullet(L)\longrightarrow P_\bullet(S)
\]
compatible with the Koszul double complexes and with the vertex-star restriction maps. If it induces an isomorphism on the degree-\(d\) homology summand corresponding to the interior socle, then the cone-I map carries the socle onto the star-side socle. Proposition 3.9 supplies the identification of the relevant kernel with partition-complex homology; its proof supplies the double-complex comparison needed to make this naturality argument precise.

The required diagram is:
\[
\begin{array}{ccc}
A^r(L)&\xrightarrow{C}&A^r(S)\\
\downarrow&&\downarrow\\
H^d(P_\bullet(L))_r&\xrightarrow{H^d(P(C))}&H^d(P_\bullet(S))_r.
\end{array}
\]
The vertical arrows here mean the socle identifications, not maps defined on all of \(A^r\); the diagram is to be interpreted after restricting to the socle kernels. Its commutativity is exactly the naturality statement that must be established from the double-complex construction.

### 11.4. Precise status after this reduction

- **PROVED (formal algebra):** any graded algebra isomorphism preserving the irrelevant ideal preserves the full socle and its degree truncation, hence descends to the interior-socle quotient.
- **SOURCE-VERIFIED:** Proposition 3.9 identifies the local-star restriction kernel with partition-complex homology; Lemma 3.7 identifies the closed-manifold socle with the top partition-complex homology; Corollary 3.10 exhibits the deletion/localization snake-lemma diagram.
- **OPEN (specific identification):** show that the particular cone-I vertical map used in Lemma 7.5 is an algebra isomorphism preserving the irrelevant ideal, or construct the compatible partition-complex map in §11.3. Until one of these is written down from the defining maps, the barred right vertical arrow is not certified.
- **OPEN (Hall–Laman restriction):** after the quotient map is established, verify separately that the squarefree monomial ideal and its Poincaré-dual subspace are carried to the designated ideal and dual subspace. Socle naturality alone does not prove this ideal-level compatibility.

**Source locations:** Adiprasito, §§3.7–3.9: Proposition 3.9 and its double-complex proof; Lemma 3.7; Corollary 3.10 and its deletion diagram. These are the exact source tools for the remaining naturality check.


## 12. Explicit algebra map for Cone lemma I

The algebraic criterion of §11.2 can be verified directly for the geometric cone-I map. This closes the socle-naturality part of the right vertical arrow, provided the suspension diagram uses the same induced coordinate system (as in Lemma 7.5).

Let \(v\) be a vertex of a proper geometric simplicial complex \(X\subset\mathbb R^d\), and put \(L=\operatorname{lk}_vX\), \(S=\operatorname{st}_vX=v*L\). Choose linear coordinates so that \(v=e_d\). For each vertex \(w\) of \(L\), write
\[
w=\bar w+a_w e_d,\qquad \bar w\in e_d^\perp.
\]
The face ring of the star is
\[
\mathbb R[S]=\mathbb R[L][x_v],
\]
because \(S\) is the simplicial cone over \(L\). Its coordinate linear system of parameters consists of
\[
\theta_j=\sum_{w\in L^{(0)}}(\bar w)_j x_w
\quad(1\le j<d),\qquad
\theta_d=x_v+\sum_{w\in L^{(0)}}a_wx_w.
\]
The last equation has coefficient \(1\) on \(x_v\). Hence quotienting \(\mathbb R[S]\) by \(\theta_d\) eliminates \(x_v\), and the remaining \(d-1\) equations are exactly the coordinate system of parameters of the projected link \(L\subset e_d^\perp\). Therefore
\[
A^*(S)
=\frac{\mathbb R[L][x_v]}{(\theta_1,\ldots,\theta_{d-1},\theta_d)}
\cong
\frac{\mathbb R[L]}{(\theta_1,\ldots,\theta_{d-1})}
=A^*(L).
\]
The isomorphism is induced by the inclusion of the link variables and the substitution
\[
x_v\longmapsto-\sum_w a_wx_w.
\]
It is an isomorphism of graded algebras, not merely a degreewise vector-space isomorphism. It sends the positive-degree ideal onto the positive-degree ideal. Consequently it sends the socle, defined as the annihilator of that ideal, onto the socle. Since it preserves grading and the top degree of the two identified Artinian rings, it also sends the interior-socle truncation onto the corresponding truncation.

This gives the required induced quotient isomorphism
\[
A^*(L)/\operatorname{Soc}^{\circ}(L)
\ \xrightarrow{\ \sim\ }\
A^*(S)/\operatorname{Soc}^{\circ}(S)
\]
for the cone-I coordinate map. The argument is independent of dimension counts and uses only the explicit face-ring presentation and elimination of the cone variable.

**Scope check for Lemma 7.5.** The proof above applies to the right arrow whenever its star and link are related by the geometric cone construction and the chosen parameters are the projected coordinates specified in §3.6. Lemma 7.5 uses precisely the cone-I identification; the remaining bookkeeping is to substitute its actual \(X,n_i,r\) into the displayed coordinate formula and confirm that the relative module notation in the diagram is the ordinary star module on this right arrow (the left arrow is the relative-star/cone-II map and is not covered by this argument).

**Updated status:**
- **PROVED:** Cone lemma I preserves the graded algebra structure, irrelevant ideal, full socle, and interior-socle truncation under the explicit coordinate elimination above.
- **PROVED:** the induced right cone map descends to the interior-socle quotient for the absolute star/link modules in this coordinate model.
- **OPEN:** verify the relative-module identification and write the resulting barred Lemma 7.5 diagram with its exact degrees and maps. This is now a notation/relative-module compatibility check, not an unstructured socle-naturality problem.
- **OPEN:** Hall–Laman ideal and Poincaré-dual subspace compatibility, and the remaining §8 induction and radial railway verification.



## 13. Exact identification of the right arrow in Lemma 7.5

The source diagram on p. 63 (v4 pagination; PDF p. 62 in the 2020 hosted version) resolves the ambiguity left in §§4.4 and 12. In the notation printed in Lemma 7.5, the two horizontal maps are
\[
A^k(\pi\Sigma)\xrightarrow{\ \vartheta^{d-2k}\ }A^{d-k}(\pi\Sigma),
\qquad
A^{k+1}(\operatorname{susp}\Sigma,s*\Sigma)
\xrightarrow{\ x_n^{d-2k-1}\ }A^{d-k}(n*\Sigma).
\]
The right vertical arrow is the cone lemma
\[
A^{d-k}(\pi\Sigma)\xrightarrow{\sim}A^{d-k}(n*\Sigma),
\]
whereas the left vertical arrow is the composite
\[
A^k(\pi\Sigma)\cong A^k(n*\Sigma)
\xrightarrow{\ x_n\ }
A^{k+1}(\operatorname{susp}\Sigma,s*\Sigma).
\]
Thus the right endpoint is an **absolute** star module; the relative module occurs on the lower-left endpoint, not on the right. This distinction matters: the coordinate-elimination argument of §12 applies directly to the right arrow and no relative-star identification is needed there.

For the geometric realization used in Lemma 7.5, put
\[
X=\operatorname{susp}\Sigma,\qquad v=n.
\]
Then
\[
\operatorname{lk}_{n}X=\Sigma,\qquad
\operatorname{st}_{n}X=n*\Sigma.
\]
Projection along the north-pole direction identifies the projected link with \(\pi\Sigma\). Choose coordinates with \(n=e_{d+1}\), and write each link vertex as
\[
w=\bar w+a_we_{d+1}.
\]
The star face ring is \(\mathbb R[\Sigma][x_n]\). Its last coordinate parameter is
\[
\theta_{d+1}=x_n+\sum_{w\in\Sigma^{(0)}}a_wx_w,
\]
and the first \(d\) parameters are the coordinate parameters of \(\pi\Sigma\). Eliminating \(x_n\) therefore gives exactly the cone-I map
\[
A^*(\pi\Sigma)\xrightarrow{\sim}A^*(n*\Sigma),
\qquad
x_n\longmapsto-\sum_wa_wx_w.
\]
In particular, this is a graded-algebra isomorphism carrying the irrelevant ideal to the irrelevant ideal. It carries the socle and every degree truncation of the socle to the corresponding star-side subspace. Hence it descends to the quotient by the interior socle whenever that quotient is the one used in the manifold suspension step.

This closes the **specific right-arrow identification** that was left open at the end of §12. It does not close the left arrow: multiplication by \(x_n\) into the relative module \(A^*(\operatorname{susp}\Sigma,s*\Sigma)\) still requires the relative Cone lemma II map and its compatibility with the interior-socle decomposition. Nor does the cone-I ring isomorphism alone prove that the particular Hall–Laman ideal and its Poincaré-dual subspace are carried to the designated subspaces: that requires checking their face-ideal definitions under projection and restriction.

### Updated obligation ledger

- **PROVED from the displayed face-ring presentation:** the right vertical arrow in Lemma 7.5 is the absolute cone-I map \(A^*(\pi\Sigma)\cong A^*(n*\Sigma)\), and the explicit coordinate elimination gives its multiplicative form.
- **PROVED:** this right map preserves the irrelevant ideal, socle, and interior-socle truncation, so it descends to the corresponding socle quotient.
- **OPEN:** identify the left relative Cone-II map on the exact relative modules and prove its compatibility with the interior-socle splitting.
- **OPEN:** verify the Hall–Laman squarefree ideal and its Poincaré-dual subspace under the projected face-ring map.
- **OPEN:** complete the degree-by-degree iteration of Lemma 9.3, the radial railway homology injections, and the §8 induction in the manifold setting.

**Source check:** Adiprasito, Lemma 7.5, lines 2543–2571 of the hosted PDF; the manifold iteration and socle splitting are in §9.4, lines 3593–3653. The proof is deliberately not promoted to a proof of Theorem 9.2.


## 14. Relative Cone lemma II and the suspension socle summand

The left vertical map in Lemma 7.5 is not a second absolute link-to-star map. The source writes it as
\[
\mathcal A^k(\pi\Sigma)
\cong \mathcal A^k(\mathbf n*\Sigma)
\xrightarrow{-x_{\mathbf n}}
\mathcal A^{k+1}(\operatorname{susp}\Sigma,\mathbf s*\Sigma).
\tag{14.1}
\]
The second arrow is the relative Cone lemma II. In the stress-space convention of §3.5–3.6, Lemma 3.3 states
\[
x_v:\mathcal A_{r+1}(\operatorname{st}^{\circ}_v X)
\xrightarrow{\sim}\mathcal A_r(\operatorname{st}_vX),
\]
where multiplication by \(x_v\) on stresses is the partial differential \(\partial/\partial x_v\). This is an isomorphism, not an assertion that multiplication by \(x_v\) is injective on the whole absolute face ring. The ring-side arrow in (14.1) is the corresponding relative cone map; keeping the stress and ring conventions distinct avoids a false kernel argument.

### 14.1. Identify the relative star as the suspension summand

Set \(X=\operatorname{susp}\Delta=\mathbf n*\Delta\cup\mathbf s*\Delta\). The relative star at the north pole is
\[
\operatorname{st}^{\circ}_{\mathbf n}X
=(\operatorname{st}_{\mathbf n}X,
  \operatorname{st}_{\mathbf n}X-\mathbf n).
\]
The projection splitting stated in §9.4 gives
\[
\mathcal A^r(X)
\cong
\mathcal A^r(\Delta)
\oplus
\mathcal A^r(\operatorname{st}^{\circ}_{\mathbf n}X).
\tag{14.2}
\]
Thus the relative-star module is exactly the second direct summand, not an unrelated quotient module. For the relative pair version, the source gives the matching decomposition
\[
\mathcal A^r(\operatorname{susp}\Delta,
 \partial\operatorname{susp}\Delta)
\cong
\mathcal A^r(\Delta,\partial\Delta)
\oplus
\mathcal A^r(\operatorname{st}^{\circ}_{\mathbf n}\operatorname{susp}\Delta,
 \operatorname{st}^{\circ}_{\mathbf n}\partial\operatorname{susp}\Delta).
\]
These are the decompositions actually used in the manifold iteration; no independent “socle of a relative star” needs to be invented.

### 14.2. Socle compatibility is a summand statement

Adiprasito explicitly states that the splitting (14.2) commutes with the decomposition into socles, and records
\[
(\operatorname{Soc}^{\circ})^*(\operatorname{susp}^iM)
\cong
(\operatorname{Soc}^{\circ})^*(\operatorname{susp}^{i-1}M)
\oplus
x_{n_i}(\operatorname{Soc}^{\circ})^*(\operatorname{susp}^{i-1}M).
\tag{14.3}
\]
Combining (14.2) and (14.3), the socle part of the relative-star summand is exactly the second summand in (14.3). Consequently the quotient of the full suspension algebra by its interior socle splits as
\[
\mathcal B^r(\operatorname{susp}^iM)
\cong
\mathcal B^r(\operatorname{susp}^{i-1}M)
\oplus
x_{n_i}\mathcal B^{r-1}(\operatorname{susp}^{i-1}M),
\]
with the grading shift understood from multiplication by the degree-one class. Equivalently, the relative-star summand descends to the corresponding direct summand of the socle quotient. The quotient map is induced by the direct-sum projection; it is not obtained by declaring the relative module itself to have an absolute manifold socle.

The one-suspension left cone map in (14.1) is the isomorphism from the base/link algebra onto this relative-star summand. With the colinear suspension coordinates used in §9.4, the map is the canonical cone-II identification of that summand. Since the splitting commutes with socles, the map carries the base interior-socle subspace onto the socle part of the relative-star summand. It therefore induces an isomorphism from the base socle quotient onto that summand of the suspension socle quotient.

### 14.3. What this closes—and what it does not

- **SOURCE-VERIFIED:** Lemma 3.3 gives the relative cone-II isomorphism in stress notation, with the variable acting as a partial derivative.
- **SOURCE-VERIFIED:** Lemma 7.5 identifies the left vertical map as the composition of cone I and relative cone II, with target \(\mathcal A^{k+1}(\operatorname{susp}\Sigma,\mathbf s*\Sigma)\).
- **SOURCE-VERIFIED:** §9.4 identifies the relative north-star as the second summand in the suspension splitting and states that this splitting commutes with socle decomposition.
- **PROVED (quotient algebra):** once the canonical cone-II identification is expressed in the colinear suspension splitting, it maps the base socle summand onto the relative-star socle summand and hence descends to the corresponding quotient summand.
- **OPEN (Hall–Laman restriction):** this quotient-level isomorphism does not yet prove that the particular squarefree ideal \(\mathcal K\), its barred version, and its Poincaré-dual subspace are exactly the summands transported by the two cone maps. Their face-set generators and annihilators still have to be tracked.
- **OPEN (global manifold iteration):** the index shifts in Lemma 9.3, the radial railway homology injections, and the §8 induction are still outstanding.

**Important scope:** this closes the socle compatibility of the relative cone summand in the suspension splitting, not the full Hall–Laman equivalence on the barred subspaces and not Theorem 9.2 itself.

**Source locations:** Adiprasito v4, Lemma 3.3 and cone lemmas, lines 405–429; Lemma 7.5, lines 1946–1987; Lemma 9.3 and suspension/socle splitting, lines 2734–2776; Corollary 3.10, lines 618–638.


## 15. Hall–Laman face ideals under the suspension/cone correspondence

This section makes explicit the squarefree-ideal part of Lemma 7.5. The key point is that the first ideal correspondence is a face-generator identity, not merely a dimension count. The annihilator statement requires, in addition, compatibility with the Poincaré trace pairing.

### 15.1. The ideal convention

For a subcomplex \(\Delta\subseteq M\), write \(\mathcal K^*(M,\Delta)\) for the squarefree ideal in the socle quotient generated by monomials supported on faces of \(M\) that are not faces of \(\Delta\). Equivalently, as in §5.9, it is the kernel of restriction to the sum of the face-star rings indexed by faces outside \(\Delta\). Write
\[
\overline{\mathcal K}^{*}(M,\Delta)
=\operatorname{Ann}_{\mathcal B^*(M)}
  \mathcal K^{*}(M,\Delta)
\]
for its Poincaré-dual/annihilator side. The bar is not a second independently generated face ideal: it denotes the annihilator subspace in the Poincaré algebra.

This convention matters because Hall–Laman asks for nondegeneracy on both the ideal and its annihilator. One cannot establish the barred assertion by checking only the list of face generators.

### 15.2. The direct face-generator calculation

Let
\[
X=\operatorname{susp}\Sigma
=\mathbf n*\Sigma\ \cup\ \mathbf s*\Sigma,
\qquad
Y=\operatorname{susp}\Delta\ \cup\ \mathbf s*\Sigma.
\]
Since \(\operatorname{susp}\Delta=(\mathbf n*\Delta)\cup(\mathbf s*\Delta)\), we have
\[
Y=(\mathbf n*\Delta)\cup(\mathbf s*\Sigma).
\]
Consequently a face of \(X\) is outside \(Y\) exactly when it is a north-cone face \(\mathbf n*\sigma\) with \(\sigma\notin\Delta\). In the Stanley–Reisner monomial notation this gives, generator by generator,
\[
\mathcal K^*(X,Y)
=\bigl\langle x_{\mathbf n}x_\sigma:
  \sigma\in\Sigma,\ \sigma\notin\Delta\bigr\rangle
= x_{\mathbf n}\,\mathcal K^*(\Sigma,\Delta),
\tag{15.1}
\]
where the last expression is read through the projected face-ring identification
\(\mathcal A^*(\pi\Sigma)\cong\mathcal A^*(\mathbf n*\Sigma)\).
Thus the first vertical map in Lemma 7.5,
\[
F=-x_{\mathbf n}:
\mathcal A^k(\pi\Sigma)
\longrightarrow
\mathcal A^{k+1}(X,\mathbf s*\Sigma),
\]
takes each generator \(x_\sigma\) with \(\sigma\notin\Delta\) to the corresponding relative generator
\(-x_{\mathbf n}x_\sigma\). The sign is uniform and does not change the generated subspace. This proves the required ideal-level correspondence for the unbarred pair in the degrees displayed by Lemma 7.5.

The second vertical map is the absolute cone-I identification
\[
G:\mathcal A^{d-k}(\pi\Sigma)
\xrightarrow{\sim}
\mathcal A^{d-k}(\mathbf n*\Sigma).
\]
In the coordinate presentation from §13, it is induced by eliminating the cone variable with the last linear parameter. On face monomials supported in \(\Sigma\), this is the identity on the corresponding variables. Hence it preserves the face-support condition and the associated restriction kernels; it also preserves the socle quotient by the coordinate-elimination argument already recorded in §13.

### 15.3. What is needed for the barred ideal

For a finite-dimensional Poincaré algebra \(B\) with trace \(\deg:B^d\to\mathbb R\), the annihilator can be recovered as the orthogonal complement:
\[
\operatorname{Ann}_B(I)
=I^\perp
=\{b\in B:\deg(ba)=0\text{ for every }a\in I\}.
\tag{15.2}
\]
Therefore, if a graded isomorphism \(T\) between the relevant cone/suspension pieces satisfies
\[
\deg_{\mathrm{target}}(T(a)T(b))
=c\,\deg_{\mathrm{source}}(ab)
\quad(c\ne0)
\tag{15.3}
\]
in complementary degrees, then it transports annihilators:
\[
T(\operatorname{Ann}(I))
=\operatorname{Ann}(T(I)).
\tag{15.4}
\]
This is the precise linear-algebra step behind the phrase “restricting to ideals and their Poincaré duals” in the proof of Lemma 7.5.

The face calculation (15.1) establishes \(T(I)\) for the unbarred relative ideal. To finish the barred case without a hidden assumption, the cone identifications must also be checked against the top-degree trace (including the orientation/sign convention for the relative fundamental class). The source invokes the cone lemmas and Proposition 5.6 for this passage; the present reconstruction records (15.3) as the explicit compatibility statement to verify, rather than silently treating every graded module isomorphism as an isometry of Poincaré pairings.

### 15.4. Relation to Lemma 9.3 and current proof status

The same bookkeeping applies at the \(i\)-th suspension in Lemma 9.3 after replacing \(\mathbf n\) by \(\mathbf n_i\) and the base pair by
\((\operatorname{ susp}^{i-1}M,\Delta_{i-1}*M)\). The face-generator calculation is local to the new suspension coordinate, so its degree shift is always one; the numerical condition \(k+i\le d/2\) is a separate constraint ensuring the relevant Lefschetz degree remains in range.

- **PROVED (face generators):** the unbarred relative ideal in Lemma 7.5 is generated exactly by the north-cone monomials \(x_{\mathbf n}x_\sigma\) for \(\sigma\notin\Delta\), giving (15.1).
- **PROVED (absolute cone map):** the right cone-I map preserves the face-support condition under the coordinate elimination in §13.
- **REDUCED TO TRACE CHECK:** transport of the barred ideal is equivalent to the trace compatibility (15.3); it follows from the Poincaré-compatible form of the cone lemma, but the explicit trace normalization/sign has not yet been written out in this reconstruction.
- **OPEN:** complete the degree-indexed iteration for all \(i\), the radial railway homology injections (5′)–(6′), and the §8 induction hypotheses in the manifold setting.

**Scope:** this closes the combinatorial generator calculation for the unbarred Hall–Laman ideal and isolates the exact missing pairing check for its annihilator. It does not claim that Lemma 9.3 or Theorem 9.2 is fully proved.

**Source locations:** Adiprasito v4, §5.9 (definition of \(\mathcal K\), its annihilator, and Hall–Laman pairings), lines 1894–1932; Lemma 7.5 and its cone diagram, lines 2537–2574; Theorem 9.2 and Lemma 9.3, lines 3561–3653.


## 16. Source correction: the exact \(\mathcal K\)-modules and the Lemma 9.3 index shift

**Correction to §15:** the proposed description there of \(\mathcal K^*(M,\Delta)\) as the ideal generated by face monomials outside \(\Delta\), and the resulting identity \(\mathcal K^*(X,Y)=x_{\mathbf n}\mathcal K^*(\Sigma,\Delta)\), is not the definition used in Adiprasito v4. That generator identity is withdrawn. The previous section conflated the face-ring Stanley–Reisner ideal with Adiprasito's stress/Weil-dual modules. The correct source definitions are as follows.

### 16.1. Correct module definitions

For a rational manifold \(M\) and subcomplex \(\Delta\subseteq M\), Adiprasito defines
\[
\mathcal K^*(M,\Delta)
:=\ker\!\left[
\mathcal B^*(M)\longrightarrow
\mathcal B^*(\Delta\subset M)
\right],
\qquad
\mathcal B^*(\Delta\subset M)
:=
\frac{\mathcal A^*(\Delta)}
{\ker^\circ[\mathcal A^*(M)\to
\bigoplus_{v\in M^{(0)}}\mathcal A^*(\operatorname{st}_vM)]}.
\tag{16.1}
\]
Here \(\mathcal B^*(M)\) is the Artinian reduction modulo mobile/interior socle classes, and the map to the stress space of \(\Delta\) is a restriction map. The Weil-dual spaces are denoted \(\mathcal K_*\) and \(\mathcal B_*\) in the paper and are realized as quotients/subspaces of \(\mathcal A_*\); they are not defined by the naive complement-face monomial list.

The Poincaré-dual/Weil-dual partner of \(\mathcal K^*(M,\Delta)\) is described by the partitioned subspace
\[
\mathcal B^*(M)|_\Delta
:=
\left\langle
\mathcal A^*(\operatorname{st}_\sigma M):
\sigma\in M,\ \sigma\notin\Delta
\right\rangle
\subseteq\mathcal B^*(M).
\tag{16.2}
\]
This is the span of partitionable star classes. In particular, it is not justified to replace (16.1) by an asserted squarefree face-generator ideal without proving an additional identification.

### 16.2. What Lemma 7.6 actually transports

The source lemma is **Lemma 7.6** (not Lemma 7.5 in the v4 arXiv text). For \(\Sigma\) a \((d-1)\)-sphere and \(\Delta\subseteq\Sigma\), it compares the Hall–Laman relations for
\[
\mathcal K^{k+1}(\operatorname{susp}\Sigma,
  \operatorname{susp}(\Delta)\cup\mathbf s*\Sigma)
\quad\text{and its Weil-dual partner,}
\]
with respect to \(x_{\mathbf n}\), against those for
\[
\mathcal K^k(\pi\Sigma,\pi\Delta)
\quad\text{and its Weil-dual partner,}
\]
with respect to \(\vartheta\). The proof uses the commuting cone diagram
\[
\begin{array}{ccc}
\mathcal A^k(\pi\Sigma)&\xrightarrow{\ \vartheta^{d-2k}\ }&
\mathcal A^{d-k}(\pi\Sigma)\\
\downarrow&&\downarrow\\
\mathcal A^{k+1}(\operatorname{susp}\Sigma,\mathbf s*\Sigma)
&\xrightarrow{\ x_{\mathbf n}^{d-2k-1}\ }&
\mathcal A^{d-k}(\mathbf n*\Sigma).
\end{array}
\tag{16.3}
\]
The left vertical map is the cone-I identification followed by the relative cone-II map; the right vertical map is the cone-I isomorphism. The source then says to restrict these maps to the relevant \(\mathcal K\)-modules and their Poincaré/Weil duals. Thus the exact transport statement is a naturality statement for restriction-to-stress modules and the partitioned star subspaces, not the monomial equality claimed in §15. The proof reconstruction must verify those restrictions from the cone maps; it must not infer them from an incorrect generator formula.

### 16.3. Degree-index table for the iterated suspension

Put \(S_i=\operatorname{susp}^i M\), and let \(D_i=d+i-1\) be the ambient dimension of \(S_{i-1}\). At the \(i\)-th step, Lemma 9.3 applies Lemma 7.6 to \(S_{i-1}\), with the new north pole \(n_i\). The degree and Lefschetz exponents are therefore:

| Stage | Base object | Base degree | Suspended relative degree | Base exponent | Relative exponent |
|---|---|---:|---:|---:|---:|
| 1 | \(M\) | \(k\) | \(k+1\) | \(d-2k\) | \(d-2k-1\) |
| 2 | \(\operatorname{susp}M\) | \(k\) | \(k+1\) | \(d+1-2k\) | \(d-2k\) |
| \(i\) | \(S_{i-1}\) | \(k\) | \(k+1\) | \(d+i-1-2k\) | \(d+i-2-2k\) |

Equivalently, the step-\(i\) maps are
\[
\mathcal K^k(\pi S_{i-1},\pi\Delta_{i-1}*M)
\xrightarrow{\ \vartheta^{d+i-1-2k}\ }
\mathcal K^{d+i-1-k}(\pi S_{i-1},\pi\Delta_{i-1}*M)
\]
and
\[
\mathcal K^{k+1}(S_i,\Delta_i*M)
\xrightarrow{\ x_{n_i}^{d+i-2-2k}\ }
\mathcal K^{d+i-1-k}(S_i,\Delta_i*M),
\]
with the corresponding Weil-dual statements. These are the degree shifts in the sphere/suspension comparison; the condition imposed in Lemma 9.3 is
\[
k+i\le d/2.
\tag{16.4}
\]
The condition is part of the lemma's range and should not be replaced by a condition inferred solely from nonnegativity of the displayed exponents.

### 16.4. Theorem 9.2: exact scope and proof obligations

Theorem 9.2 states the generic Lefschetz isomorphism on \(\mathcal B^k(M)\to\mathcal B^{d-k}(M)\). Its additional biased Poincaré-duality clause is conditional on \(M\) being combinatorial and concerns nondegeneracy on every squarefree monomial ideal. This clause is not the same as the Hall–Laman equivalence in Lemma 7.6, which is an intermediate sphere-level mechanism.

The source's §9.4 says that Lemma 9.3 follows as before, identifies the interior-socle quotient and its socle component via the partition double complex, and then reduces the required biased Poincaré duality to radial railways. The remaining proof obligations are therefore:

1. Verify the restriction/naturality of both cone maps on the exact kernel modules (16.1) and the partitioned Weil-dual spaces (16.2).
2. Work through the stepwise projection and the degree range (16.4) without replacing the source's index convention.
3. Establish the radial railway homology injections (5′) and (6′) after projection to \(M\).
4. Supply the §8 induction that proves the required biased Poincaré-duality statements for those railways.

**Status:** the prior §15 monomial-generator assertion is withdrawn. The degree-index table above is a direct substitution of the ambient dimension into Lemma 7.6 and Lemma 9.3; it is not by itself a proof of the restriction maps or the railway induction. Theorem 9.2 remains open in this reconstruction.

**Source locations (v4):** definitions of \(\mathcal K^*(M,\Delta)\), \(\mathcal B^*(\Delta\subset M)\), and partitioned Weil-dual spaces, lines 1036–1064; Lemma 7.6, lines 2109–2147; Theorem 9.2 and Lemma 9.3, lines 3110–3181.


## 17. Direct audit of the cone restriction step against v4

This section records what the source proves explicitly and what an independent verification still has to establish. It supersedes any stronger wording in §§14–15 that could be read as having already proved the full Hall–Laman restriction.

### 17.1. The source-level cone facts

The v4 text states two distinct cone lemmas in §3.5:

- Cone lemma I: for a vertex \(v\), \(A^k(lk_v\Delta)\cong A^k(st_v\Delta)\).
- Cone lemma II: multiplication/differentiation by \(x_v\) gives the natural isomorphism \(A^{k+1}(st_v^\circ\Delta)\cong A^k(st_v\Delta)\), in the stress-space convention used there.

Lemma 7.6 then uses the first identification and the relative cone-II map to build the left vertical arrow, and cone lemma I for the right vertical arrow. Its proof concludes: the full algebra maps are conjugate, and “restricting to ideals and their Poincaré duals” gives the Hall–Laman equivalence. This last sentence is an assertion in the source proof; it is not accompanied there by a separate diagram for the restriction kernels in (16.1) and the partitioned star subspaces in (16.2).

### 17.2. What follows formally, and the missing naturality square

For a restriction map \(r_M:\mathcal B^*(M)\to\mathcal B^*(\Delta\subset M)\), a graded isomorphism \(T:\mathcal B^*(M)\to\mathcal B^*(M')\) induces an isomorphism on \(\mathcal K^*=\ker r_M\) only after a compatible target restriction map \(r_{M'}\) and an isomorphism \(T_\Delta\) have been specified and the square
\[
\begin{array}{ccc}
\mathcal B^*(M)&\xrightarrow{T}&\mathcal B^*(M')\\
\downarrow r_M&&\downarrow r_{M'}\\
\mathcal B^*(\Delta\subset M)&\xrightarrow{T_\Delta}&
\mathcal B^*(\Delta'\subset M')
\end{array}
\]
has been proved to commute. Then \(T(\ker r_M)=\ker r_{M'}\). This is elementary, but the commutative square is the substantive naturality input; it cannot be inferred merely from the fact that \(T\) is an isomorphism of the ambient face-ring algebras.

Likewise, transport of the partitioned Weil-dual subspace requires showing that \(T\) maps each relevant star summand \(\mathcal A^*(st_\sigma M)\) to the corresponding star summand (or to a sum with the same span) and that this identification is compatible with the Weil pairing. If the pairing is preserved up to a nonzero scalar, orthogonal complements are transported; without that pairing check, the barred Hall–Laman statement does not follow from the unbarred kernel statement alone.

### 17.3. Why the suspension socle splitting is not enough by itself

The §9.4 splitting of the ambient algebra and its interior socle proves that the quotient by the interior socle decomposes into the corresponding base and new-pole summands. It does not identify, by itself, the restriction target \(\mathcal B^*(\Delta\subset M)\) under projection, nor does it identify every star summand indexed by a face outside \(\Delta\) with the appropriate star summand in the suspended pair. Those are exactly the objects appearing in (16.1)–(16.2).

Thus the socle argument proves compatibility of the ambient quotient, while the naturality square above is an additional module-level check. These must not be conflated.

### 17.4. Precise status after the PDF audit

- **SOURCE-VERIFIED:** the two cone isomorphisms and the conjugate ambient multiplication diagram in Lemma 7.6.
- **SOURCE-VERIFIED:** Adiprasito states that restriction to the relevant ideals and their Poincaré duals yields the Hall–Laman equivalence.
- **PROVED FORMALLY:** if the restriction square commutes, its kernel modules are carried isomorphically; if the Weil pairing is preserved up to a nonzero scalar, the corresponding orthogonal/annihilator spaces are carried isomorphically.
- **OPEN IN THIS RECONSTRUCTION:** the explicit restriction square for the exact stress-kernel modules and the star-by-star transport of the partitioned Weil-dual subspaces in the iterated manifold/socle setting.
- **OPEN:** radial railway injections (5′)–(6′), their compatibility with the projected railway pieces, and the §8 induction.

This is a narrower and more accurate conclusion than saying that cone naturality has been independently proved. It separates the source's stated lemma from the additional verification required for a repository-level proof audit.

**Source locations:** Adiprasito v4, cone lemmas 3.2–3.3 at PDF lines 521–529; definitions of the stress-kernel and partitioned Weil-dual modules at lines 1036–1064; Lemma 7.6 at lines 2118–2147; Lemma 9.3 and the socle quotient discussion at lines 3143–3181.

## 18. Literature comparison: Adiprasito–Papadakis–Petrotou

This section records what the later paper actually supplies, and what it does not supply for the exact formulation of Theorem 9.2.

**Reference:** K. Adiprasito, S. A. Papadakis, V. Petrotou, *Anisotropy, biased pairings, and the Lefschetz property for pseudomanifolds and cycles*, arXiv:2101.07245, version 3 (17 December 2026), especially §§2–5. The version inspected for this comparison is [arXiv:2101.07245v3](https://arxiv.org/abs/2101.07245).

### 18.1. Exact later results

The paper proves the following statements.

1. **Theorem I (characteristic two):** for an infinite field of characteristic two and any simplicial cycle \(\mu\) of dimension \(d-1\), there is an Artinian reduction \(\mathcal A(\mu)\) and a degree-one element \(\ell\) such that
   \[
   \mathcal B^k(\mu)\xrightarrow{\,\ell^{d-2k}\,}\mathcal B^{d-k}(\mu)
   \]
   is an isomorphism for every \(k\le d/2\). Here \(\mathcal B\) is the Gorensteinification defined by quotienting by the annihilator of the chosen fundamental cycle.

2. **Corollary II:** the same existence-form Lefschetz conclusion holds for orientable, connected pseudomanifolds over an infinite field of characteristic two.

3. **Corollary III:** for PL spheres, the familiar Lefschetz conclusion is obtained over infinite fields of characteristic two or zero.

4. **Theorem IV:** a total \(p\)-anisotropy result is proved after a suitable field extension in characteristic \(p>0\). The paper explicitly distinguishes this transcendence-based choice from the Zariski-open-dense genericity assertion in Theorem I.

5. **§4.2, Lemma 4.4 (suspension trick):** for the indicated suspension realization and \(k<d/2\), the Hall–Laman condition for the north-cone ideal \(\mathcal I x_{\mathbf n}\), with respect to \(x_{\mathbf n}\), is equivalent to the Hall–Laman condition for \(\mathcal I\), with respect to the height class \(\vartheta\).

6. **§4.3, Lemma 4.5:** the Kronecker perturbation lemma gives a generic linear-combination kernel formula under the stated transversality condition. The following discussion explains how biased pairing on vertex links supplies the transversal-prime step in the Lefschetz construction.

These are substantive later results, not merely a restatement of the 2019 paper.

### 18.2. Comparison with Adiprasito's Theorem 9.2

The overlap is strong but not identity.

- Both arguments use Gorensteinified face-ring algebras, Poincaré pairings restricted to monomial ideals, Hall–Laman/biased-pairing non-degeneracy, suspension, and generic perturbation.
- Lemma 4.4 is a later explicit formulation of the one-step suspension mechanism underlying the earlier Lemma 7.5. It is therefore a direct comparison point for §§15–16 above.
- The later Theorem I is an **existence** statement for a suitable Artinian reduction and Lefschetz element in characteristic two. It is not, as stated, the full real/rational genericity theorem of 2019.
- The later paper's characteristic-two corollary for orientable connected pseudomanifolds does not by itself establish the 2019 theorem's full open-dense statement for Artinian reductions and Lefschetz elements over the original coefficient field.
- The later paper's Theorem IV concerns anisotropy after a field extension. Its own text explicitly says that these Artinian reductions are not selected from a Zariski-open-dense subset. It must not be used as a substitute for the genericity quantifiers in Theorem 9.2.
- The later article's abstract describes biased-pairing results in general characteristic that imply generic Lefschetz properties. This supports a broader comparison, but each theorem's field, cycle/pseudomanifold hypotheses, and quantifiers must be checked separately before transferring it to the exact manifold statement of Theorem 9.2.

### 18.3. Dependency map for this reconstruction

| Existing obligation | Later source | What can be reused | What remains to check here |
|---|---|---|---|
| One-step suspension and Hall–Laman transfer | APP §4.2, Lemma 4.4 | The equivalence between the north-cone ideal problem and the projected height-class problem | Match the precise relative pair, barred annihilator, socle quotient, and trace conventions of Lemma 9.3 |
| Barred ideal / Poincaré dual | APP §4.1, Proposition 4.1 and Corollaries 4.2–4.3 | Equivalent injectivity, surjectivity, and biased-pairing formulations | Verify that the specific face ideal in each iterated manifold stage is the one to which these equivalences are applied |
| Generic Lefschetz element | APP §4.3, Lemma 4.5 and transversal-prime discussion | Perturbation mechanism once the link-level biased pairings and transversality are available | Establish the required link hypotheses and compatibility of the generic parameter loci for the original manifold |
| Manifold railway and ambient homology injections | Adiprasito 2019 §§7–9 | No automatic replacement identified in APP's suspension lemma | Radial railway conditions (5′)–(6′), their homology injections, and the §8 induction remain explicit obligations |
| Exact Theorem 9.2 quantifiers | Adiprasito 2019 Theorem 9.2 | Later results provide related existence/generic Lefschetz theorems in specified settings | Prove the open-dense Artinian-reduction and Lefschetz-element assertions, plus the stated Hall–Laman conclusion, in the exact manifold setting |

### 18.4. Revised proof strategy

Do not re-prove the abstract suspension equivalence from scratch. Use APP Lemma 4.4 as the cited one-step Hall–Laman transfer, and use Proposition 4.1 / Corollaries 4.2–4.3 to move between the annihilator, quotient-injectivity, and biased-pairing formulations.

The remaining work should be narrowed to a **hypothesis-matching audit**:

1. Write the exact substitution from the pair \((M_{r-1},\Delta_{r-1}*M)\) in Lemma 9.3 to the pair/ideal notation of APP Lemma 4.4. Do not assume the symbols \(\mathcal I\), \(\mathcal K\), and \(\overline{\mathcal K}\) are interchangeable without this identification.
2. Check that the north-cone map and height-class map preserve the relevant Gorensteinified trace pairing and the chosen relative orientation. The one-step trace normalization in §16 is the local calculation to compare against.
3. Prove that the nested subcomplex and face ideal at stage \(r\) are exactly the projected objects required at stage \(r-1\). APP Lemma 4.4 supplies the local equivalence; it does not by itself establish this global iterated identification for the manifold railway.
4. Use the perturbation lemma only after the link-level biased-pairing hypotheses are established. Then prove that the resulting non-vanishing conditions define the open-dense loci required by Theorem 9.2.
5. Keep the radial railway and §8 homology-induction argument as a separate geometric dependency unless a later source is found that proves the same ambient injection statement under the present hypotheses.

### 18.5. Status correction

- **LITERATURE-VERIFIED:** APP Theorem I and Corollary II give the stated characteristic-two existence theorem for cycles and orientable connected pseudomanifolds.
- **LITERATURE-VERIFIED:** APP Lemma 4.4 gives the one-step suspension Hall–Laman equivalence in its stated setting.
- **LITERATURE-VERIFIED:** APP Lemma 4.5 supplies the generic perturbation criterion.
- **NOT ESTABLISHED BY THESE CITATIONS ALONE:** the full open-dense formulation and all Hall–Laman conclusions of Adiprasito Theorem 9.2 for the general triangulated rational manifold in the exact 2019 statement.
- **OPEN IN THIS RECONSTRUCTION:** nested ideal/annihilator identification through every manifold suspension stage; radial railway homology injections; §8 induction and compatibility of genericity loci.

This comparison reduces the algebraic work: the local suspension and perturbation principles can be cited rather than independently reconstructed. It does not close the manifold-specific geometric transfer or justify upgrading the full Theorem 9.2 proof status.
