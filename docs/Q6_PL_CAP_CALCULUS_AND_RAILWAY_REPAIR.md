# Q6 cap calculus: PL link caps, railway end caps, and doubled caps

**Status:** formal framework and conditional PL lemmas recorded. The local cap operation is defined precisely; its manifold criterion and its effect on Euler characteristic and homology are proved. The global Adiprasito railway/métro realization is **not** claimed: compatibility of all local caps with one global simplicial subdivision, Conditions (1)–(3), hereditary links, and the degree-two envelope remain open.

This document separates three constructions that had previously been called “cappucci”. They are related, but they are not interchangeable.

## 1. Three meanings of cap

Let \(M\) be a triangulated PL 3-manifold, possibly with boundary, and let \(U\) be a subcomplex used to form an initial-segment neighbourhood.

1. **Link cap.** A 2-dimensional PL disk attached to a boundary circle of a vertex link. It repairs a local link so that the resulting link is a disk or a sphere, as appropriate to whether the vertex lies on the boundary or in the interior.
2. **Railway end cap.** A 3-dimensional PL ball attached to a codimension-zero railway piece along a boundary 2-disk. It closes an exposed end while preserving the PL type of the piece, provided the attaching disk is collared and the cap meets the old piece nowhere else.
3. **Handle cap.** A terminal tetrahedral ball in a triangulated 1-handle block. It is part of the explicit shelling of the handle block; it is not, by itself, a link repair or a railway end cap.

The cap triangles and cap tetrahedra in Q6_PL_HANDLEBODY_DOUBLE_THEOREM.md are of type 3. They certify the local 1-handle block. They do not prove types 1 or 2.

## 2. Link-cap operation

Let \(L\) be a compact triangulated PL 2-manifold and let
\[
\partial L=\gamma_1\sqcup\cdots\sqcup\gamma_m
\]
be its boundary circles. A **cap system** on \(L\) is a collection of PL disks \(D_i\cong B^2\), with pairwise disjoint interiors, together with PL homeomorphisms
\[
\varphi_i:\partial D_i\longrightarrow\gamma_i.
\]
The capped surface is
\[
\widehat L=L\cup_{\coprod\varphi_i}\coprod_iD_i.
\]

The cap system is *embedded* when the disks can be realized in the relevant ambient link (or in a specified subdivision of it) with intersections exactly their prescribed attaching circles.

**Lemma 2.1 (surface capping).** If \(L\) is a compact PL surface and the attaching maps are PL homeomorphisms onto distinct boundary components, then \(\widehat L\) is a closed PL surface. If \(L\) is connected and orientable of genus \(g\) with \(m\) boundary components, then
\[
\chi(\widehat L)=\chi(L)+m=2-2g,
\]
and \(\widehat L\) is the closed orientable surface of genus \(g\). In particular, if \(L\) is a disk, capping its unique boundary gives \(S^2\).

*Proof.* A collar of each boundary circle identifies a neighbourhood of the attaching circle with a half-annulus in \(L\) and a half-annulus in the disk. Their union is a PL disk neighbourhood, so there is no boundary or singularity along the seam. The Euler characteristic follows from
\(\chi(L\cup D_i)=\chi(L)+1-\chi(S^1)=\chi(L)+1\). The classification of compact orientable surfaces gives the stated genus. \(\square\)

**Important limitation.** Capping every boundary component of an arbitrary \(L\) produces a closed surface, but not necessarily a sphere. To obtain the link of an interior vertex of a PL 3-manifold one must prove \(\widehat L\cong S^2\); for a boundary vertex one must prove the final link is a PL disk. Merely filling visible holes is insufficient.

## 3. Local manifold criterion for a repaired vertex link

For a vertex \(v\) in a 3-dimensional simplicial complex \(X\), write \(\operatorname{lk}_X(v)\) for its simplicial link.

**Theorem 3.1 (link criterion in dimension three).** Let \(X\) be a finite pure 3-dimensional simplicial complex. Suppose:
- every 2-face is incident to one or two 3-simplices;
- for every edge \(e\), \(\operatorname{lk}_X(e)\) is a PL circle or a PL interval;
- for every vertex \(v\), \(\operatorname{lk}_X(v)\) is a PL 2-sphere or a PL 2-disk;
- the sphere case occurs exactly at interior vertices and the disk case exactly at boundary vertices.

Then \(|X|\) is a PL 3-manifold with boundary, and its boundary is precisely the subcomplex formed by the faces incident to one 3-simplex.

*Proof.* These are the standard local PL link conditions: the closed star of an interior vertex is a cone on \(S^2\), hence a PL 3-ball neighbourhood; the closed star of a boundary vertex is a cone on \(D^2\), hence a half-ball neighbourhood. The edge and face conditions ensure the same local model on lower-dimensional strata and exclude branching along seams. The resulting local charts are compatible with the simplicial structure. \(\square\)

**Corollary 3.2 (validity test for a link cap).** A proposed local repair at \(v\) is valid only after the capped link has been shown to be \(S^2\) (interior) or \(D^2\) (boundary), and the edge-link and face-incidence tests across the cap seam have passed. A disk-completion diagram alone is not a manifold certificate.

This is the precise role of the local link caps in the Q6 railway problem: they must repair each defective \(\operatorname{lk}_v(U(W_r))\) and the corresponding complementary link, with compatible seams at every prefix \(W_r\).

## 4. Railway end caps in dimension three

Let \(N\) be a compact PL 3-manifold with boundary. A **regular end cap** is a PL 3-ball \(B\) and a PL disk \(D\subset\partial B\), attached by a PL embedding
\[
\phi:D\longrightarrow F\subset\partial N,
\]
where \(F\) is a PL disk in \(\partial N\). Require that \(B\cap N=\phi(D)\), that the attaching disk is collared on both sides, and that no other identifications are made. Set \(N'=N\cup_\phi B\).

**Lemma 4.1 (ball cap is a boundary collar modification).** Under these hypotheses, \(N'\) is a compact PL 3-manifold and the inclusion \(N\hookrightarrow N'\) is a PL homeomorphism onto a submanifold obtained by pushing the boundary across a 3-ball. In particular, \(N'\) and \(N\) have the same homotopy type and the same homology.

*Proof.* A PL 3-ball with a distinguished boundary disk is PL homeomorphic, as a pair, to \(D^2\times[0,1]\) with attaching disk \(D^2\times\{0\}\). The union therefore adds a boundary collar along \(F\). A collar extension gives a PL homeomorphism of pairs after moving the boundary; no handle is attached and no cycle is added. \(\square\)

This lemma does **not** apply if the cap is attached along two disks, along an annulus, or along a non-collared/non-embedded subset. Those operations can add a 1-handle, identify boundary components, or change the homotopy type. The attaching locus must be stated, not inferred from a drawing.

For a railway prefix \(W_r\), a proposed cap \(B_r\) is admissible only if:
1. its attaching region is a single PL disk in the relevant boundary of \(N_{W_r}\) (and separately in the relevant boundary of the complementary piece);
2. the cap interiors are disjoint from all previously constructed pieces;
3. the cap is compatible with the next prefix and with the chosen triangulation;
4. the induced inclusion maps are the maps required by the railway conditions, not merely abstract homotopy equivalences.

## 5. Effect on the double

For a compact PL 3-manifold \(N\), its double is
\[
D(N)=N\cup_{\partial N}N^{\mathrm{op}},
\]
where the second copy has reversed orientation.

**Lemma 5.1 (doubling a capped piece).** If \(N'\) is obtained from \(N\) by a regular end cap as in Lemma 4.1, then \(D(N')\) is PL homeomorphic to \(D(N)\). The homeomorphism is induced by the collar homeomorphism on each half and its mirror on the opposite half.

Thus a genuine collar cap changes neither the homotopy type of a half nor the homeomorphism type of the double. By contrast, the handle caps in the Q6 1-handle triangulation are part of the handle itself; they are not removable by this lemma.

For the already certified Q6 handlebody \(H\), the global result remains
\[
\partial H\cong\Sigma_{129},\qquad
D(H)\cong\#^{129}(S^1\times S^2).
\]
No additional genus contribution is assigned to a collar cap. A cap attached along a different locus must have its effect recomputed.

## 6. The hereditary \(k=2\) railway/métro obligation

The Q6 application is in the \(d=4,\ k=2\) regime of the Adiprasito railway argument. The relevant hereditary step is not simply “cap each bad link”. For every ordered connected prefix \(W_r\), one needs compatible constructions in the vertex links:
\[
U_{v,r}=\operatorname{lk}_v(U(W_r))\cap
\bigl(\partial U(W_r)\cup N_{W_r}U\bigr),
\]
and the corresponding complementary link pieces. The target local structure is a degree-one métro.

The required proof package is:

**(A) Local completion.** Each defective link piece is completed by embedded PL disks; the result has the correct sphere/disk link type. The cap disks for selected and complementary pieces are disjoint except along explicitly prescribed seams.

**(B) Compatibility under prefixes.** The cap system for \(W_r\) restricts to the cap system for \(W_{r-1}\), or the transition is described by an explicit elementary PL move. No cap may silently cross an unprocessed port or change the chosen core.

**(C) Local-to-global gluing.** The local disks must be realized simultaneously in one subdivision of the ambient complex. Pairwise local existence is not enough. The incidence graph of complementary components and repaired link regions must be constructed, and its connectedness proved.

**(D) Railway conditions.** The resulting \(N_{W_r}\) and \(C_{W_r}\) must satisfy Conditions (1)–(3), including the exact strong deformation retractions and complementary homotopy equivalences. The \(H_0\)-connectivity and local-link screens do not imply these statements.

**(E) Envelope and algebra.** One must separately prove
\[
\mathcal A^2(U)=\mathcal A^2(\Delta)
\]
for the actual repaired triangulation and then establish the dimension-four Artinian/socle and generic Lefschetz conditions. A cap operation can alter the ambient triangulation and stress spaces; envelope invariance cannot be assumed.

## 7. What the current Q6 certificates do and do not establish

The current handlebody/double certificate proves the type-3 handle caps as part of the explicit shellable 1-handle blocks, the PL manifold links for the completed global complex, and the genus-129 double. The separate railway work has also produced:
- a 4,160-cut abstract nested link-band blueprint;
- a first-prefix obstruction in the naive disjoint-port star union;
- local path-band incidence checks for the ordered ports;
- H0 and connectedness screens for selected prefixes and complements.

These are valuable finite checks, but they do not yet provide the simultaneous embedded type-1 cap system required by (A)–(C), nor the full homotopy statements in (D). In particular, an abstract path of ports in a link is not yet a geometrically embedded band in the actual simplicial star union.

## 8. Open theorem targets

The following are deliberately marked **OPEN**:

1. **Embedded link-cap realization theorem for Q6 prefixes:** construct the cap disks in one common subdivision, simultaneously for every vertex and every prefix, preserving the induced Q6 core.
2. **Cap compatibility theorem:** prove the prefix-to-prefix restriction/elementary-move property and disjointness of selected and complementary caps.
3. **Global railway gluing theorem:** deduce Conditions (1)–(3) from the explicit local cap data, including exact SDRs and complement equivalences.
4. **Degree-two envelope invariance:** prove \(\mathcal A^2(U)=\mathcal A^2(\Delta)\) for the repaired complex.
5. **Adiprasito 9.2 completion:** only after 1–4, establish the Artinian/socle and generic Lefschetz gates.

The document therefore formalizes the cap vocabulary, the local PL criteria, and the safe collar-cap/double lemmas. It does not promote the still-open global cap-realization problem to a theorem.

## 9. Relation to the Q6 handlebody theorem

See Q6_PL_HANDLEBODY_DOUBLE_THEOREM.md for the genus-129 handlebody and its double. Its terminal cap tetrahedra are the type-3 caps of §1. The present document supplies the separate framework needed to discuss type-1 and type-2 caps without conflating them with those tetrahedra.
