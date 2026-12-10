# Adiprasito–Q6 theorem dependency graph

**Purpose.** Replace a flat catalogue of results with a logically ordered theorem programme.  
**Parent dossier:** [ADIPRASITO_Q6_UNIFIED_LAWS_DOSSIER.md](ADIPRASITO_Q6_UNIFIED_LAWS_DOSSIER.md)  
**Status date:** 2026-12-10

> **Reading rule.** An arrow \(A\to B\) means that \(A\) is a stated input to the proof of \(B\), not merely that the objects look similar. An arrow marked **bridge required** is not yet a theorem. Separate carriers and coefficient conventions are not silently identified.

## 1. The main Adiprasito chain

The intended logical chain is
\[
\boxed{\text{fixed PL carrier}\Longrightarrow
\text{railway/métro}\Longrightarrow
\text{biased Poincaré package}\Longrightarrow
\text{generic Lefschetz}}
\]
with the face-ring construction and the squarefree-ideal non-degeneracy inserted as independent algebraic obligations:
\[
\begin{aligned}
&\text{(G1) fixed closed rational-homology manifold }M\\
&\downarrow\\
&\text{(G2) one compatible triangulation and induced tabula }\Delta\\
&\downarrow\\
&\text{(G3) railway/métro conditions for every prefix}\\
&\downarrow\\
&\text{(A1) face ring }\mathbb Q[M]\text{ and admissible Artinian reduction}\\
&\downarrow\\
&\text{(A2) interior-socle quotient }\mathcal B^*(M)
\text{ and envelope identity}\\
&\downarrow\\
&\text{(A3) Hall--Laman / biased Poincaré non-degeneracy}\\
&\downarrow\\
&\text{(A4) generic Lefschetz isomorphisms of Theorem 9.2.}
\end{aligned}
\]
This is a proof architecture, not a claim that the Q6 instance has completed the chain. Adiprasito's theorem supplies the abstract implication under its exact hypotheses; the Q6 programme must establish that a chosen Q6-derived carrier satisfies those hypotheses and must build the correct algebra on that same carrier.

### 1.1 Nodes and statuses

| Node | Mathematical statement / deliverable | Current status |
|---|---|---|
| G1 | Fix one closed, connected, orientable rational-homology PL manifold \(M\), with a frozen triangulation | **PROVED** for the genus-129 double; the six-sphere has its own frozen construction |
| G2 | Fix the induced tabula \(\Delta\), vertex order, and all common-triangulation conventions | **PARTIAL**; frozen combinatorial inputs exist, but the complete railway realization is not certified |
| G3 | Verify railway Conditions (1)–(3), manifold-métro injections (5′)–(6′), for every required prefix | **OPEN**; Track A has finite \(H_0\)/local-link certificates, not all homotopy conditions |
| A1 | Construct the Stanley–Reisner face ring and an admissible l.s.o.p. for that exact triangulation | **OPEN** for the target Q6 carriers |
| A2 | Compute the interior socle, quotient \(\mathcal B^*(M)\), and prove the degree-\(k\) envelope identity | **OPEN** |
| A3 | Prove all required biased pairings / Hall–Laman non-degeneracy statements, including the prescribed squarefree monomial ideals | **OPEN** |
| A4 | Deduce the generic maps \(\ell^{d-2k}:\mathcal B^k\to\mathcal B^{d-k}\) with the correct open-dense quantifiers | **OPEN as a Q6 application**; the abstract theorem is Adiprasito's result |

A nonzero determinant for one fixed \((\Theta,\ell)\) proves a witness for that fixed reduction. It does not discharge A3, does not prove all squarefree-ideal pairings, and does not by itself prove the open-dense quantifier over the space of admissible reductions.

## 2. Two Q6 geometric tracks: do not merge their proof obligations

### Track A — genus-129 three-manifold

\[
H\text{ handlebody of genus }129,\qquad
M_3=D(H)\cong\#^{129}(S^1\times S^2).
\]
Here \(d=4\), \(\dim\Delta=1\), \(k=2\), so the manifold-métro homology injections are required only through degree \(k-2=0\).

**Established inputs**
- **Theorem 4.1 / Q6_PL_HANDLEBODY_DOUBLE_THEOREM.md:** explicit PL handlebody, boundary, double, and induced 3-subdivision core.
- The frozen 448-vertex / 576-edge core and its deterministic filtration.
- A finite prefix audit for connected star-neighbourhood and complementary pieces, giving the \(H_0\) injection screen for the stated candidate.

**Still required**
1. Prove the exact strong deformation retractions and the full Condition (1), not just connectivity or Euler-characteristic agreement.
2. Prove boundary regular-neighbourhood Condition (2) in the same triangulation.
3. Prove terminal-link and complementary homotopy conditions in Condition (3), including hereditary link compatibility.
4. Prove the degree-two envelope identity.
5. Construct the face-ring Artinian/socle algebra and all biased pairings.

**Status:** the PL carrier is established; the complete railway and Theorem 9.2 application are **OPEN**.

### Track B — six-sphere

\[
M_6=D([0,1]^6)\cong S^6,\qquad
\Delta=([0,1]^6)^{(2)}.
\]
Here \(d=7\), \(\dim\Delta=2\), \(k=3\). The injections (5′)–(6′) must hold through \(H_1\), not merely \(H_0\).

**Established inputs**
- The full-boundary double is the correct closed PL carrier.
- The cubical 2-skeleton has \(H_1(\Delta;\mathbb Q)=0\), since the 240 square boundaries span the 129-dimensional cycle space of the 192-edge / 64-vertex graph.
- Codimension-two link-interval screening is a local audit over the recorded prefix cuts.

**Still required**
1. A single globally compatible métro in the chosen triangulation.
2. \(H_0\) and \(H_1\) injection certificates for every required prefix neighbourhood and complement.
3. Conditions (1)–(3), the envelope identity, the Artinian/socle quotient, and biased pairings.

**Status:** the target and its railway degree are fixed; the complete railway and Theorem 9.2 application are **OPEN**.

No certificate from Track A can be reused as a Track B \(H_1\) certificate.

## 3. The independent algebraic Lefschetz chain: Boolean matroid / AHK

This is a genuine theorem branch, but its carrier is a matroid Chow ring, not the face ring of \(M_3\) or \(M_6\).

\[
M=U_{1,32}^{\oplus6}
\longrightarrow\operatorname{si}(M)=U_{6,6}
\longrightarrow\Sigma_{A_5}\text{ (braid fan)}
\longrightarrow A^*(B_6)
\overset{\mathrm{AHK}}{\longrightarrow}\mathrm{HL}+\mathrm{HR}.
\]
For the Boolean rank-six matroid, the Chow ring has Hilbert vector
\[
(1,57,302,302,57,1).
\]
The AHK theorem gives Hard Lefschetz and Hodge–Riemann for ample classes in this ring. For the selected permutohedral support class
\[
D_{\Pi_6}=\sum_{\varnothing\ne S\subsetneq[6]}
\frac{|S|(6-|S|)}2x_S,
\]
the exact top-degree certificate records
\[
\deg(D_{\Pi_6}^5)=155\,520=5!\,6^4.
\]

**Status distinction**
- AHK Hard Lefschetz / Hodge–Riemann on the Boolean-matroid Chow ring: **PROVED by the literature theorem**.
- The selected top-degree evaluation: **EXACT_CERTIFICATE**.
- Explicit lower multiplication matrices for this particular class: **not yet certified in the current audit**.
- Transfer from \(A^*(B_6)\) to the Artinian face ring of the Q6-derived six-sphere or genus-129 manifold: **OPEN**.

The missing bridge is a specified graded-algebra map that preserves multiplication, degree/pairing, the relevant ample class, and the hypotheses needed to transfer non-degeneracy. Similar Hilbert vectors or dimensions do not provide such a map.

## 4. The permutohedral hypersurface / Giesler branch

The Giesler–Kodaira–Spencer programme is another independent branch:
\[
\Pi_6\text{ and its lattice hypotheses}
\longrightarrow\text{nondegenerate Laurent polynomial }f
\longrightarrow R_{\mathrm{Int},f}
\longrightarrow\text{Kodaira--Spencer / period-map statement}.
\]
The ambient permutohedral toric variety, its ample hypersurface, the interior Jacobian module, and the matroid Chow ring are distinct objects.

**Established**
- Exact lattice-point and universal-field Jacobian dimensions recorded in the source theorem cards.
- The ambient cohomology restriction and primitive Hodge identification, under the stated universal generic smooth ample hypotheses.
- The Giesler infinitesimal-Torelli conclusion under its stated polytope and non-degeneracy hypotheses.

**Open bridge**
- No identification of \(R_{\mathrm{Int},f}\) with the Boolean-matroid Chow ring is asserted.
- No canonical map from either algebra to the Q6 sphere's face-ring Artinian quotient is established.
- The exact degree-one obstruction rules out the proposed naive facet-slack map only; it is not a no-go theorem for every possible comparison.

Thus this branch contributes a second exact Hodge-theoretic structure and a potential comparison target, not a shortcut to Theorem 9.2.

## 5. Q6 cubical / FEEC chain

This branch is the structural and spectral input for the discrete differential geometry programme.
\[
\text{cubical chain complex}
\overset{T197}{\longrightarrow}\text{exact incidence and homology}
\overset{T173}{\longrightarrow}\text{Hamming-sector vertex pencil}
\overset{\text{edge construction}}{\longrightarrow}\text{edge Hodge spectrum}.
\]

### 5.1 Exact foundations

- **T197:** the carrier is the cubical 2-skeleton with \((64,192,240)\) cells, not the flag complex. The full cube has face vector \((64,192,240,160,60,12,1)\); the 2-skeleton has Betti vector \((1,0,111)\). Boundary compositions and the recorded ranks are exact.
- **T173:** for the specified stratified FEEC masses at refinement \(n=1\), the vertex mass and stiffness are exact polynomials in the Q6 adjacency matrix and are scalar on the Walsh/Hamming sectors \(V_k\), \(\dim V_k=\binom6k\). The vertex–edge antipodal intertwining is exact under the stated convention.
- **T174–T175:** antipodal equivariance and the central \(\mathbb Z_2\) gauge statements are separate finite-complex results.

The spectral conventions matter: T173 uses stratified face-assembled masses. Do not silently substitute the tensor-product flat-cube Whitney masses.

### 5.2 FEEC energy excess: separate theorem from numerical application

The abstract cochain statement is:

Assume cochain maps \(I_k\) commute with the differentials and are mass isometries in degrees \(0,1,2\). With
\[
R=\delta_fI_1-I_0\delta_c,
\]
the projected codifferential identity and the energy decomposition are
\[
I_0^*\delta_fI_1=\delta_c,\qquad
\mathcal E_{1,f}(I_1x)
=\mathcal E_{1,c}(x)+\|Rx\|_{M_{0,f}}^2.
\]
This is an algebraic theorem **conditional on the full commuting and mass-isometry hypotheses**.

Do not conflate it with the current Q6 refinement evidence in **T177**. T177 has mixed status:
- the antipode chain-map involution, its mass isometries, Hodge covariance, and the signed generator relations are certified in the stated setup;
- the scalarity of \(G_n\) on every edge Hodge eigenspace, polynomial representation \(G_n=f_n(A_1)\), and covariance of the energy excess are **numerically verified** at refinements \(n=2,3,4,5\);
- exact arithmetic for those latter \(G_n\) identities remains **OPEN**;
- the normalized sector fractions are still drifting at \(n=5\), so no limiting fractions are claimed.

The theorem-level abstract identity does not upgrade the numerical Q6 application.

### 5.3 Anisotropic triplets and persistence

For archived three-dimensional sectors \(Y_A,Y_B\), the valid sequence is:

1. identify the actual archive arrays and their hashes;
2. establish the rank of each sector and of their concatenation;
3. compute the induced metric Gram blocks, including the cross block;
4. whiten each sector in its own induced metric;
5. define the traceless anisotropy tensor \(D_s\);
6. prove a positive lower bound for \(\|D_s\|_F\) under every required restriction/transport.

The inequality
\[
\|\operatorname{dev}(H+E)\|_F
\ge
\|\operatorname{dev}(H)\|_F-\|\operatorname{dev}(E)\|_F
\]
is a valid sufficient stability estimate. It does not imply persistence unless a strict quantitative margin is established. The exact archive-level persistence theorem is therefore a distinct obligation, not a corollary of positivity alone.

The rejected \(3+3\) interpretation of the low edge eigenspaces must stay rejected: the relevant full eigenspace dimensions are 6 and 15.

### 5.4 T242–T243: covariant Hodge / Weitzenböck branch

The recent covariant-Hodge workstream must be treated as its own theorem branch. The candidate rough Laplacian that omitted the full incidence coupling is **rejected** as a derivation of the desired Weitzenböck identity. In particular, the audit identified 540 incident edge pairs not contained in a common face; dropping them cannot be repaired by relabelling a coefficient.

The corrected target has to derive, from one declared discrete connection and one declared inner product:
- the complete vertex-star coupling;
- the face contribution;
- the curvature/torsion or connection-defect term, with conventions fixed;
- the exact identity comparing the covariant Hodge Laplacian and the connection Laplacian.

Until those terms are derived and the full incidence set is included, the discrete Weitzenböck formula is **OPEN**. A passing local incidence audit is a prerequisite, not the theorem itself. No numerical coefficient is to be promoted to an exact curvature coefficient without an exact derivation.

**Relation to Adiprasito:** none of T197, T173, T177, or the T242–T243 covariant-Hodge branch proves the railway or the face-ring biased pairings. Their contribution is an independent discrete-geometric theory.

## 6. Other original laws: independent theorem branches

### 6.1 T171 — covariance-mediated barycentric response

For a finite landmark ensemble with positive weights and exponential tilt,
\[
c(\tau)=\sum_i p_i(\tau)v_i,\qquad
p_i(\tau)\propto a_ie^{\tau\phi_i},
\]
the exact law is
\[
\frac{dc}{d\tau}=\operatorname{Cov}_{p(\tau)}(v,\phi).
\]
For an affine potential \(\phi_i=g^Tv_i+\phi_0\),
\[
\frac{dc}{d\tau}=\Sigma(\tau)g.
\]
This is **PROVED** as a finite-dimensional identity. The moving-geometry and Jitterbug interpretations are applications, not inputs to the Adiprasito chain.

### 6.2 T212 — classical Hard Lefschetz on \(T^6\)

The cubical quotient \(T^6=(S^1)^6\) has exterior cohomology and the standard symplectic class
\[
\omega=a_1a_2+a_3a_4+a_5a_6
\]
gives the classical Hard Lefschetz isomorphisms. This is **VERIFIED** for singular cohomology of the torus. It is not the Stanley–Reisner / interior-socle algebra in Adiprasito's theorem.

### 6.3 T238–T239 — two-sheet cellular throat transfer

The genus-11 orientation cover, product collar, integral chain contraction, and two-sheet transfer are **EXACT_CERTIFICATE** finite cellular results. They establish chain-level identities, not a Lorentzian metric, field equation, or physical traversability. They are independent of the PL railway unless a common carrier and compatible chain-to-face-ring construction are proved.

## 7. Dependency graph (arrows are logical, not thematic)

\`\`\`mermaid
flowchart TD
  subgraph AD["Adiprasito target: one fixed PL carrier"]
    G1["G1: closed PL rational-homology manifold"]
    G2["G2: frozen triangulation + tabula + order"]
    G3["G3: railway / metro for every prefix"]
    A1["A1: face ring + admissible l.s.o.p."]
    A2["A2: interior socle + envelope identity"]
    A3["A3: Hall–Laman / biased Poincare pairings"]
    A4["A4: generic Lefschetz maps"]
    G1 --> G2 --> G3 --> A1 --> A2 --> A3 --> A4
  end
  subgraph GEO["Q6 geometric inputs"]
    Q6["T197: cubical incidence / homology"]
    H["PL handlebody double, genus 129"]
    S["six-sphere double"]
    Q6 --> H
    Q6 --> S
    H -. "Track A candidate" .-> G1
    S -. "Track B candidate" .-> G1
  end
  subgraph MAT["Independent AHK branch"]
    B["Boolean matroid U(6,6)"]
    C["Braid fan / Chow ring"]
    D["AHK Hard Lefschetz + Hodge–Riemann"]
    E["exact degree certificate"]
    B --> C --> D
    C --> E
    D -. "bridge required" .-> A2
  end
  subgraph TOR["Independent toric hypersurface branch"]
    P["Permutohedron + generic f"]
    J["Interior Jacobian / Giesler"]
    KS["Kodaira–Spencer / Torelli"]
    P --> J --> KS
    KS -. "comparison map required" .-> C
  end
  subgraph F["Independent FEEC branch"]
    T173["T173: exact Hamming vertex sectors"]
    T174["T174–175: antipode / gauge"]
    T177["T177: mixed exact + numerical energy excess"]
    W["T242–243: covariant Hodge / Weitzenbock OPEN"]
    Q6 --> T173 --> T177
    Q6 --> T174
    T173 --> W
  end
  subgraph O["Other original laws"]
    T171["T171: covariance–barycentre law"]
    T212["T212: classical T6 Lefschetz"]
    T238["T238–239: integral two-sheet transfer"]
  end
\`\`\`

The dashed arrows are not established maps. In particular, the AHK ring, Giesler Jacobian, FEEC cochains, PSU cellular chains, and Q6 sphere face ring are not interchangeable.

## 8. The actual theorem sequence to write next

The order below minimizes circularity and avoids writing downstream statements before their inputs exist.

| Priority | Theorem target | Required input | Acceptance criterion |
|---:|---|---|---|
| 1 | **Railway star-neighbourhood theorem (Track A)** | frozen triangulation, frozen st-numbering, exact star-union rule | explicit PL regular-neighbourhood and strong deformation-retraction proofs for every prefix |
| 2 | **Boundary and terminal-link compatibility theorem** | same triangulation and all links | Conditions (2)–(3), including complements and hereditary link compatibility |
| 3 | **Track A metro-injection theorem** | geometric neighbourhoods from 1–2 | exact \(H_0\) maps in the actual star-adapted objects, not proxy graph components |
| 4 | **Degree-two envelope theorem** | railway and face-ring construction | prove \(\mathcal A^2(U)=\mathcal A^2(\Delta)\) with explicit maps |
| 5 | **Track A Artinian/socle theorem** | exact triangulation and coefficient field | l.s.o.p., socle, quotient dimensions and multiplication tables, all exact |
| 6 | **Biased pairing theorem for Track A** | item 5 and squarefree ideals | every required pairing has a certified nonzero determinant / exact rank with the theorem's quantifiers |
| 7 | **Track A generic Lefschetz corollary** | items 1–6 | all maps \(\ell^{4-2k}\) proved generically, not merely one numerical witness |
| 8 | **Track B \(H_1\)-metro theorem** | six-sphere triangulation and every prefix | exact \(H_0,H_1\) injections for both neighbourhood and complement |
| 9 | **Track B Artinian and biased-pairing chain** | item 8 and face ring | socle quotient, envelope, squarefree ideals, generic Lefschetz maps |

The FEEC / Weitzenböck theorem sequence proceeds in parallel and must not be inserted as a prerequisite to the PL railway:

1. complete incidence operator with all vertex-star and face couplings;
2. exact adjoint/codifferential for the declared mass matrix;
3. exact covariant Hodge Laplacian;
4. exact connection Laplacian;
5. derived curvature/commutator term;
6. exact finite-dimensional Weitzenböck identity;
7. only then, compare to continuum or PSU geometry.

## 9. Rules for adding or upgrading a theorem

Every new theorem card must contain:

1. **Carrier:** exact complex/manifold and dimension.
2. **Coefficient field:** \(\mathbb Q\), \(\mathbb R\), finite field, or universal field.
3. **Operators and conventions:** matrices, orientations, masses, connection, inner products.
4. **Hypotheses:** all rank, positivity, regularity, and genericity assumptions.
5. **Statement:** one falsifiable mathematical claim.
6. **Proof:** symbolic argument or exact finite certificate; numerical evidence separately labelled.
7. **Dependencies:** links to theorem cards whose conclusions are actually used.
8. **Scope boundary:** what the result does not prove.
9. **Status:** PROVED / EXACT_CERTIFICATE / NUMERIC / CONDITIONAL / OPEN / REJECTED.

A workflow pass is recorded as verification evidence, not as a mathematical theorem. A theorem dependency is accepted only if the cited result supplies the precise hypothesis needed by the downstream proof.

## 10. Canonical source files

- [Unified Adiprasito–Q6 dossier](ADIPRASITO_Q6_UNIFIED_LAWS_DOSSIER.md)
- [Adiprasito G-conjecture / Q6 transfer audit](ADIPRASITO_G_CONJECTURE_Q6_TRANSFER_AUDIT_2026-12-09.md)
- [Q6 genus-129 handlebody and double](../docs/Q6_PL_HANDLEBODY_DOUBLE_THEOREM.md)
- [T197 cubical complex and Hodge theory](../theorems/T197-q6-cubical-complex-hodge.md)
- [T173 Q6 vertex-sector spectral theorem](../theorems/T173-q6-vertex-sector-spectral-theorem.md)
- [T177 FEEC energy excess](../theorems/T177-q6-feec-energy-excess-sector-isotropy.md)
- [T171 covariance-mediated barycentric response](../theorems/T171-covariance-mediated-barycentric-response-law.md)
- [T212 torus Lefschetz theorem](../theorems/T212-torus-lefschetz.md)
- [AHK Boolean-matroid Chow theorem](../theorems/Q6_FULL_HODGE12_AHK_PERMUTOHEDRAL_THEOREM.md)
- [Giesler / Kodaira–Spencer theorem](../theorems/Q6_PERMUTOHEDRAL_KODAIRA_SPENCER_TORELLI_THEOREM.md)

---

**Conclusion.** The programme is not one giant theorem with many numerical decorations. It is a directed family of theorem chains. The only route to Adiprasito's Theorem 9.2 is the PL railway → face-ring/socle → biased-pairing chain on one and the same carrier. The original Q6, FEEC, AHK, toric, barycentric, and PSU laws are genuine parallel results; they join that chain only through explicitly proved structure-preserving maps.
