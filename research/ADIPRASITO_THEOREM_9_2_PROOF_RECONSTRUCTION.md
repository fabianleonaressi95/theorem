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
\mathcal B_*(M)|_{\bar\Delta}
:=
\left\langle
\mathcal A_*(\operatorname{st}_\sigma M):
\sigma\in M,\ \sigma\notin\Delta
\right\rangle
\subseteq\mathcal B_*(M).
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
- Lemma 4.4 is a later explicit formulation of the one-step suspension mechanism underlying the earlier Lemma 7.5. It is therefore a direct comparison point for §16 and §25 below.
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
2. Check that the north-cone map and height-class map preserve the relevant Gorensteinified trace pairing and the chosen relative orientation. The one-step trace normalization in §25 is the local calculation to compare against.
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

## 19. Kernel and partitioned-space naturality: the exact criterion

This section turns the phrase “restricting to ideals and their Poincaré duals” in Lemma 7.6 into two separate functorial conditions. It does not assert that the geometric identifications below have already been checked in every iterated manifold stage.

### 18.1. Kernel transport is a commutative-square statement

Write the restriction maps from §4.7 as
\[
r_{M,\Delta}:\mathcal B^*(M)\longrightarrow
\mathcal B^*(\Delta\subset M),
\qquad
\mathcal K^*(M,\Delta)=\ker r_{M,\Delta}.
\]
Suppose the cone comparison supplies graded isomorphisms
\[
T:\mathcal B^*(M)\overset{\sim}{\longrightarrow}\mathcal B^*(M'),
\qquad
T_\Delta:\mathcal B^*(\Delta\subset M)
\overset{\sim}{\longrightarrow}
\mathcal B^*(\Delta'\subset M')
\]
and the restriction square commutes:
\[
r_{M',\Delta'}T=T_\Delta r_{M,\Delta}.
\tag{18.1}
\]
Then
\[
T(\mathcal K^*(M,\Delta))
=T(\ker r_{M,\Delta})
=\ker(r_{M',\Delta'} )
=\mathcal K^*(M',\Delta').
\tag{18.2}
\]
The reverse inclusion uses that \(T\) and \(T_\Delta\) are isomorphisms, not merely injective maps. This is the complete linear-algebra argument for the unbarred kernel module once (18.1) is established.

For the left arrow of Lemma 7.6, the source's map is the composite
\[
A^k(\pi\Sigma)\cong A^k(n*\Sigma)
\xrightarrow{\;x_n\;}
A^{k+1}(\operatorname{susp}\Sigma,s*\Sigma).
\]
The restriction square must therefore be formed for this relative cone-II composite, with the corresponding relative restriction target. For the right arrow it is formed for the cone-I isomorphism. The two squares are distinct; a proof for the absolute cone-I map does not automatically prove the relative cone-II square.

### 18.2. Partitioned-space transport is a star-generator statement

For a pair \((M,\Delta)\), recall
\[
\mathcal B^*(M)|_\Delta
=
\left\langle
\mathcal A^*(\operatorname{st}_\sigma M):
\sigma\in M,\ \sigma\notin\Delta
\right\rangle.
\]
Let \(P\) be the face correspondence induced by the relevant cone/projection construction. A sufficient star-level condition is
\[
T\!\left(\mathcal A^*(\operatorname{st}_\sigma M)\right)
=
\mathcal A^*(\operatorname{st}_{P(\sigma)}M')
\quad
\text{for every }\sigma\notin\Delta,
\tag{18.3}
\]
with \(P\) taking the indexing faces outside \(\Delta\) bijectively onto the indexing faces outside \(\Delta'\). Then, taking spans,
\[
T\!\left(\mathcal B^*(M)|_\Delta\right)
=\mathcal B^*(M')|_{\Delta'}.
\tag{18.4}
\]
If a cone map sends one star summand to a sum of star summands rather than to a single one, the exact replacement for (18.3) is equality of the two generated spans; mere containment is not enough for an isomorphism of the Weil-dual partners.

For the suspension diagram, the candidate face correspondence is the north-cone correspondence \(\sigma\mapsto n*\sigma\). The check must be made on the actual star algebras (or their stress/Minkowski-weight models), including faces of dimension zero and the empty-face convention. The relative south-cone quotient must be included on the left side. It is not enough to check only that the face variables are renamed or that the ambient graded dimensions agree.

### 18.3. Pairing compatibility completes the dual statement

Let \(\langle-,-\rangle_M\) and \(\langle-,-\rangle_{M'}\) denote the relevant Weil/Poincaré pairings. If
\[
\langle T(a),T(b)\rangle_{M'}
=c\,\langle a,b\rangle_M,\qquad c\ne0,
\tag{18.5}
\]
then \(T\) transports orthogonal complements:
\[
T(W^\perp)=T(W)^\perp.
\tag{18.6}
\]
Combining (18.4) and (18.5) identifies the partitioned star space with the Weil-dual partner of the transported kernel module. The scalar \(c\) may depend on the orientation normalization, but it must be nonzero and independent of \(a,b\) in the paired degrees. A degree-dependent or vector-dependent factor would not establish (18.6).

### 18.4. What the source supplies and what remains to be checked

The source supplies:
- Cone lemma I and cone lemma II as isomorphisms of the indicated stress algebras.
- The ambient multiplication diagram and the assertion that restricting to ideals and their Poincaré duals gives the Hall–Laman equivalence in Lemma 7.6.
- The definitions of the restriction-kernel modules and partitioned star spaces in §4.7.

The repository-level verification still has to exhibit, for each vertical arrow:
1. the induced map on the relative restriction target and the commutative square (18.1);
2. the face/star correspondence or equality of generated spans in (18.3)–(18.4);
3. the nonzero trace normalization in (18.5).

The first two checks are module-theoretic and combinatorial; the third is the pairing/Weil-duality check. They should be recorded independently, since one does not imply the others.

**Status:** (18.2), (18.4), and (18.6) are proved formal implications under their displayed hypotheses. The geometric verification of those hypotheses for both cone maps, and their compatibility with the interior-socle quotient at every suspension stage, remains OPEN. This section therefore sharpens the proof obligation without claiming to have completed Lemma 7.6 independently.

**Source locations:** Adiprasito v4, cone lemmas 3.2–3.3, PDF lines 510–529; stress-kernel and partitioned-space definitions, lines 1036–1064; Lemma 7.6, lines 2112–2147; manifold suspension version, Lemma 9.3, lines 3140–3181.

## 20. Correction: the external-face index set is only the north-cone layer

**Correction to the immediately preceding version of §20:** the claimed two-layer decomposition was wrong. The error was overlooking that every base face \(\sigma\in\Sigma\) already belongs to the south cone \(s*\Sigma\), and hence belongs to \(Y\). This section replaces the previous §20 in full.

Let
\[
X=\operatorname{susp}\Sigma=n*\Sigma\ \cup\ s*\Sigma,
\qquad
Y=\operatorname{susp}\Delta\ \cup\ s*\Sigma
=(n*\Delta)\cup(s*\Sigma),
\]
with \(\Delta\subseteq\Sigma\). A face of \(X\) is either a base face \(\sigma\), a north face \(n*\sigma\), or a south face \(s*\sigma\). Both base faces and south faces lie in \(s*\Sigma\subseteq Y\). A north face \(n*\sigma\) lies in \(Y\) precisely when \(\sigma\in\Delta\). Therefore
\[
X\setminus Y
=
\{n*\sigma:\sigma\in\Sigma\setminus\Delta\}.
\tag{19.1}
\]
There is exactly one external-face layer, indexed by the north-cone faces. In particular, no base face \(\sigma\) contributes an additional generator.

For each such external face, the closed star is
\[
\operatorname{st}_{n*\sigma}X
=n*(\operatorname{st}_{\sigma}\Sigma).
\tag{19.2}
\]
Indeed, a coface of \(n*\sigma\) cannot contain the south pole, and its remaining vertices are exactly those \(\eta\) for which \(\eta\cup\sigma\in\Sigma\). Thus the partitioned Weil-dual space has the generating description
\[
\mathcal B^*(X)|_Y
=
\left\langle
\mathcal A^*(n*\operatorname{st}_{\sigma}\Sigma):
\sigma\in\Sigma\setminus\Delta
\right\rangle.
\tag{19.3}
\]
This is a generated span; no direct-sum claim is made.

### 19.1. Exact consequence for the cone naturality check

The candidate correspondence \(\sigma\mapsto n*\sigma\) is in fact a bijection from the base faces of \(\Sigma\setminus\Delta\) to the external faces \(X\setminus Y\). Thus the star-family obligation is a **single-family** transport problem, not a two-family problem.

What remains nontrivial is to prove that the relevant cone-I / relative cone-II maps identify the actual stress subspaces
\[
\mathcal A^*(\operatorname{st}_{\sigma}\Sigma)
\quad\text{and}\quad
\mathcal A^*(\operatorname{st}_{n*\sigma}X)
\]
in the appropriate degrees and quotients, and that this identification is compatible with the restriction-kernel target and the interior-socle quotient. The combinatorial face correspondence alone does not establish that algebraic naturality.

The relative nature of the left arrow still matters: the cone-II map is defined using the relative north-star \(\operatorname{st}^{\circ}_nX\), and its restriction to each star must respect the south-cone subcomplex in the pair. The right cone-I arrow is an absolute star/link identification. These are distinct checks even though the external-face indexing is a single layer.

**Status:** (19.1)–(19.3) — PROVED combinatorially from the definitions of suspension and the pair \((X,Y)\). Bijection of external face indices under \(\sigma\mapsto n*\sigma\) — PROVED. Transport of the corresponding stress/star subspaces, the restriction square, interior-socle compatibility at every iteration, and the trace normalization — OPEN.

**Source context:** Adiprasito v4, partitioned Weil-dual definition at PDF lines 1036–1064 and Lemma 7.6 at lines 2112–2147. The correction is a direct face-membership calculation for \(Y=(n*\Delta)\cup(s*\Sigma)\).

## 21. Local naturality of the absolute cone-I map

The corrected indexing in §20 permits a direct check of the **right-hand (absolute) cone-I arrow** of Lemma 7.6 on each external star. This is a local naturality result. It must be distinguished from the global partitioned-image statement, which also involves the interior-socle quotient.

Let \(X=\operatorname{susp}\Sigma\), with north vertex \(n=e_{d+1}\), and let
\[
S=\operatorname{st}_nX=n*\Sigma.
\]
For each face \(\sigma\in\Sigma\), the external-face star in §20 is
\[
S_\sigma:=\operatorname{st}_{n*\sigma}X
=n*(\operatorname{st}_\sigma\Sigma).
\tag{20.1}
\]
Its link at the cone vertex is
\[
\operatorname{lk}_{n}S_\sigma
=\operatorname{st}_\sigma\Sigma.
\tag{20.2}
\]
Cone lemma I therefore gives the local graded-algebra isomorphism
\[
A^*(\operatorname{st}_\sigma\pi\Sigma)
\overset{\sim}{\longrightarrow}
A^*(S_\sigma).
\tag{20.3}
\]

### 21.1. The global coordinate map restricts to each local cone map

Write each vertex \(w\) of \(\Sigma\) as
\[
w=\bar w+a_we_{d+1}.
\]
The global cone-I map is induced by
\[
x_n\longmapsto-\sum_{w\in\Sigma^{(0)}}a_wx_w,
\qquad
x_w\longmapsto x_w.
\tag{20.4}
\]
Restriction to the star of \(\sigma\) kills variables outside that star. Hence (20.4) restricts to
\[
x_n\longmapsto
-\sum_{w\in(\operatorname{st}_\sigma\Sigma)^{(0)}}a_wx_w,
\qquad
x_w\longmapsto x_w
\quad(w\in\operatorname{st}_\sigma\Sigma).
\tag{20.5}
\]
This is the coordinate-elimination formula for the local cone
\(n*\operatorname{st}_\sigma\Sigma\to
\operatorname{st}_\sigma\pi\Sigma\). Consequently the restriction square
\[
\begin{array}{ccc}
A^*(\pi\Sigma)&\xrightarrow{\ T_n\ }&A^*(n*\Sigma)\\
\downarrow\rho_\sigma&&\downarrow\rho_{n*\sigma}\\
A^*(\operatorname{st}_\sigma\pi\Sigma)&
\xrightarrow{\ T_{n,\sigma}\ }&
A^*(\operatorname{st}_{n*\sigma}X)
\end{array}
\tag{20.6}
\]
commutes for every \(\sigma\in\Sigma\). The lower map is the local cone-I isomorphism (20.3), and is the restriction of the global coordinate map.

Thus the following is established:

- **PROVED (local absolute naturality):** the global cone-I coordinate map restricts to the cone-I map on every external star indexed by \(n*\sigma\).
- **PROVED (local star isomorphisms):** each component map in (20.6) is a graded-algebra isomorphism.

### 21.2. Reuse the Ishida/partition-complex comparison: the external Čech nerves match

The quotient and socle work in §§11–14 is already available and is not repeated here:

- §12 gives the explicit multiplicative cone-I coordinate elimination and proves preservation of the irrelevant ideal, socle, and interior-socle truncation.
- §13 identifies that map with the actual right arrow in Lemma 7.5.
- §14 identifies the left arrow with cone I followed by relative cone II and matches the relative north-star with the second summand in the suspension/socle splitting.
- §11 records the Proposition 3.9 identification of the vertex-star restriction kernel with partition-complex homology, and §17 gives the exact kernel-square criterion.

The remaining issue is not to redo the Ishida complex or the ambient socle quotient. It is to use the already established partition/Ishida comparison to identify the **relations among the external-star generators** on the two sides.

Let
\[
F=\{\sigma\in\Sigma:\sigma\notin\Delta\},
\qquad
F_X=\{n*\sigma:\sigma\in F\}.
\]
By §20, \(\sigma\mapsto n*\sigma\) is a bijection \(F\to F_X=X\setminus E_+\). For any finite nonempty family \(\sigma_0,\ldots,\sigma_q\in F\), put
\[
\eta=\sigma_0\cup\cdots\cup\sigma_q.
\]
For the Čech nerve one must use **open stars** (interiors of the closed stars), not intersections of closed stars. Closed stars can overlap even when the union of their indexing faces is not a face, so the corresponding closed-star identity would be false. Write \(\operatorname{ost}_\sigma M\) for the union of relative interiors of faces containing \(\sigma\). Then
\[
\bigcap_{j=0}^q\operatorname{ost}_{\sigma_j}\Sigma
=
\begin{cases}
\operatorname{ost}_{\eta}\Sigma,&\eta\in\Sigma,\\
\varnothing,&\eta\notin\Sigma,
\end{cases}
\]
and on the suspended side
\[
\bigcap_{j=0}^q\operatorname{ost}_{n*\sigma_j}X
=
\begin{cases}
\operatorname{ost}_{n*\eta}X,&\eta\in\Sigma,\\
\varnothing,&\eta\notin\Sigma,
\end{cases}
\quad
\operatorname{st}_{n*\eta}X=n*(\operatorname{st}_{\eta}\Sigma).
\tag{21.8}
\]
If \(\eta\) is a face, it is still outside \(\Delta\), since it contains \(\sigma_0\notin\Delta\). Thus the open-star intersection pattern of the external family is preserved exactly. The corresponding terms in the source partition/Čech complex are the face-ring/stress algebras of the closed stars \(\operatorname{st}_\eta\Sigma\) and \(\operatorname{st}_{n*\eta}X\), respectively.

For each such \(\eta\), the same coordinate-elimination formula as in §12, now restricted to \(\operatorname{st}_\eta\Sigma\), gives a graded-algebra isomorphism
\[
T_{n,\eta}:
\mathcal A^*(\operatorname{st}_{\eta}\pi\Sigma)
\xrightarrow{\sim}
\mathcal A^*(\operatorname{st}_{n*\eta}X).
\tag{21.9}
\]
Because every \(T_{n,\eta}\) is the restriction of the same global coordinate substitution, it commutes with every face-star restriction map. Consequently, it defines a termwise isomorphism of the two external Čech/partition diagrams: the summand indexed by
\(\{\sigma_0,\ldots,\sigma_q\}\) is sent to the summand indexed by
\(\{n*\sigma_0,\ldots,n*\sigma_q\}\), and all alternating restriction differentials commute.

This is precisely where the source's Ishida result is useful. In §3.9 Adiprasito identifies the Čech complex underlying the partition-complex map to homology with the Čech complex associated to the simplicial homology represented by the combinatorial Ishida complex. Proposition 3.9 identifies the ambient vertex-star restriction kernel with the corresponding partition-complex homology. We therefore reuse that established comparison: the task is to verify that the external-star subdiagram above is the restriction of the same partition/Ishida diagram, rather than to construct a second Ishida theory.

### 21.3. Correct source direction: partitioned spaces are restriction images

The map defining the partitioned Weil-dual space has the **restriction direction**, not the sum direction. In the source's §4.8 notation,
\[
\rho_M^{F_M}:
\mathcal B^*(M)\longrightarrow
\bigoplus_{\tau\in F_M}\mathcal A_*(\operatorname{st}_\tau M),
\qquad
F_M=M\setminus E_M,
\tag{21.10}
\]
and the partitioned subspace is
\[
\mathcal B_*(M)|_{\bar E_M}
=\operatorname{im}\rho_M^{F_M}.
\tag{21.11}
\]
This is explicit in the source: the Weil-dual partitioned subspace is the image of the ambient \(\mathcal B^*(M)\) in the direct sum of the external-star stress spaces. The earlier formulation in terms of a sum map from the direct sum of star algebras is withdrawn; it has the arrow reversed and is not the definition of the partitioned space.

The termwise coordinate isomorphisms (21.9) induce, by the face-ring/stress duality, maps
\[
T_{n,\eta,*}:
\mathcal A_*(\operatorname{st}_{\eta}\pi\Sigma)
\xrightarrow{\sim}
\mathcal A_*(\operatorname{st}_{n*\eta}X).
\]
Their direct sum is an isomorphism between the two external-star target spaces. To prove equality of the partitioned images, it remains to show that this direct-sum map carries
\[
\operatorname{im}\rho_{\pi\Sigma}^{F}
\quad\text{onto}\quad
\operatorname{im}\rho_X^{F_X}.
\tag{21.12}
\]
Equivalently, one must identify the kernels of the two ambient restriction maps under the relative cone-II/suspension comparison, or prove directly that the following diagram commutes with the indicated vertical map an isomorphism on the relevant image:
\[
\begin{array}{ccc}
\mathcal B^*(\pi\Sigma)&\xrightarrow{\ \overline C_{\mathrm{II}}\ }&
\mathcal B^{*+1}(X,s*\Sigma)\\
\downarrow\rho_{\pi\Sigma}^{F}&&
\downarrow\rho_{X,\mathrm{rel}}^{F_X}\\
\displaystyle\bigoplus_{\sigma\in F}
\mathcal A_*(\operatorname{st}_{\sigma}\pi\Sigma)&
\xrightarrow{\ \oplus T_{n,\sigma,*}\ }&
\displaystyle\bigoplus_{\sigma\in F}
\mathcal A_*(\operatorname{st}_{n*\sigma}X).
\end{array}
\tag{21.13}
\]
Here \(\overline C_{\mathrm{II}}\) denotes the relative cone-II map on the quotient summand identified in §14, and \(\rho_{X,\mathrm{rel}}^{F_X}\) is the restriction map induced by the relative/absolute Poincaré pairing. The exact construction of this relative restriction map, and its identification with the source's absolute partitioned space for \(E_+\), is part of the remaining proof—not a new definition to be assumed.

The Ishida/partition-complex work now has a precise role. Proposition 3.9 and §3.9 identify the kernel of the full ambient vertex-star restriction map with the corresponding partition-complex/Ishida homology. The open-star Čech comparison in §21.2 gives an explicit chain isomorphism on the external family and all its intersections. What remains is the **relative restriction theorem for this external family**: prove that the kernel of \(\rho_M^{F_M}\) is the cohomology group represented by the corresponding external subdiagram, with the correct relative boundary condition. The full ambient Proposition 3.9 is not enough by itself, because \(F_M\) is a selected external-face family, not the full vertex set.

Once (21.13) is constructed and shown to commute, (21.12) follows immediately by taking images. This is the exact image statement required by the source's definition of the partitioned Weil-dual space. No nonexistent global map \(\mathcal B^*(\pi\Sigma)\to\mathcal B^*(X)\) is asserted; the comparison passes through the relative suspension summand from §14 and its Poincaré-dual restriction map.

**Corrected status:**
- **PROVED (reused):** the source-exact definition of the partitioned subspace as an image of ambient restriction; the ambient Ishida/partition-complex kernel identification; cone-I quotient/socle naturality; relative cone-II summand identification; open-star external Čech diagram and its termwise maps.
- **OPEN:** construct the relative restriction map in (21.13) and prove its compatibility with the source target \(\mathcal B^*(E_+\subset X)\); establish the external-family kernel/cohomology identification with the correct relative boundary condition; then deduce the image equality (21.12).
- **OPEN:** transport the barred \(E_-\) module and complete the iterated \(\Delta_i\), radial railway (5′)–(6′), and §8 induction.

Theorem 9.2 remains OPEN. This corrects the direction of the partitioned-space map and makes the Ishida reuse exact: the remaining task is a relative restriction theorem for the external family, not a reconstruction of the Ishida complex.

**Source check:** Adiprasito §4.8, especially the displayed image map for \(\mathcal B^*(M)|_\Delta\) (PDF pp. 33–34); Proposition 3.9 and §3.9 (PDF pp. 22–23); Lemma 7.5 (PDF p. 63).

## 22. Repository PR audit and index reconciliation

### 22.1. Existing PRs: authoritative dependency chain

The following repository work already exists and should be reused rather than repeated.

| PR | State | Existing result | How this reconstruction uses it |
|---|---|---|---|
| [#1803](https://github.com/fabianleonaressi95/theorem/pull/1803) | merged | Initial source-checked proof roadmap, theorem quantifiers, railway/métro distinctions, socle and cone setup | Baseline proof architecture |
| [#1809](https://github.com/fabianleonaressi95/theorem/pull/1809) | merged | Identifies the right arrow of Lemma 7.5/7.6 as absolute cone I and checks coordinate elimination | Reuse the absolute cone-I map; do not redo it |
| [#1814](https://github.com/fabianleonaressi95/theorem/pull/1814) | merged | Relative cone-II / north-star summand and compatibility with the ambient socle splitting | Reuse the quotient-level relative cone setup |
| [#1817](https://github.com/fabianleonaressi95/theorem/pull/1817) | merged | Earlier face-generator calculation and trace obligation | Historical intermediate only; its naive monomial description is superseded |
| [#1821](https://github.com/fabianleonaressi95/theorem/pull/1821) | merged | Corrects \(\mathcal K\) to the source's restriction kernel into stress spaces and restores the partitioned Weil-dual spaces; gives the source-indexed suspension table | **Controlling correction** for all subsequent module statements |
| [#1828](https://github.com/fabianleonaressi95/theorem/pull/1828) | closed, superseded | Earlier branch containing the restriction-kernel criterion and absolute cone-I star calculation; it became conflicted after main advanced | Historical predecessor; do not merge |\n| [#1835](https://github.com/fabianleonaressi95/theorem/pull/1835) | merged | Rebased proof audit with the source-derived ambient trace normalization in §25 | Historical foundation; exact K-target naturality remained open |
| [#1839](https://github.com/fabianleonaressi95/theorem/pull/1839) | merged | Corrects the source-exact interior-socle quotient, partitioned-space definition, and the two suspension pairs | Controlling source-definition correction; does not close the quotient-level naturality obligations |
| [#1843](https://github.com/fabianleonaressi95/theorem/pull/1843) | merged | Corrects the local/global cone-I distinction and records the ambient quotient gap | Historical audit; superseded by the external Ishida/Čech comparison below |
| [#1845](https://github.com/fabianleonaressi95/theorem/pull/1845) | open draft | Reuses the established Ishida/partition-complex work and constructs the external-star Čech diagram comparison | Current branch; exactness of the restricted relation complex remains open |

The older [#1819](https://github.com/fabianleonaressi95/theorem/pull/1819) is a closed, unmerged trace-normalization branch. Its one-suspension orientation calculation was subsequently carried into the later [#1822](https://github.com/fabianleonaressi95/theorem/pull/1822), but #1822 is also unmerged and is not the controlling branch for the corrected \(\mathcal K\)-module definitions.

### 22.2. Superseded claim that must not return

The assertion in the historical §15 / PR #1817 that \(\mathcal K^*(M,\Delta)\) is simply the monomial ideal generated by faces outside \(\Delta\), with a corresponding north-cone generator identity, was explicitly withdrawn in #1821.

The controlling definition is
\[
\mathcal K^*(M,\Delta)
=\ker\!\left[
\mathcal B^*(M)\longrightarrow
\mathcal B^*(\Delta\subset M)
\right],
\]
where the target is the relevant stress/restriction module. Its Weil-dual partner is the span of the prescribed star subspaces. A face-index calculation can identify the indexing set, but it does not identify the stress subspaces or prove the restriction square. Any use of the old monomial formula as a proof of module transport is invalid.

The corrected combinatorial fact in the current §20 is that for
\[
X=n*\Sigma\cup s*\Sigma,\qquad
Y=(n*\Delta)\cup(s*\Sigma),
\]
the external faces are exactly
\[
X\setminus Y=\{n*\sigma:\sigma\in\Sigma\setminus\Delta\}.
\]
There is one north-cone layer. Section 20 proves the corresponding star-by-star naturality for the **absolute cone-I arrow only**.

### 22.3. Index reconciliation: do not import the unverified rebasing formula

The source statement of Lemma 9.3 uses the original base parameter and the range
\[
k+i\le d/2.
\]
PR #1821 records the corresponding source-indexed degree/exponent table. PR #1822 proposes a different calculation: repeatedly rebase the one-step lemma on each preceding suspension, replacing the dimension parameter by the current suspended dimension and changing the local degree at each step.

That rebasing may be usable only after the projected pair, nested subcomplex, restriction target, and \(\mathcal K\)-module at stage \(r\) have been proved to be exactly the input required at stage \(r-1\). This is not a formal consequence of the dimension shift. The source's \(\Delta_i\) and projection data must be tracked, not replaced by a guessed recursive pair.

Accordingly:
- **SOURCE-VERIFIED:** the direct Lemma-9.3 range \(k+i\le d/2\) and the degree shifts recorded in #1821.
- **CONDITIONAL / NOT YET ADMITTED:** the rebased recurrence and terminal count proposed in #1822.
- **OPEN:** prove the stage-to-stage identification of the projected pairs and restriction-kernel modules before promoting that recurrence to a theorem.

This prevents two different suspension conventions from being silently combined.

### 22.4. Current non-duplicative work plan

The next step is not to repeat the raw Cone-II polynomial calculation. It is to construct the exact source-defined restriction targets and prove their naturality.

1. Write \(\mathcal B^*(\Delta\subset M)\) explicitly for each of the two distinct pairs in Lemma 7.5, including the \(\ker^\circ\) quotient.
2. Use the partition-complex / vertex-star restriction diagrams to construct the maps on these quotient targets.
3. Prove that the target maps commute with Cone I and Cone II, respectively, and that their kernels are exactly the source-defined \(\mathcal K\)-modules.
4. Identify the corresponding partitioned star subspaces as the actual Weil-dual partners under the same restriction maps.
5. Apply the trace normalization of §25 to these identified subspaces, then return to the iterated \(\Delta_i\), radial railway injections and §8 induction.

**Status:** the absolute cone-I star naturality is established in §21. The raw relative Cone-II commutation is recorded in §23, with its limits stated in §24. The exact quotient-target and \(\mathcal K\)-kernel naturality remains OPEN. Theorem 9.2 is not claimed independently proved.
## 23. Relative Cone-II restriction square: one-step naturality

This section proves the local restriction square for the relative north-cone map, in the compatible projected-coordinate model of Lemma 7.6. It is the relative counterpart of the absolute cone-I square in §21. The proof uses the relative-pair restriction map and the stress-space interpretation of Cone lemma II; it does not identify \(\mathcal K\) with a naive monomial ideal.

### 22.1. The relative pairs and the restriction maps

Let
\[
X=\operatorname{susp}\Sigma=n*\Sigma\cup s*\Sigma,
\qquad A=s*\Sigma,
\qquad Y=n*\Delta\cup s*\Sigma,
\]
where \(\Delta\subseteq\Sigma\). Thus \(A\subseteq Y\subseteq X\), and the relative north-cone pair is \((X,A)\), while its restriction to \(Y\) is \((Y,A)\). The latter is precisely the relative cone pair \((n*\Delta,\Delta)\) after removing the common south-cone part.

Write \(R[X,A]\) for the relative face module, realized as
\[
R[X,A]=\ker\bigl(R[X]\longrightarrow R[A]\bigr),
\]
and similarly for \(R[Y,A]\). The inclusion \(Y\subseteq X\), identity on \(A\), induces the natural relative restriction
\[
q_{X,Y}:R[X,A]\longrightarrow R[Y,A].
\]
On the base, write \(q_{\Sigma,\Delta}:R[\Sigma]\to R[\Delta]\) for the ordinary face-ring restriction. These maps are compatible with the same projected coordinate system: the north variable \(x_n\) is retained, and every parameter on \(\Delta\) is the restriction of the corresponding parameter on \(\Sigma\). Hence they descend to the indicated Artinian/stress reductions wherever those reductions are defined.

The ring-side relative cone map is multiplication by the north class:
\[
m_n:R^k[\Sigma]\longrightarrow R^{k+1}[X,A],
\qquad a\longmapsto x_n a.
\]
The two routes agree on every representative:
\[
q_{X,Y}(x_n a)=x_n q_{\Sigma,\Delta}(a).
\tag{23.1}
\]
Therefore the relative face-module square commutes:
\[
\begin{array}{ccc}
R^k[\Sigma]&\xrightarrow{\ m_n\ }&R^{k+1}[X,A]\\
\downarrow q_{\Sigma,\Delta}&&\downarrow q_{X,Y}\\
R^k[\Delta]&\xrightarrow{\ m_n\ }&R^{k+1}[Y,A].
\end{array}
\tag{23.2}
\]
This is an equality of maps, not a dimension comparison.

### 22.2. The same square in the stress convention

Adiprasito's Cone lemma II identifies the relative north-star stress space with the absolute north-star stress space by the partial derivative
\[
\partial_n=\frac{\partial}{\partial x_n}:
\mathcal A_{k+1}(\operatorname{st}^{\circ}_nX)
\xrightarrow{\sim}
\mathcal A_k(\operatorname{st}_nX).
\tag{23.3}
\]
The relative restriction of \((X,A)\) to \((Y,A)\) preserves the north coordinate and is induced by the same quotient/restriction of face variables. On polynomial representatives its compatibility with the Cone-II operator is the identity
\[
q_{X,Y}(\partial_n p)
=
\partial_n(q_{X,Y}p).
\tag{23.4}
\]
Indeed, restriction changes only the coefficients/variables belonging to faces removed by \(Y\subseteq X\), while \(\partial_n\) differentiates only in the retained variable \(x_n\). Equivalently, (22.4) is the dual stress-space form of the ring identity (22.1). Thus the stress square commutes:
\[
\begin{array}{ccc}
\mathcal A_{k+1}(\operatorname{st}^{\circ}_nX)
&\xrightarrow{\ \partial_n\ }&
\mathcal A_k(\operatorname{st}_nX)\\
\downarrow r^{\mathrm{rel}}_{X,Y}
&&\downarrow r^{\mathrm{abs}}_{X,Y}\\
\mathcal A_{k+1}(\operatorname{st}^{\circ}_nY)
&\xrightarrow{\ \partial_n\ }&
\mathcal A_k(\operatorname{st}_nY).
\end{array}
\tag{23.5}
\]
Here \(\operatorname{st}^{\circ}_nY\) is interpreted as the relative star pair \((\operatorname{st}_nY,\operatorname{st}_nY-n)\); because \(Y=n*\Delta\cup A\), its north-relative part is exactly the cone pair over \(\Delta\). The horizontal arrows are the Cone-II isomorphisms of Lemma 3.3, on the source and restricted pair respectively.

The same calculation applies star by star. For every \(\sigma\in\Sigma\setminus\Delta\), the external face is \(n*\sigma\), and
\[
\operatorname{st}_{n*\sigma}X=n*(\operatorname{st}_\sigma\Sigma).
\]
Restricting (22.5) to this star gives the local pair
\[
\bigl(n*\operatorname{st}_\sigma\Sigma,
      \operatorname{st}_\sigma\Sigma\bigr)
\]
and the same partial derivative \(\partial_n\). Hence the local restriction square commutes for every generator of the partitioned star space. Taking spans gives the corresponding star-space transport; no direct-sum assertion is needed.

### 22.3. Limit of the calculation

The commutative squares above are calculations on raw relative face-module/polynomial representatives. They do not yet identify their vertical maps with the source-defined restrictions
\[
\mathcal B^*(M)\longrightarrow\mathcal B^*(\Delta\subset M),
\]
and therefore do not imply an equality of the source-defined \(\mathcal K\)-kernels. In particular, no barred/partitioned Weil-dual transport follows until the exact quotient target and its star restrictions have been constructed.

**Status:** raw polynomial commutation — PROVED under the stated coordinate restrictions; source-defined \(\mathcal K\)-module transport — OPEN; barred/Weil-dual transport — OPEN; trace normalization — OPEN.

## 24. Audit correction: §23 does not yet prove the source's K-module naturality

A source-level comparison exposes a substantive mismatch in the previous §23. Its polynomial calculation (22.1) is valid for the **raw relative face modules** \(R[X,A]\to R[Y,A]\), when the same north variable is retained. The commutation of restriction with \(\partial_n\) is likewise valid at that raw polynomial level. But this is not yet the restriction diagram defining Adiprasito's \(\mathcal K\)-modules.

The source definition in §4.7 is
\[
\mathcal K^*(M,\Delta)
=\ker\!\left[\mathcal B^*(M)\to
\mathcal B^*(\Delta\subset M)\right],
\qquad
\mathcal B^*(\Delta\subset M)
=
\mathcal A^*(\Delta)\Big/
\ker^\circ\!\left[
\mathcal A^*(M)\to
\bigoplus_{v\in M^{(0)}}\mathcal A^*(\operatorname{st}_vM)
\right].
\]
Thus the target is a quotient of the Artinian reduction on \(\Delta\) by the specified interior-socle kernel. It is not simply \(\mathcal A^*(\Delta)\), and a raw relative face-module restriction does not identify it without a separate comparison theorem. The same issue occurs for the barred/Weil-dual spaces: their definition uses the source's partitioned star subspaces, not an arbitrary direct sum of polynomial restrictions.

There is also an indexing error in the earlier §23 setup. Lemma 7.6 states two distinct pairs on the suspension:
\[
(\operatorname{susp}\Sigma,\,
  \operatorname{susp}\Delta\cup s*\Sigma)
\quad\text{and}\quad
(\operatorname{susp}\Sigma,\,n*\Delta),
\]
respectively. The auxiliary pair \(Y=n*\Delta\cup s*\Sigma\) introduced in §23 is not either of these two pairs. Its external-face decomposition cannot be substituted for the source's two module indices.

Consequently, equations (23.1)–(23.5) establish only a **raw relative polynomial/stress commutation calculation under the stated coordinate restrictions**. They do not establish (22.6)–(22.7) for the source-defined \(\mathcal K\)-modules, nor the barred kernel transport. The stronger module-level conclusion previously attached to this raw calculation is withdrawn.

### Correct status after the audit

- **PROVED (raw algebra):** multiplication by the retained variable \(x_n\) commutes with the quotient of polynomial face variables in the raw relative face-module square.
- **PROVED (raw differential identity):** on polynomial representatives for which the restriction map is defined and retains \(x_n\), restriction commutes with \(\partial_n\).
- **SOURCE-VERIFIED:** the actual \(\mathcal K\)-target is the quotient \(\mathcal B^*(\Delta\subset M)\) above; Lemma 7.6 uses the two distinct pairs displayed here.
- **OPEN:** construct the actual source-defined restriction maps for both Lemma-7.6 pairs and the projected base pair, including the \(\ker^\circ\) quotient; prove their compatibility with Cone-II.
- **OPEN:** identify the induced kernels with the exact \(\mathcal K\)-modules in Lemma 7.6; then prove the corresponding barred/partitioned Weil-dual transport.
- **OPEN:** compute the trace normalization and prove the orthogonal-complement identification only after the correct module maps are established.
- **OPEN:** iterate the corrected one-step construction through Lemma 9.3, then discharge the radial railway injections and §8 induction.

This correction supersedes the earlier module-level PROVED labels attached to the raw polynomial calculation. No part of the source-defined \(\mathcal K\)-module transport or Theorem 9.2 is claimed proved by §23.

**Source check:** Adiprasito v4, §3.2 (relative face modules and relative stress spaces), §§3.6–3.7 (cone maps and partition of unity), §4.7 (the exact \(\mathcal B^*(\Delta\subset M)\) quotient and \(\mathcal K\)-kernel), and Lemma 7.6 (the two distinct suspension pairs).

## 25. Trace normalization from the relative face-ring/stress duality

This section replaces the unsupported orientation-only argument in the historical PR #1819 trace note. The relevant pairing is not an arbitrary product pairing on two copies of the Artinian reduction. It is the canonical perfect pairing between the absolute and relative reductions of the north cone, as in Proposition 3.12, induced by the face-module/stress-space duality of §3.2.

### 25.1. The actual Poincaré pair

Put
\[
M=n*\Sigma,\qquad \partial M=\Sigma,\qquad
M^\circ=(M,\Sigma).
\]
Here \(\dim M=d\) and the realization is in \(\mathbb R^{d+1}\). Proposition 3.12, with its dimension parameter shifted from \(d\) to \(d+1\), gives the perfect pairing
\[
\mathcal B^q(M)\times
\mathcal B^{d+1-q}(M^\circ)
\longrightarrow
\mathcal B^{d+1}(M^\circ)\cong\mathbb R.
\tag{25.1}
\]
For the degrees in Lemma 7.5, this is the pairing
\[
\mathcal B^{d-k}(M)\times
\mathcal B^{k+1}(M^\circ)
\longrightarrow\mathbb R.
\tag{25.2}
\]
Thus the lower-right absolute cone term and lower-left relative cone term in the source diagram are precisely the two sides of the manifold-with-boundary Poincaré pairing. They are not two copies of one absolute Poincaré algebra.

### 25.2. Exact adjointness of multiplication and the Cone-II differential

The relative face module and relative stress module are paired by the differential action. In the notation of §3.2, this pairing is perfect after Artinian reduction. The Cone-II map on face classes is
\[
m_n:A^k(M)\longrightarrow A^{k+1}(M^\circ),
\qquad f\longmapsto x_n f,
\]
and the dual Cone-II map on stresses is
\[
\partial_n:A_{k+1}(M^\circ)\longrightarrow A_k(M),
\qquad \tau\longmapsto\frac{\partial\tau}{\partial x_n}.
\]
By the defining multiplication/differential action, these maps are adjoint:
\[
\boxed{
\langle x_n f,\tau\rangle_{M^\circ}
=
\langle f,\partial_n\tau\rangle_M.
}
\tag{25.3}
\]
Here \(f\) is an absolute face class and \(\tau\) a relative stress. This is an exact identity, with scalar \(+1\): it is the defining adjointness of multiplication and the dual differential action, not an orientation guess. It is the pairing-level content of Cone lemma II.

Let
\[
C:A^*(\pi\Sigma)\xrightarrow{\sim}A^*(M)
\]
be the absolute Cone-I coordinate isomorphism in Lemma 7.5, and let \(C^\vee\) be its induced dual map on stress spaces. Since \(C\) is induced by the same projected coordinate system, the dual map is its transpose under the canonical face-ring/stress pairing. Therefore
\[
\langle C(b),\eta\rangle_M
=
\langle b,C^\vee(\eta)\rangle_{\pi\Sigma}.
\tag{25.4}
\]
The left vertical map of Lemma 7.5 is
\[
F=x_n\circ C:
A^k(\pi\Sigma)\longrightarrow A^{k+1}(M^\circ),
\]
and the right vertical map is the multiplicative Cone-I isomorphism
\[
G=C:A^{d-k}(\pi\Sigma)\longrightarrow A^{d-k}(M).
\]
For \(a\in A^k(\pi\Sigma)\) and \(b\in A^{d-k}(\pi\Sigma)\), multiplicativity of \(C\) gives
\[
F(a)G(b)=x_n C(a)C(b)=x_n C(ab).
\]
The product \(ab\) is in the top degree \(d\) of the projected sphere algebra. It is enough to compare the two trace functionals on its facet-monomial generators. For each facet \(\sigma\) of \(\Sigma\), the corresponding relative top generator is \(x_nx_\sigma\), supported on the north-cone facet \(n*\sigma\). With the cone orientation \(\partial[n*\Sigma]=[\Sigma]\), its oriented coefficient agrees with that of \(x_\sigma\) on the base. The coordinate determinant identity (25.7) shows that the geometric normalization contributes no additional factor. By linearity,
\[
\boxed{
\deg_{M^\circ}\!\big(F(a)G(b)\big)
=
\deg_{\pi\Sigma}(ab).
}
\tag{25.5}
\]
Thus the trace scalar is exactly \(+1\) for coherent orientations. Reversing the relative fundamental class changes it to \(-1\), still a nonzero scalar. The factor is independent of \(a\), \(b\), and the degree.


### 25.3. Independent top-dimensional orientation check

The same normalization can be checked on the top-dimensional generators. Choose the ambient orientation using the ordered basis \((n,e_1,\ldots,e_d)\), where \(e_1,\ldots,e_d\) gives the projected-base orientation, and write each base vertex as
\[
w_j=(a_j,\bar w_j)
\]
in this ordered basis. For every facet \(\sigma=[w_1,\ldots,w_d]\) of \(\Sigma\),
\[
\det_{(n,e_1,\ldots,e_d)}(n,w_1,\ldots,w_d)
=
\det_{(e_1,\ldots,e_d)}(\bar w_1,\ldots,\bar w_d),
\tag{25.7}
\]
where the right-hand determinant is the projected coordinate determinant. Equivalently, if one insists on the standard ambient order \((e_1,\ldots,e_d,n)\), a fixed factor \((-1)^d\) appears; it is absorbed by the same global orientation convention, not by a face-dependent Jacobian.

The cone orientation is chosen so that
\[
\partial[n*\Sigma]=[\Sigma].
\]
Thus the oriented top-face coefficient in the relative north cone is the same as the corresponding coefficient in the projected base. Equation (25.7) confirms that the coordinate realization introduces no additional Jacobian factor. This is consistent with the canonical adjointness calculation (25.3), which is the primary proof of the trace scalar.

### 25.4. What this proves for Hall–Laman, and what it does not

- **PROVED (ambient pairing normalization):** the relative Cone-II map and the dual absolute Cone-I map are compatible with the canonical relative/absolute Poincaré pairing; the scalar is \(+1\) for coherent orientations, and in any orientation convention it is nonzero.
- **PROVED (formal orthogonal transport):** once a subspace \(I\) is actually carried to the designated target subspace by the source-defined module maps, (25.3) implies that its orthogonal complement is carried to the corresponding orthogonal complement. This follows from the transported-pairing identity (25.5) and perfectness of (25.1), not from a dimension count.
- **OPEN (restriction targets):** identify the vertical maps on the exact source-defined targets \(\mathcal B^*(\Delta\subset M)\) for both distinct pairs in Lemma 7.5, including the \(\ker^\circ\) quotient, as required by §24.
- **OPEN (the \(\mathcal K\)-subspaces):** prove that those target maps carry the exact restriction kernels to the corresponding \(\mathcal K\)-modules. The trace identity does not supply this missing module naturality.
- **OPEN (barred spaces):** identify the partitioned star subspaces as the actual Weil-dual/orthogonal partners under the same restriction maps. The face-index bijection in §20 and the absolute star calculation in §21 do not alone prove this.
- **OPEN:** iterate these identifications through the actual \(\Delta_i\) of Lemma 9.3, then prove the radial railway injections and §8 induction.

**Correction to historical work:** the trace assertion in PR #1819, which inferred the scalar solely from an oriented north-cone fundamental class and a guessed product representative, is not used as a proof. Equations (25.1)–(25.5) give the correct source-based normalization through the relative face-ring/stress duality. This closes the ambient pairing normalization only; it does not retroactively close the source-defined \(\mathcal K\)-restriction squares.

**Source locations:** Adiprasito v4, §3.2, relative face-module/stress pairing, PDF lines 516–540; Cone lemmas I–II, lines 614–634; Proposition 3.12, lines 986–1017; Lemma 7.5, lines 2537–2571.




## 26. Source-exact restriction targets and the two Hall–Laman modules

This section replaces the previous §26 in full. The earlier attempt incorrectly replaced the source's \(\ker^\circ\)-denominator by the image of that kernel under an assumed restriction map. The source does **not** make that replacement. It also incorrectly stated that the auxiliary pair \(n*\Delta\cup s*\Sigma\) was neither of the pairs in the suspension lemma: it is exactly the first pair.

### 26.1. Exact source definitions

For a rational manifold \(M\), the source defines
\[
\mathcal K^*(M,\Delta)
:=
\ker\!\left[
\mathcal B^*(M)\longrightarrow
\mathcal B^*(\Delta\subset M)
\right],
\tag{26.1}
\]
where the target is written in the source as
\[
\boxed{
\mathcal B^*(\Delta\subset M)
:=
\frac{\mathcal A^*(\Delta)}
{\ker^\circ\!\left[
\mathcal A^*(M)\longrightarrow
\displaystyle\bigoplus_{v\in M^{(0)}}
\mathcal A^*(\operatorname{st}_vM)
\right]}.
}
\tag{26.2}
\]
Here \(\mathcal B^*(M)\) is the face ring modulo the Artinian reduction and the interior socle. Formula (26.2) is reproduced in the source's own quotient notation. In particular, this reconstruction does **not** replace its denominator by
\(\rho_{M,\Delta}(\ker^\circ(\cdots))\), nor does it posit a new map \(\rho_{M,\Delta}\) to manufacture such an image. Any concrete realization of (26.2) as a quotient of a subspace of \(\mathcal A^*(\Delta)\) must respect the source's definition and be proved separately.

The source's partitioned (Weil-dual) subspace is the stress-space object
\[
\boxed{
\mathcal B_*(M)|_{\bar\Delta}
:=
\left\langle
\mathcal A_*(\operatorname{st}_\sigma M):
\sigma\in M,\ \sigma\notin\Delta
\right\rangle
\subseteq\mathcal B_*(M).
}
\tag{26.3}
\]
It is the image of the ambient restriction map
\[
\rho_M^{M\setminus\Delta}:\mathcal B^*(M)\longrightarrow
\bigoplus_{\substack{\sigma\in M\\\sigma\notin\Delta}}
\mathcal A_*(\operatorname{st}_\sigma M),
\qquad
\mathcal B_*(M)|_{\bar\Delta}
=\operatorname{im}\rho_M^{M\setminus\Delta}.
\tag{26.4}
\]
Thus the domain is the ambient cohomological quotient \(\mathcal B^*(M)\), while the target and image are in the Weil-dual stress spaces. It is not a span of cohomological star algebras inside \(\mathcal B^*(M)\), nor a direct sum of independently chosen polynomial restrictions.

### 26.2. The two pairs in the suspension lemma

Put
\[
X=\operatorname{susp}\Sigma=n*\Sigma\cup s*\Sigma.
\]
The source's two statements are, respectively, for
\[
E_+:=\operatorname{susp}\Delta\cup s*\Sigma,
\qquad
E_-:=n*\Delta.
\tag{26.5}
\]
The first is the unbarred module
\[
\mathcal K^{k+1}(X,E_+),
\]
and the second is its barred/Weil-dual counterpart
\[
\overline{\mathcal K}^{\,k+1}(X,E_-).
\]
On the projected base, the corresponding pair is \((\pi\Sigma,\pi\Delta)\), with the unbarred and barred modules matched in the same order. This distinction is visible in the original statement: the first pair carries \(\mathcal K\), the second carries \(\overline{\mathcal K}\).

A useful set identity, which corrects the previous §26, is
\[
\operatorname{susp}\Delta\cup s*\Sigma
=(n*\Delta\cup s*\Delta)\cup s*\Sigma
=n*\Delta\cup s*\Sigma.
\tag{26.6}
\]
Therefore the auxiliary pair \(Y=n*\Delta\cup s*\Sigma\) used in §§20–23 is **exactly \(E_+\)**, not a third pair. The other pair \(E_-=n*\Delta\) is distinct. The external-face calculation in §20 is consequently the correct indexing calculation for the unbarred \(E_+\)-side.

### 26.3. What the existing cone calculations establish

For \(E_+\), the face calculation in §20 gives
\[
X\setminus E_+
=\{n*\sigma:\sigma\in\Sigma\setminus\Delta\},
\qquad
\operatorname{st}_{n*\sigma}X
=n*(\operatorname{st}_\sigma\Sigma).
\tag{26.7}
\]
Thus the indexing faces for the partitioned subspace correspond bijectively under
\(\sigma\mapsto n*\sigma\). The absolute cone-I star calculation in §21 verifies the corresponding local coordinate map on the face-ring side, and its stress-dual map on the Weil-dual side.

The source-exact partitioned object is not a span of the cohomological star algebras inside \(\mathcal B^*(M)\). It is the **stress-space image**
\[
\boxed{
\mathcal B_*(X)|_{\bar E_+}
=
\operatorname{im}\rho_X^{F_X},
\qquad
\rho_X^{F_X}:\mathcal B^*(X)
\longrightarrow
\bigoplus_{\tau\in F_X}\mathcal A_*(\operatorname{st}_\tau X),
\quad F_X=X\setminus E_+.
}
\tag{26.8}
\]
This is the Weil-dual partitioned subspace in §4.8. The maps on the local cohomological star algebras induce the corresponding maps on their stress duals; equality of the local star algebras alone does not establish equality of the global restriction images.

Accordingly, the remaining unbarred assertion is
\[
(\oplus_{\sigma\in F}T_{n,\sigma,*})
\bigl(\operatorname{im}\rho_{\pi\Sigma}^{F}\bigr)
=
\operatorname{im}\rho_X^{F_X},
\qquad
F=\Sigma\setminus\Delta,\quad F_X=X\setminus E_+.
\tag{26.9}
\]
One must prove that the local stress-dual maps assemble into the relative restriction square of §21.3 and that the relative target is the source's \(\mathcal B_*(X)|_{E_+}\). The star-by-star coordinate identity is the local component of this assertion, not a substitute for checking the quotient and the image.

For the \(E_-\)-side, the external faces are indexed by
\[
X\setminus E_-=
\{\tau\in X:\tau\notin n*\Delta\}.
\tag{26.10}
\]
This is not the north-cone-only family in (26.7). Its partitioned stress-space image must be checked using the source's barred module and the actual star maps for this complementary indexing set. The §21 north-cone star calculation does not prove that second equality.

### 26.4. The exact quotient/naturality obligations

The one-step argument now has four distinct algebraic checks:

1. **Interior-socle descent.** Show that the cone maps preserve the source-defined interior-socle subspaces, so they induce maps on \(\mathcal B^*(M)\) and on the target (26.2).
2. **Unbarred restriction kernel.** Show that the induced maps make the restriction square for (26.1) commute. If both vertical maps are isomorphisms, the formal kernel argument in §19 then gives transport of \(\mathcal K^*(X,E_+)\).
3. **Unbarred partitioned stress image.** Complete (26.9), including the quotient by interior socle and the relative restriction map. The star-index bijection and local cone-I calculation are already established in §§20–21, but the global image equality is not yet established.
4. **Barred partner.** Independently prove the corresponding image/orthogonal-complement transport for \(\overline{\mathcal K}^{\,*}(X,E_-)\). It cannot be inferred by replacing \(E_-\) with \(E_+\), or by using the north-cone-only indexing from (26.7).

The trace normalization in §25 supplies the ambient nonzero pairing scalar. It does not imply any of these restriction-image equalities. In particular, adjointness of multiplication by \(x_n\) and \(\partial_n\) identifies dual maps, but does not by itself construct the selected-family relative restriction map or identify its image with the absolute partitioned stress space.

**Status after corrected §26**
- **SOURCE-VERIFIED:** (26.1)–(26.4), including the exact \(\ker^\circ\)-denominator and the partitioned image definition.
- **PROVED COMBINATORIALLY:** (26.6)–(26.7), including that \(Y=E_+\) and the north-cone external-face bijection.
- **PROVED LOCALLY:** absolute cone-I coordinate naturality on each star in the \(E_+\)-partitioned family, as in §21.
- **OPEN:** descent through the interior-socle quotient and the global image equality (26.8).
- **OPEN:** the restriction square inducing the exact unbarred \(\mathcal K\)-kernel map.
- **OPEN:** the independent barred/Weil-dual transport for \(E_-=n*\Delta\).
- **OPEN:** iteration through the actual \(\Delta_i\), the radial railway injections (5′)–(6′), and the §8 induction. Theorem 9.2 is not claimed independently proved.

**Source check:** Adiprasito, *Combinatorial Lefschetz theorems beyond positivity*, §4.8, PDF pp. 32–33 (definitions of \(\mathcal K\), \(\mathcal B^*(\Delta\subset M)\), and partitioned spaces), and Lemma 7.5, PDF p. 63. In the earlier v4 draft used elsewhere in this audit, numbering may differ; the mathematical pairs and symbols must be matched by statement, not by lemma number alone.


## 27. Exact Čech obstruction for the external restriction image

This section isolates the precise gluing statement needed in §21.3. It is a finite-dimensional criterion; it does not assume the relative restriction theorem that remains to be proved.

Let \(F\) be the selected external-face family in a simplicial complex \(M\), equipped with a fixed total order. For a nonempty finite index set \(I=\{\sigma_0,\ldots,\sigma_q\}\subseteq F\), put
\[
\eta_I=\bigcup_{\sigma\in I}\sigma.
\]
If \(\eta_I\) is a face, the open-star intersection identity gives
\[
U_I:=\bigcap_{\sigma\in I}\operatorname{ost}_\sigma M
=\operatorname{ost}_{\eta_I}M,
\qquad
W_I:=\mathcal A_*(\operatorname{st}_{\eta_I}M).
\]
If \(\eta_I\) is not a face, set \(U_I=\varnothing\) and \(W_I=0\). The restriction maps between star stress spaces define the alternating Čech differential
\[
\delta^q:C^q_F(M)\longrightarrow C^{q+1}_F(M),
\qquad
C^q_F(M):=
\bigoplus_{\substack{I\subseteq F,\ |I|=q+1\\ \eta_I\in M}}W_I.
\]
In degree zero,
\[
C^0_F(M)=\bigoplus_{\sigma\in F}\mathcal A_*(\operatorname{st}_\sigma M),
\qquad
C^1_F(M)=
\bigoplus_{\substack{\sigma,\tau\in F,\ \sigma<\tau\\
\sigma\cup\tau\in M}}
\mathcal A_*(\operatorname{st}_{\sigma\cup\tau}M).
\]
The ambient restriction map is the augmentation
\[
\rho_M^F:\mathcal B^*(M)\longrightarrow C^0_F(M).
\]
Functoriality of restriction gives the necessary identity
\[
\delta^0\circ\rho_M^F=0.
\]
Hence the quotient
\[
\mathfrak D_F(M):=
\ker(\delta^0:C^0_F(M)\to C^1_F(M))
\big/
\operatorname{im}\rho_M^F
\tag{27.1}
\]
is well-defined. It is the **degree-zero gluing defect**: compatible local external-star stresses that do not arise by restricting a global ambient class.

The source-defined partitioned stress image is exactly the compatible-local-stress space if and only if
\[
\boxed{\mathfrak D_F(M)=0.}
\tag{27.2}
\]
Indeed, \(\operatorname{im}\rho_M^F\subseteq\ker\delta^0\) follows from the displayed functoriality identity, and equality is equivalent to the vanishing of the quotient (27.1). This proves the criterion without assuming any Čech-acyclicity theorem.

For the north-cone correspondence \(P(\sigma)=n*\sigma\), the termwise maps \(T_{n,\eta,*}\) from §21.2 commute with all star restrictions. They therefore induce an isomorphism of the unaugmented Čech complexes \(C^\bullet_F(\pi\Sigma)\) and \(C^\bullet_{F_X}(X)\), and in particular an isomorphism of their degree-zero cocycle spaces. This fact alone does **not** transport the partitioned images: one must additionally prove that the ambient augmentations commute,
\[
\left(\bigoplus_{\sigma\in F}T_{n,\sigma,*}\right)
\circ\rho_{\pi\Sigma}^{F}
=
\rho_{X,\mathrm{rel}}^{F_X}
\circ\overline C_{\mathrm{II}},
\tag{27.3}
\]
with \(\rho_{X,\mathrm{rel}}^{F_X}\) constructed from the relative/absolute Poincaré pairing and identified with the source's absolute partitioned stress image for \(E_+\).

Thus there are two logically separate obligations:
1. construct the relative augmentation and prove (27.3);
2. if one wants to identify the image with all compatible local stresses, prove \(\mathfrak D_F(\pi\Sigma)=0\) and the corresponding relative vanishing on \(X\).

Equation (25.3), the adjointness of multiplication by \(x_n\) and \(\partial_n\), supplies the local duality needed to define candidate component maps. It does not prove (27.3), nor does it force the gluing defect (27.1) to vanish.

**Status:** the Čech complex, the inclusion \(\operatorname{im}\rho\subseteq\ker\delta^0\), and the equivalence (27.2) are **PROVED FORMALLY**. The vanishing of the external gluing defect and the relative augmentation identity (27.3) are **OPEN**. Consequently the image equality in (21.12)/(26.9), the barred \(E_-\) transport, and the subsequent railway/§8 induction remain **OPEN**. Theorem 9.2 is not claimed proved.


## 28. Exact finite-matrix audit for the relative augmentation square

This section turns (27.3) into a reproducible finite-dimensional test without declaring the still-unknown relative augmentation to exist. It is an audit specification, not a proof of the source-specific square.

Fix a degree and finite bases of the four spaces in (27.3):
- (B_0=\mathcal B^*(\pi\Sigma)), the base ambient quotient;
- (B_1=\mathcal B^{*+1}(X,s*\Sigma)), the relative suspension summand;
- (C_0=C_F^0(\pi\Sigma)), the direct sum of base external-star stress spaces;
- (C_1=C_{F_X}^0(X)), the direct sum of suspended external-star stress spaces.

Write the matrices of the *source-defined* maps as
\[
R_0:B_0\to C_0,\qquad
C_{II}:B_0\to B_1,\qquad
T:C_0\to C_1,\qquad
R_1:B_1\to C_1.
\]
The desired square is exactly
\[
\boxed{T R_0=R_1 C_{II}.}\tag{28.1}
\]
No map may be defined by setting (R_1:=T R_0 C_{II}^{-1}): that would assume the desired identity and would not identify the source's relative restriction map.

### 28.1. Columnwise certificate

Choose basis vectors (e_1,\ldots,e_m) of (B_0). Equality (28.1) holds if and only if the (m) exact column identities
\[
T(R_0e_j)=R_1(C_{II}e_j),\qquad 1\le j\le m,
\tag{28.2}
\]
hold. Thus a certificate consists of:
1. the source-derived basis and coordinate convention for each of the four spaces;
2. exact matrices for (R_0,C_{II},T,R_1), with coefficient field stated;
3. the zero matrix (D:=TR_0-R_1C_{II}), together with its dimensions and exact rank (0).

A floating-point residual, equality of dimensions, equality of ranks of the two augmentation maps, or a numerical comparison of images is not a certificate of (28.1).

### 28.2. Image consequence, with hypotheses exposed

If (28.1) is established and (C_{II}) is surjective, then
\[
T(\operatorname{im}R_0)
=T R_0(B_0)
=R_1 C_{II}(B_0)
=R_1(B_1)
=\operatorname{im}R_1.
\tag{28.3}
\]
Surjectivity of (C_{II}) is therefore an explicit additional hypothesis for this image conclusion; it must not be inferred merely from the name “relative Cone-II”. If (C_{II}) is only an isomorphism onto the identified relative summand, the target (B_1) in this paragraph must be that summand, not the whole relative module.

Conversely, equality of the two images in (28.3) does not imply the square (28.1): it loses the pointwise correspondence between ambient classes. The square is the stronger, source-required naturality statement.

### 28.3. Pairing-dual construction that must be checked

The source pairing identifies stress maps as duals of face-module maps only after the relevant pairings are perfect and the domains/codomains have been fixed. In chosen bases, let (P_0,P_1) be the matrices of the base and relative perfect pairings. If (C_{II}^{\mathrm{face}}:V_0\to V_1) is the face-side Cone-II map, its stress adjoint (C_{II}^{\mathrm{stress}}:V_1^*\to V_0^*) must satisfy
\[
P_1 C_{II}^{\mathrm{face}}
=(C_{II}^{\mathrm{stress}})^t P_0
\tag{28.4}
\]
with the pairing matrices oriented according to the displayed domains. This is the matrix form of (25.3). It constructs the dual of the *given* face map; it does not by itself identify that dual with the selected-family relative augmentation (R_1). That final identification requires checking each external-star restriction component and the quotient by the interior socle.

### 28.4. Required audit record and status

The next executable audit must record, for each degree:
- dimensions and exact coefficient field of (B_0,B_1,C_0,C_1);
- bases induced by the source's face/stress pairing and the actual external-face order;
- exact matrices (R_0,C_{II},T,R_1);
- (operatorname{rank}(TR_0-R_1C_{II})), computed exactly;
- the rank and image of (C_{II}), so the use of (28.3) is justified;
- the induced check on the interior-socle quotient, not just on unreduced face modules.

**Current status: OPEN.** The repository currently records the abstract maps and the adjointness identity (25.3), but does not yet supply these source-derived finite bases and matrices for the relative external family. Therefore no exact matrix test has been run and no commutativity claim is made. The next mathematical input needed is the explicit basis-level realization of the relative quotient and its restriction components from Adiprasito's definitions; only then can the rank-zero certificate be computed. Theorem 9.2 remains OPEN.


## 29. Exact relative-envelope calibration: the disk cone over C4

The repository already contains an executable rational audit in
`scripts/audits/adiprasipto_c4_cone_disk_envelope.py`. It gives a useful
basis-level calibration for the restriction/extension convention in §28,
but it is **not** the relative Cone-II square (27.3).

Let (C_4) be the four-cycle with vertices (0,1,2,3), and let
(E=C_4*\{a\}) be its simplicial cone, with apex (a=4). The four
triangles are ((0,1,a),(1,2,a),(2,3,a),(3,0,a)). The exact combinatorial
checks give
[
f(E)=(5,8,4),\qquad \partial E=C_4,\qquad \chi(E)=1.
]
The vertex and edge links in the script certify that (E) is a PL
2-manifold with boundary; each of its four triangles has rank three in the
specified rational realization in (mathbb Q^3).

### 29.1. Exact stress bases and the induced map

Use the degree-two monomial order specified in the script: first the vertex
squares, then the edges. For (E), the relation matrix has shape (15\times13)
and exact rank (12), so its geometric stress kernel is one-dimensional.
For (C_4), the restricted relation matrix has shape (8\times8) and exact
rank (7), also giving a one-dimensional stress kernel.

In those declared coordinate orders the exact basis vectors are
[
s_E=(0,0,0,0,0,1,1,1,1,0,0,0,0)^t,
\qquad
s_{C_4}=(0,0,0,0,1,1,1,1)^t.
]
The four nonzero coordinates are precisely the four boundary edges.
Extension by zero sends (s_{C_4}) to (s_E), and restriction sends
(s_E) back to (s_{C_4}). Thus the stress-side restriction/extension
map is represented by the (1\times1) matrix ([1]), an exact
isomorphism. The script checks the relation-kernel equations over
(mathbb Q), not by floating-point tolerance.

### 29.2. What this calibrates—and what it does not

This is an **EXACT_CERTIFICATE** for one explicit PL disk envelope and its
degree-two stress map. It confirms the coordinate convention that the
stress map is dual to restriction on the Artinian face-module side. It is
also a useful regression fixture for any later implementation of the
relative restriction matrices.

It does **not** provide the four spaces (B_0,B_1,C_0,C_1) of §28 for
Adiprasito's suspension pair, does not identify a source-defined Cone-II
map (C_{II}), and does not establish (27.3), the external Čech
augmentation, or the hereditary railway conditions. In particular, the
rank-one disk calculation must not be relabelled as a proof of the
general relative augmentation identity.

**Next exact task:** use the disk fixture to test the orientation and
basis conventions of the stress/face pairing, then construct the
suspension-relative bases from the source definitions independently.
Only after those bases exist should the audit form
(D=TR_0-R_1C_{II}) and test whether (\operatorname{rank}_{mathbb Q}D=0).

**Status:** disk envelope and its degree-two stress isomorphism —
**EXACT_CERTIFICATE** (existing executable audit); relative Cone-II
augmentation and Theorem 9.2 — **OPEN**.


## 30. Source-defined relative bases: Cone Lemma II on the C4 disk

The primary source fixes the relevant map in §3.6, Lemma 3.3 (Cone Lemma II): for a vertex (a),
[
x_a:mathcal A^{k+1}(operatorname{st}^{\circ}_a E)
\xrightarrow{\sim}
mathcal A^k(\operatorname{st}_a E),
]
where on the geometric stress side (x_a) acts as the partial derivative
\(\partial/\partial x_a\). The face-ring-side map is its Weil-dual multiplication map. This is the source-defined local map; it is not the global relative augmentation square (27.3).

For (E=C_4*\{a\}), one has
\[
\operatorname{st}_a E=E,\qquad
\operatorname{st}^{\circ}_a E=(E,E-a)=(E,C_4).
\]
The relative face module is therefore the source-defined module
\[
\mathbb Q[(E,C_4)]
=I_{C_4}/I_E,
\]
and is generated in degree one by (x_a). Use the proper rational coordinates already fixed in the C4 disk audit:
\[
\theta_1=x_0-x_2,\quad
\theta_2=x_1-x_3,\quad
\theta_3=x_a.
\]

### 30.1. Exact quotient bases

In degree one, the absolute Artinian reduction has presentation matrix
\[
L_1=
\begin{pmatrix}
1&0&-1&0&0\\
0&1&0&-1&0\\
0&0&0&0&1
\end{pmatrix},
\]
with column order \((x_0,x_1,x_2,x_3,x_a)\). Its rank is 3; choosing the free columns gives
\[
\mathcal A^1(E)=
\langle[x_2],[x_3]\rangle_{\mathbb Q}.
\]

In degree two, the relative monomial order is
\[
(x_a^2,x_ax_0,x_ax_1,x_ax_2,x_ax_3).
\]
The relative relation matrix is
\[
L_{2,\mathrm{rel}}=
\begin{pmatrix}
0&1&0&-1&0\\
0&0&1&0&-1\\
1&0&0&0&0
\end{pmatrix}.
\]
It also has rank 3, and hence
\[
\mathcal A^2(E,C_4)=
\langle[x_ax_2],[x_ax_3]\rangle_{\mathbb Q}.
\]

### 30.2. The exact Cone-II matrix

Multiplication by (x_a) sends the selected absolute basis to the relative basis:
\[
[x_2]\mapsto[x_ax_2],\qquad
[x_3]\mapsto[x_ax_3].
\]
Thus its exact matrix is
\[
[M_{x_a}]=
\begin{pmatrix}1&0\\0&1\end{pmatrix}.
\]
It is an isomorphism. Under the perfect Weil pairings, the dual stress-side map is the partial derivative
\(\partial/\partial x_a\), and its matrix in the dual bases is also (I_2). This verifies both the basis orientation and the relative/absolute degree shift in the source's Cone Lemma II for this explicit disk.

The audit is executable in `scripts/audits/adiprasipto_c4_cone_disk_envelope.py`; it checks the two rank-three relation matrices, the two quotient dimensions, the stated free-column bases, and the identity multiplication matrix over \(\mathbb Q\).

### 30.3. Scope boundary

This closes the local Cone-II basis calculation for the pair \((E,C_4)\). It does not establish the iterated suspension statement of Lemma 9.3 for a general manifold: in particular, it does not identify the barred Hall–Laman subspaces after quotienting by the interior socle, nor does it prove the railway homology injections (5′)–(6′). The general Lemma 9.3 transport and Theorem 9.2 therefore remain **OPEN**.

**Status:** local Cone Lemma II on the C4 disk — **EXACT_CERTIFICATE**; global suspension-relative transport — **OPEN**.


## 31. Exact degree-one vertex-star kernel on the 4x3 torus

This section computes the degree-one part of the source denominator
\(\ker^\circ[\mathcal A^*(M)\to\bigoplus_v\mathcal A^*(\operatorname{st}_vM)]\)
for the already-used rational 4x3 toroidal triangulation. It does not claim the higher-degree denominator or the relative suspension square.

Let the 12 vertices be \(v_j,u_j,w_j\), \(j\in\mathbb Z/4\), in the order already fixed by the exact Artinian audits. The three global l.s.o.p. rows are
\[
\Theta=
\begin{pmatrix}
1&0&-1&0&1&2&3&4&5&6&7&8\\
0&1&0&-1&1&4&9&16&25&36&49&64\\
0&0&0&0&1&1&1&1&1&1&1&1
\end{pmatrix}.
\]
Thus \(\operatorname{rank}\Theta=3\) and \(\dim\mathcal A^1(M)=9\).

For each vertex \(p\), the closed star has seven vertices (the vertex and its six neighbors in this triangulation). In degree one, its local Artinian quotient is the vector space on those seven variables modulo the restrictions of the three rows of \(\Theta\). Introduce three independent local coefficients \(\lambda_{p,1},\lambda_{p,2},\lambda_{p,3}\) for each star. The simultaneous kernel condition is the existence of these coefficients such that
\[
x_j=\sum_{r=1}^3\lambda_{p,r}\Theta_{rj}
\quad\text{for every }p\text{ and every }j\in V(\operatorname{st}_pM).
\]
Eliminating the 36 local coefficients gives a rational constraint matrix \(C\) on \(x\in\mathbb Q^{12}\). The exact audit obtains
\[
\operatorname{rank}C=9,\qquad
\dim\ker C=3,\qquad
\ker C=\operatorname{row}(\Theta).
\]
The last equality is checked by exact rank comparison of the two three-dimensional subspaces, and by \(C\Theta^T=0\). Therefore the simultaneous star kernel in the global Artinian quotient is
\[
\boxed{\ker^\circ_1=0.}
\]

For the induced \(C_4\) on \(v_0,v_1,v_2,v_3\), the restricted l.s.o.p. has rank two, so \(\dim\mathcal A^1(C_4)=2\). In the global quotient basis
\[
([x_{v_2}],[x_{v_3}],[x_{u_0}],\ldots,[x_{w_3}])
\]
and target basis \(([x_{v_2}],[x_{v_3}])\), the restriction is exactly
\[
R=
\begin{pmatrix}
1&0&0&0&0&0&0&0&0\\
0&1&0&0&0&0&0&0&0
\end{pmatrix}.
\]
Consequently \(\operatorname{rank}R=2\) and \(\dim\ker R=7\). Since \(\ker^\circ_1=0\), quotienting this degree-one target by the source denominator does not change it.

**Reproduction:** `python scripts/audits/adiprasipto_torus_c4_vertex_star_kernel.py` (SymPy; exact arithmetic over \(\mathbb Q\)). The workflow `.github/workflows/adiprasipto-torus-c4-vertex-star-kernel.yml` runs this audit on pull requests.

**Scope and status:** degree-one simultaneous vertex-star kernel on this particular toroidal realization — **EXACT_CERTIFICATE**. This does not compute \(\ker^\circ\) in all degrees, does not identify the relative target map in (26.2), and does not prove either augmentation identity (27.3)/(28.1). The barred \(E_-\) transport, iterated Lemma 9.3, railway injections (5′)–(6′), §8 induction, and Theorem 9.2 remain **OPEN**.


## 32. Exact degree-two vertex-star kernel on the 4x3 torus

The degree-two extension uses the **actual closed simplicial star**, not the induced subcomplex on its seven vertices. Each closed star has 7 vertices and 12 edges, hence 19 degree-two monomials (seven squares and twelve edges).

The global degree-two face-module presentation has 48 monomials (12 squares and 36 edges). Its relation matrix, generated by products of the three global l.s.o.p. forms with the twelve vertex variables, has shape 36 x 48 and exact rank 33. Therefore dim_Q A^2(M) = 48 - 33 = 15.

For each of the twelve closed vertex stars, the restricted degree-two relation matrix has shape 21 x 19 and rank 18. Thus each local degree-two Artinian quotient is one-dimensional. A global degree-two class restricts to zero on a star exactly when its local monomial-coordinate vector is orthogonal to the one-dimensional nullspace of that local relation matrix. Stacking these twelve exact local conditions gives C2 of shape 12 x 48 and rank 9.

The global relation space is contained in ker(C2), checked by the exact identity C2 * L2^T = 0, where L2 is the global degree-two relation matrix. Consequently dim ker(C2) = 48 - 9 = 39, and dim ker^circ_2 = 39 - 33 = 6. Equivalently, the simultaneous restriction map from A^2(M) to the direct sum of the twelve local star quotients has rank 15 - 6 = 9.

Reproduction: scripts/audits/adiprasipto_torus_c4_vertex_star_kernel_degree2.py (SymPy exact arithmetic over Q). The audit is added to the same PR workflow as the degree-one calculation.

**Status:** degree-one simultaneous star kernel — EXACT_CERTIFICATE; degree-two simultaneous star kernel on this specific 4x3 torus — EXACT_CERTIFICATE; higher degrees, source-relative augmentation square, barred Hall–Laman transport, iterated Lemma 9.3, railway injections (5′)–(6′), §8 induction, and Theorem 9.2 — OPEN. These two degree computations do not establish a general formula for ker^circ.


## 33. Naturality criterion for the interior-socle quotient

This section isolates the exact formal implication behind the phrase “the cone map descends through the interior socle”. It closes the abstract implication, while keeping the source-specific star squares as explicit hypotheses.

Fix a degree \(r\). For each rational manifold \(M\), let
\[
R_M^r:\mathcal A^r(M)\longrightarrow
\bigoplus_{v\in M^{(0)}}\mathcal A^r(\operatorname{st}_vM)
\]
be the simultaneous vertex-star restriction map, and put
\[
S_M^r:=\ker R_M^r.
\]
Write \(S_M^*=\bigoplus_r S_M^r\) for the graded interior-socle subspace in the source's convention.

Let \(M,N\) be two such complexes. Suppose that in every degree there are isomorphisms
\[
f^r:\mathcal A^r(M)\xrightarrow{\sim}\mathcal A^r(N),
\qquad
g^r:\bigoplus_{v\in M^{(0)}}\mathcal A^r(\operatorname{st}_vM)
\xrightarrow{\sim}
\bigoplus_{w\in N^{(0)}}\mathcal A^r(\operatorname{st}_wN)
\]
such that the square commutes:
\[
R_N^r f^r=g^r R_M^r. \tag{33.1}
\]

**Lemma 33.1 (kernel naturality).** Under (33.1),
\[
f^r(S_M^r)=S_N^r.
\]
Consequently \(f^*=\bigoplus_r f^r\) induces a graded isomorphism
\[
\overline f:\mathcal A^*(M)/S_M^*
\xrightarrow{\sim}
\mathcal A^*(N)/S_N^*.
\]

**Proof.** If \(a\in S_M^r\), then \(R_M^r(a)=0\), so
\(R_N^r(f^r(a))=g^r(R_M^r(a))=0\). Hence
\(f^r(S_M^r)\subseteq S_N^r\). Conversely, for \(b\in S_N^r\), choose
\(a=(f^r)^{-1}(b)\). Equation (33.1) gives
\(g^r(R_M^r(a))=R_N^r(b)=0\). Since \(g^r\) is injective,
\(R_M^r(a)=0\), so \(a\in S_M^r\) and \(b\in f^r(S_M^r)\).
The equality of kernels makes the quotient map well-defined; applying the
same argument to \((f^r)^{-1}\) gives its inverse. \(\square\)

### 33.1. What must be checked for the north-cone map

For the Lemma 7.5/Lemma 9.3 application, the map \(f\) is not an arbitrary
vector-space isomorphism: it is the source-defined cone-I coordinate map
(or its relative counterpart). To invoke Lemma 33.1 one must provide, for
**every** vertex \(v\) in the source, the corresponding target vertex or
star summand, the source-defined star map \(g_v\), and the commuting
restriction identity
\[
\operatorname{res}_{w}\circ f
=
g_v\circ\operatorname{res}_{v}. \tag{33.2}
\]
The family must include the suspension vertices and the relative
star/half-open-star terms occurring in the chosen pair. A bijection of
external faces, equality of local dimensions, or a starwise coordinate
calculation for only the north-cone external family does not establish
(33.2) for the full simultaneous-star map.

Thus Lemma 33.1 proves the **formal descent theorem**. It does not assert
that the source-defined cone maps satisfy (33.2) in the two different
pairs \(E_+\) and \(E_-\). Those are still separate source-level checks.

### 33.2. The Hall–Laman kernel requires a second square

After the socle quotient has been constructed, write the source-defined
restriction defining the unbarred Hall–Laman module as
\[
q_M:\mathcal B^*(M)\longrightarrow\mathcal B^*(\Delta\subset M),
\qquad
\mathcal K^*(M,\Delta)=\ker q_M.
\]
Suppose the cone construction supplies isomorphisms
\(\bar f:\mathcal B^*(M)\to\mathcal B^*(N)\) and
\(h:\mathcal B^*(\Delta\subset M)\to
\mathcal B^*(\Delta'\subset N)\). Then
\[
q_N\bar f=hq_M \tag{33.3}
\]
implies
\[
\bar f\bigl(\mathcal K^*(M,\Delta)\bigr)
=\mathcal K^*(N,\Delta').
\]
This follows by the same two-inclusion argument as Lemma 33.1. Importantly,
(33.3) is a **second** square: it is not supplied merely by the
simultaneous-star square (33.1). The source's exact target quotient
\(\mathcal B^*(\Delta\subset M)\) from (26.2) must be used unchanged.

For the barred/Weil-dual module, the corresponding stress restriction-image
square must be established independently, or obtained as the adjoint of
(33.3) after verifying that the pairings are perfect on precisely the
source-defined quotient spaces. The ambient adjointness identity (25.3)
alone is insufficient.

### 33.3. Exact certificate format

In finite bases over the source coefficient field, record the matrices
\(R_M,R_N,f,g\) and verify
\[
D_{\mathrm{soc}}:=R_Nf-gR_M=0.
\]
Then record \(q_M,q_N,\bar f,h\) and verify
\[
D_{\mathrm{HL}}:=q_N\bar f-hq_M=0.
\]
Both defects must have exact rank zero. Numerical residuals and dimension
equality do not qualify. The barred stress-image transport requires its own
matrix identity with the source-defined stress maps.

**Status after Lemma 33.1**
- **PROVED FORMALLY:** a commuting isomorphism square on all simultaneous
  vertex-star restrictions carries the interior-socle kernel onto the
  interior-socle kernel and descends to the quotient.
- **PROVED FORMALLY:** once the quotient-level Hall–Laman restriction
  square (33.3) is established, the unbarred \(\mathcal K\)-kernels are
  carried isomorphically.
- **OPEN:** the source-defined full star square (33.2) for the actual
  suspension pairs; the quotient-level Hall–Laman square (33.3); the
  independent barred stress-image square; iteration through \(\Delta_i\),
  radial railway injections (5′)–(6′), and the §8 induction.
- **OPEN:** Theorem 9.2 as an independently checked proof and its Track B
  Q6 application.

This is a formal criterion, not a claim that the missing source-specific
squares have been computed or verified.

## 34. Exact degree-one matrices for the north-cone star-restriction square

This section supplies a finite exact matrix audit of the absolute cone-I
naturality square in §§20–21. It uses the rational 3-sphere
\(\Sigma=C_4*C_3\) and its north suspension cone. The coefficient field is
\(\mathbb Q\); no floating-point tolerance is used.

### 34.1. Rational model and Artinian quotients

Use the seven vertices \(0,\ldots,6\), with facets
\[
\{i,j\}\cup\{4,5,6\},
\quad
(i,j)\in\{(0,1),(1,2),(2,3),(0,3)\},
\]
where the second factor is the 3-cycle on \(4,5,6\). Thus
\[
f(\Sigma)=(7,19,24,12),\qquad \chi(\Sigma)=0.
\]
The projected rational coordinates in \(\mathbb Q^4\) are
\[
\begin{aligned}
p_0&=(1,0,0,0),&p_1&=(0,1,0,0),\\
p_2&=(-1,0,0,0),&p_3&=(0,-1,0,0),\\
p_4&=(0,0,1,0),&
p_5&=(0,0,-\tfrac12,1),&
p_6&=(0,0,-\tfrac12,-1).
\end{aligned}
\]
Adjoin the north vertex \(n=e_5\) and lift each base vertex to
\((p_v,a_v)\in\mathbb Q^5\), with \(a_v=(v-3)/2\). The Artinian degree-one
spaces are the variable spaces modulo the row spans of the corresponding
coordinate matrices. In the ordered base variables \(0,\ldots,6\), the
global quotient has dimension \(7-4=3\); in the cone variables
\(n,0,\ldots,6\), it has dimension \(8-5=3\).

With the exact RREF quotient bases selected by the audit, the global cone-I
matrix is
\[
T_n=I_3.
\]
This is the coordinate-elimination map \(x_n\mapsto-\sum_v a_vx_v\),
\(x_v\mapsto x_v\), expressed in the chosen quotient bases.

### 34.2. Every closed face-star square

For each face \(\sigma\in\Sigma\), including the empty face, let
\(V_\sigma\) be the vertex set of \(\operatorname{st}_\sigma\Sigma\).
The corresponding cone star has vertex set \(\{n\}\cup V_\sigma\).
Let \(R_\sigma\) and \(R_{n*\sigma}\) be the degree-one restriction
matrices from the two global Artinian quotients, and let \(T_{n,\sigma}\)
be the local cone-I map. The audit checks, as an exact rational matrix
identity,
\[
\boxed{T_{n,\sigma}R_\sigma
      -R_{n*\sigma}T_n=0.}
\]
All 63 faces are checked. The local quotient dimensions occur with
multiplicities
\[
\dim A^1(\operatorname{st}_\sigma\pi\Sigma)=
\begin{cases}
0&12\text{ faces},\\
1&28\text{ faces},\\
2&19\text{ faces},\\
3&4\text{ faces},
\end{cases}
\]
and the cone-star quotient has the same dimension in each case.
Every defect matrix has exact rank zero.

For the simultaneous vertex-star restriction map, stacking the seven
vertex-star restrictions gives matrices of shape \(17\times3\) on both
sides. Their ranks are both \(3\), their kernels are both zero, and
\[
R_{\mathrm{vertices},\,n}\,T_n
=R_{\mathrm{vertices}}.
\]
Thus the degree-one interior-star kernel is transported exactly in this
finite model (both kernels happen to vanish).

### 34.3. Reproduction and limits

Run the command:
python scripts/audits/adiprasipto_north_cone_star_naturality.py

The workflow .github/workflows/adiprasipto-north-cone-star-naturality.yml
runs the exact audit on pull requests and pushes to main.

**Status:**
- **EXACT_CERTIFICATE:** degree-one cone-I restriction squares for all 63
  face-stars of this rational \(\Sigma=C_4*C_3\) model.
- **EXACT_CERTIFICATE:** simultaneous degree-one vertex-star square and
  equality of its two kernels in this model.
- **OPEN:** higher-degree matrices, arbitrary rational \(\Sigma\), the
  relative Cone-II square, the source-defined Hall–Laman target quotient,
  the barred stress-image transport, and the general iterated Lemma 9.3.
- **OPEN:** Theorem 9.2 and its Track B Q6 application.

This is an exact finite-model certificate for the absolute cone-I star
naturality calculation. It is not a universal proof of the source-specific
socle or Hall–Laman statements.

## 35. Degree-three vertex-star kernel on the 4x3 torus

The degree-three Stanley–Reisner face module includes all degree-three monomials whose support is a face, not only the 24 squarefree triangles. Thus the global monomial basis consists of 12 cubes, 72 monomials supported on edges with a repeated variable, and 24 squarefree triangle monomials: 108 coordinates in total. The 24 triangles are the squarefree top-dimensional part, not the whole degree-three component.

The audit constructs the global relation matrix from all products theta_r*m, where m ranges over allowed degree-two monomials. For each of the twelve actual closed simplicial stars (7 vertices, 12 edges, 6 triangles), it constructs the local degree-three relation matrix in the same way. The simultaneous restriction conditions are obtained from exact rational bases of the nullspaces of these local relation matrices and embedded into the global degree-three monomial coordinates.

The script checks that the global relation space lies in the stacked local constraint kernel, then computes the global Artinian dimension, the induced simultaneous kernel ker^circ_3, and the rank of the simultaneous restriction map. It prints all exact ranks and dimensions from SymPy over Q; no floating-point threshold is used.

Reproduction: python scripts/audits/adiprasipto_torus_c4_vertex_star_kernel_degree3.py. The existing GitHub Actions workflow runs the degree-one, degree-two, and degree-three audits in sequence.

**Scope:** this is a degree-three calculation on the same specific 4x3 toroidal realization only. It does not prove a general formula for ker^circ, the relative suspension augmentation square, barred Hall–Laman transport, Lemma 9.3, railway injections (5′)–(6′), §8 induction, or Theorem 9.2. Those remain **OPEN** until separately established.
