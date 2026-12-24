# Q6 × Adiprasito Theorem 9.2: target crosswalk and proof-obligation matrix

**Date:** 2026-12-09  
**Status:** source-checked research formalization; no new Lefschetz theorem claimed.  
**Primary source:** Karim Adiprasito, *Combinatorial Lefschetz Theorems Beyond Positivity*, arXiv:1812.10454, §§7.1 and 9.2–9.4 (especially pp. 57–58 and 80–82).

## 1. Correct statement and terminology

Theorem 9.2 is the **manifold** theorem, not Theorem I for PL spheres and not Theorem 9.1 for rational homology spheres.

For a triangulated rational `(d-1)`-manifold `M`, it asserts the existence of open dense sets of admissible Artinian/socle reductions and degree-one Lefschetz elements such that
[
  ell^{d-2k}: B^k(M) longrightarrow B^{d-k}(M)
]
is an isomorphism for every `k <= d/2`. Here `B^*(M)` is the Artinian reduction modulo the interior socle. The theorem also asserts biased Poincaré non-degeneracy on squarefree monomial ideals in the stated combinatorial / degree range.

In §9.3, Adiprasito keeps railway Conditions (1)–(4) from §7.1 and replaces the octavian acyclicity conditions (5)–(6) by ambient homology-injection conditions (5′)–(6′). A manifold métro is codimension zero and satisfies Conditions (1)–(3), (5′), and (6′). **Condition (4), the hypersurface-envelope identity, is not listed as an additional métro condition in §9.3.** It must not be silently imposed on the manifold métro, nor confused with the separate algebraic transfer in §9.4.

The retained geometric conditions mean:
1. Every initial-segment star union is a regular-neighbourhood manifold and strongly deformation retracts to the prescribed induced subcomplex; the star-union identity must hold in one common triangulation.
2. Its trace on the boundary is a regular neighbourhood in the boundary.
3. At each terminal vertex, the corresponding link piece is a regular-neighbourhood submanifold in the vertex link, and its complementary piece has the required regular-neighbourhood homotopy type.
5′–6′. The neighbourhood piece and its complementary manifold piece, mapped into the ambient manifold, induce injections in rational homology through degree `k-2`.

## 2. Two valid, non-interchangeable Q6 targets

There are two mathematically legitimate applications. They answer different questions and their certificates cannot be mixed.

### Track A — the 3-dimensional non-spherical manifold

Let `H` be the genus-129 PL handlebody built from the Q6 graph and let
[
 M_3=D(H)cong #^{129}(S^1	imes S^2).
]
The induced core `K` is the exact 3-subdivision of Q6, with `448` vertices, `576` edges, no triangles, and cycle rank `129`. Thus `dim K=1`, `d=4`, and the railway degree is `k=2`, exactly at the §9.3 bound `dim K <= d/2-1`.

Theorem 9.2's nontrivial Lefschetz maps in this dimension are
[
 ell^4:B^0(M_3)	o B^4(M_3),qquad
 ell^2:B^1(M_3)	o B^3(M_3),
]
with the degree-two map `ell^0:B^2 -> B^2` being the identity. Conditions (5′)–(6′) require only `H_0`-injectivity because `k-2=0`.

**Existing repository evidence for Track A**
- `theorems/T167-q6-square-complex-4d-handlebody-thickening.md` and `docs/Q6_PL_HANDLEBODY_DOUBLE_THEOREM.md`: explicit handlebody, boundary, double, and induced core.
- `docs/Q6_CUBICAL_RAILWAY_NEIGHBOURHOODS.md`: product midpoint pieces and their graph deformation-retraction model; this proves the H0 gate for that cubical model, not the full star-based railway.
- `docs/Q6_THEOREM_9_2_BRIDGE.md`, §§3I and 3G: relative-star refinement, connected prefix neighbourhoods and complements, and local link-cut checks. The recorded finite gate covers all 447 proper core prefixes.

**Still OPEN for Track A**
- Condition (1): exact common-triangulation star-union identities and strong deformation retractions for every prefix. Euler-characteristic agreement and connectedness do not prove a deformation retraction.
- Condition (2): a complete boundary regular-neighbourhood certificate for the same prefix pieces.
- Condition (3): terminal-link neighbourhood and complementary-piece homotopy equivalences, recursively compatible with the filtration.
- The exact Artinian/socle quotient `B^*(M_3)`, its multiplication tables, and the two nontrivial Lefschetz maps.
- Biased Poincaré non-degeneracy for every required squarefree monomial ideal.

This is the direct **genuine-manifold** route: unlike a sphere target, `M_3` has nontrivial first and second homology. It is the most economical route to a non-spherical instance of Theorem 9.2, but the métro and algebraic gates are not yet closed.

### Track B — the 6-dimensional sphere with the cubical 2-skeleton

Let `C=[0,1]^6`, take its full-boundary PL double `M_6=D(C)\cong S^6`, and take the cubical 2-skeleton `Delta=C^(2)` (or its documented face-centre subdivision). Then `dim Delta=2`, `d=7`, and `k=3`, again at the integral bound `dim Delta <= d/2-1`.

The required manifold-métro injections now run through degree
[
 k-2=1.
]
Since `H_1(S^6;Q)=0`, injectivity forces `H_1(N_W U;Q)=H_1(C_W;Q)=0` for every required prefix and complementary piece. H0 connectivity alone is not enough.

The nontrivial Lefschetz maps are
[
 ell^7:B^0(M_6)	o B^7(M_6),quad
 ell^5:B^1(M_6)	o B^6(M_6),quad
 ell^3:B^2(M_6)	o B^5(M_6),quad
 ell:B^3(M_6)	o B^4(M_6).
]

**Existing repository evidence for Track B**
- `research/Q6_THEOREM_9_2_TARGET_AND_RAILWAY_DEGREE_AUDIT_2026-12-09.md`: correct dimension and degree-one gate.
- `research/Q6_CODIM_ZERO_METRO_FILTERED_NEIGHBOURHOODS_2026-12-09.md`: face-centre republic, common order, ambient model and the still-open global métro realization.
- `research/Q6_METRO_CODIM2_AND_CAP_HOMOLOGY_2026-12-09.md` and `research/Q6_METRO_CODIM3_LINK_DISKS_2026-12-09.md`: exact local link gates.
- `research/Q6_METRO_CODIM4_6_LINK_SCREEN_2026-12-09.md`: higher-codimension incidence diagnostic, explicitly not a PL recognition theorem.
- Open integration PR [#1192](https://github.com/fabianleonaressi95/theorem/pull/1192): its latest all-face link-gate workflow is successful. Its selected-3D-link theorem recognizes PL 3-manifolds with boundary, not automatically 3-balls; the PR is currently five commits behind `main` and non-mergeable.
- `theorems/T204-lefschetz-existence-audit.md`, `theorems/T211-lefschetz-relative-full.md`, and `theorems/T212-torus-lefschetz.md` concern different carriers or rings; none supplies the global `B^*(M_6)` Artinian/socle computation required here.

**Still OPEN for Track B**
- One actual codimension-zero PL métro in the chosen ambient triangulation.
- Conditions (1)–(3) for that same métro, including all terminal complementary-link homotopy equivalences.
- The actual prefix/complement maps (5′)–(6′) through H1.
- The global Artinian/socle algebra, all four Lefschetz maps, and biased Poincaré non-degeneracy.

Because `S^6` is also a rational homology sphere, Theorem 9.1 is an alternative theorem-level route for this target. Track B is therefore a stronger application to the cubical 2-skeleton, but it is not the shortest route to a genuinely non-spherical application of Theorem 9.2.

## 3. Non-transfer rules

The following implications are invalid and must be rejected by the theorem register and all future audits:

- The 3D H0 gate does not imply the 6D H0+H1 gate.
- The 6D local link-prefix audits do not construct the 3D handlebody métro.
- A PL 3-manifold-with-boundary recognition theorem does not imply that the selected 3-complex is a 3-ball.
- A connected star union, an Euler-characteristic comparison, or a list of local link types does not by itself prove Condition (1)'s strong deformation retraction.
- The torus Lefschetz calculation T212 does not establish the face-ring Artinian/socle Lefschetz maps for either `M_3` or `M_6`.
- A single rational Lefschetz element for one fixed reduction would be a witness only; it would not prove the open-dense quantifiers over reductions and elements.

## 4. Recommended proof order

For a first non-spherical Theorem 9.2 application, prioritize Track A:
1. Freeze the exact common triangulation of `M_3`, `H`, and the induced core `K`.
2. Complete Condition (1) for every prefix, including explicit simplicial collapse/SDR certificates.
3. Complete Condition (2) on `partial H`.
4. Complete Condition (3) and its hereditary terminal-link maps.
5. Freeze (5′)–(6′) as the already-tested H0 gate on the exact same geometric pieces.
6. Only then construct `A(M_3)`, the interior-socle quotient `B^*(M_3)`, exact multiplication matrices, the generic determinant witnesses, and the squarefree-ideal biased pairings.

Keep Track B as a separate, stronger target. Do not copy any 3D certificate into its ledger.

## 5. Status

| Obligation | Track A: `M_3` | Track B: `S^6` |
|---|---|---|
| Ambient combinatorial manifold | **EXACT_CERTIFICATE** | **EXACT_CERTIFICATE** |
| Q6 tabula / republic | **EXACT_CERTIFICATE** | **EXACT_CERTIFICATE** |
| Required H0/H1 injection gates | **EXACT_CERTIFICATE** for the stated candidate pieces / H0 only | **NUMERIC / local screens only**; actual H0+H1 maps OPEN |
| Métro Conditions (1)–(3) | **OPEN** | **OPEN** |
| Artinian/socle Lefschetz maps | **OPEN** | **OPEN** |
| Biased Poincaré / Hall–Laman | **OPEN** | **OPEN** |
| Theorem 9.2 application | **OPEN** | **OPEN** |

No row above marks Theorem 9.2 as proved. The exact status of each certificate is restricted to its stated triangulation and object.

## References

- Adiprasito, *Combinatorial Lefschetz Theorems Beyond Positivity*, arXiv:1812.10454, §§7.1, 9.2–9.4: https://arxiv.org/abs/1812.10454
- Q6 repository bridge: `docs/Q6_THEOREM_9_2_BRIDGE.md`
- 6D target correction: `research/Q6_THEOREM_9_2_TARGET_AND_RAILWAY_DEGREE_AUDIT_2026-12-09.md`
