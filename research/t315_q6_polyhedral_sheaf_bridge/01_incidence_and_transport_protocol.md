# T315 — Q6 polyhedral incidence and sheaf-transport bridge

## Purpose

This note consolidates the exact finite structures established in T308–T314 and defines the next admissible comparison with the Q6 cellular sheaf. It does **not** identify the Kabai, Jessen, and Jitterbug geometries as one polyhedron.

## Inputs already certified in the repository

- **T308 / #1713:** the supplied Kabai construction extract yields a tetrahedral normal frame and, under the stated eight-circle completion, the contact graph (K_{2,2,2,2}). The complete Wolfram Cloud notebook remains a source limitation.
- **T309 / #1714:** the supplied piecewise Extended Jitterbug coordinates and landmark identities are audited algebraically/numerically.
- **T310 / #1715:** at the stated parameter, the Jessen vertex set and Extended Jitterbug vertex set agree up to scale; the Jessen Vesica and Kabai circle invariants differ (3/4 versus 8/9), obstructing a similarity between those individual circles.
- **T311 / #1716:** the complete Jessen and Kabai circle families have different sizes (24 and 8); the global families cannot be bijected.
- **T312 / #1717:** all 735,471 Jessen eight-subsets were checked against the Kabai induced graph (K_{2,2,2,2}), with no match in the stated source-extract model. The local (S_4\cong AGL(2,2)) identification and binary-octahedral lift are certified within their stated scope.
- **T314 / #1719:** a natural/dual (S_4) action on the 64 labels (Q_6=\mathbb F_2^3\times\mathbb F_2^3) preserves the four blocks of sizes (1+7+7+49). The central sign of the binary lift acts trivially on these 64 labels.

## Exact finite certificate added by T315

The companion script independently constructs:

1. the 64 vertices, 192 edges and 240 square faces of the 2-skeleton of the 6-cube;
2. the integral cellular boundary matrices (D_0:C_1\to C_0) (represented by its edge columns) and (D_1:C_2\to C_1) (represented by its square columns);
3. the identity (D_1D_0=0), checked columnwise over the integers;
4. the 24-element natural/contragredient (S_4) action on the *state labels* (\mathbb F_2^3\times\mathbb F_2^3), preservation of the pairing (x\cdot y\pmod2), and the block partition (1+7+7+49).

The state-label action is **not asserted** to preserve the standard six coordinate directions of the Hamming cube. Therefore this certificate does not claim that it acts by cubical cellular automorphisms or that it commutes with the Q6 cellular boundary operators.

## Sheaf-transport problem: precise formulation

For a finite face poset (P(K)), a cellular sheaf consists of a vector space (F(\sigma)) for every cell and restriction maps (F(\sigma\le\tau):F(\sigma)\to F(\tau)) satisfying identity and composition laws. A geometric correspondence (f:K\to L) can transport such data only after its action on cells and incidence relations is specified. A vertex correspondence alone is insufficient.

The next geometric data required are:

- explicit labelled cell complexes for the relevant tetrahedral/pyramidal, Kabai, Jessen, and Jitterbug configurations;
- explicit cell maps (or a common subdivision and cellular maps) on vertices, edges, and faces;
- a declared coefficient field and stalk dimensions;
- restriction maps on every incidence, with composition checked on every flag;
- an equivariance statement with the exact group action on both source and target.

For each proposed map, the implementation must report separately whether it is injective, surjective, a covering, a subdivision equivalence, or merely a map on selected labels. No category is inferred from a drawing.

## Curvature and holonomy boundary

The existing Q6 work distinguishes a flat cellular sheaf from a curved connection. For a flat sheaf, restrictions compose consistently and the cellular coboundary squares to zero. For a covariant connection with nontrivial face holonomy, the covariant composition around a square can be nonzero; it must not be silently substituted for the ordinary sheaf coboundary.

A future T315 extension must therefore compute, independently:

- the sheaf restriction-composition defects on each cell flag;
- the face holonomy around each square;
- the cellular chain/cochain identity for the flat complex;
- the covariant (D_1^{\nabla}D_0^{\nabla}) defect for a curved connection;
- the induced action on cohomology only after an actual chain map has been supplied.

The Forman/Bochner degree-one curvature must be computed from the exact operator and convention in the cited paper. A diagonal-dominance surrogate is not to be relabelled as that curvature.

## Status

- **EXACT_CERTIFICATE:** finite Q6 cell counts, integral (D_1D_0=0), natural/dual (S_4) state-label action, pairing preservation, and (1+7+7+49) block preservation (companion script).
- **INHERITED_WITH_SCOPE:** T308–T314 results as summarized above.
- **OPEN:** a cellular map from the geometric Kabai/Jessen/Jitterbug objects to Q6; a common subdivision; an (S_4)-equivariant chain map; a sheaf pullback/pushforward; a curvature transport theorem; a spin-sensitive lift on all 64 Q6 states.
- **NOT_CLAIMED:** geometric equivalence of the named polyhedra, a global (GL(3,2)\to Spin(3)) lift, or physical PSU interpretation.

## Reproduction

```bash
python3 scripts/audits/t315_q6_polyhedral_sheaf_bridge.py
```

The script uses only the Python standard library. Run it before assigning the label VERIFIED; this PR is a research scaffold and finite-certificate implementation, not a proof of the OPEN geometric/sheaf correspondences.
