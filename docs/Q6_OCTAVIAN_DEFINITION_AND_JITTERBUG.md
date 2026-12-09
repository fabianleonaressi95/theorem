# What “octavian” means in Adiprasito §7 and §9 — Q6/Jitterbug comparison

**Status: definition checked against the paper; Q6 candidate partially screened; no railway certificate yet.**

## 1. The source definition

In *Combinatorial Lefschetz Theorems Beyond Positivity*, §7 (PDF pp. 57–59), Adiprasito defines “octavian” as an additional **topological simplicity condition** on a railway or métro. It is not defined by an octahedron, an eight-vertex cube, a pair of tetrahedra, or a Jitterbug mechanism.

For a degree-(k) railway, the conditions (5) and (6) require, for every initial segment, the regular-neighbourhood piece and its complementary rational manifold in (U) to be ((k-2))-acyclic. The hereditary condition then recursively requires the local (U_w) in each vertex link to be a hereditary octavian métro/railway, with the specified initial-segment regular-neighbourhood ball.

In §9.3 (PDF pp. 80–81), for an ambient manifold (M), the modified conditions (5′) and (6′) require the maps of the initial-segment neighbourhood and its complementary manifold into (M) to induce homology injections through dimension (k-2). The paper says that a (octavian) métro in (M) is a codimension-zero railway satisfying Conditions (1)–(3), (5′), and (6′); the railway still has the envelope condition (4).

References:
- Adiprasito, §§7.1–7.2, especially the definition on PDF p. 58.
- Adiprasito, Theorem 9.2 and §9.3, especially the modified conditions (5′)–(6′) on PDF p. 81.
- PDF: https://webusers.imj-prg.fr/~karim.adiprasito/bpa.pdf

## 2. Specialization to our Q6 case

Our ambient object is a closed combinatorial 3-manifold, so (d=4). The republic/tabula candidate Q6 is a graph, so its railway degree is (k=2). Hence
[
k-2=0.
]
Thus (5′) and (6′) reduce to injectivity on (H_0(-;\mathbb Q)). Since the ambient (M\cong\#^{129}(S^1\times S^2)) is connected, a nonempty submanifold mapping into (M) can have injective (H_0) only if it is connected. The same applies to the complementary manifold.

This gives a concrete first screen: for every initial segment (W), both the candidate neighbourhood and its complement must be connected. Connectivity of a graph prefix alone is not enough; the actual regular-neighbourhood objects and their maps still have to be constructed.

## 3. Exact Q6 graph-order screen added to this PR

The 6-bit binary-reflected Gray order has 64 states and consecutive states differ in one coordinate. The new script checks all 63 nonempty proper prefixes and all 63 nonempty proper suffixes in the induced Q6 graph. Every one is connected.

- Script: `scripts/audits/q6_octavian_h0_screen.py`
- CI workflow: `.github/workflows/q6-octavian-h0-screen.yml`

This is a graph-level necessary-condition screen. If the eventual regular-neighbourhood pieces and their complements are proved to deformation-retract to the corresponding prefix/suffix subgraphs, it supplies the required (H_0)-injectivity. That deformation-retraction identification is **not** established by this script.

## 4. Where the Jitterbug tetrahedra fit — and where they do not

The two parity tetrahedra in each trigram are an exact geometric module: they are the two complementary diagonal systems on the six square faces of the trigram cube. Their lift to Q6 accounts for the (48+48) same-factor plaquettes, with 144 mixed plaquettes.

This does **not** make the module “octavian” in Adiprasito's technical sense. The Jitterbug pair may be used as local geometric data when designing the cubical blocks, ports, and face-link structures of a candidate railway. To earn the adjective *octavian*, however, the resulting railway must satisfy the homological conditions (5′)–(6′), Conditions (1)–(3), the envelope condition (4), and hereditary link compatibility.

Accordingly, use these labels separately:
- **Jitterbug/tetrahedral module:** exact static parity-tetrahedron and square-diagonal structure (certified).
- **Q6 Gray order:** exact graph-level prefix/suffix connectivity screen (certified).
- **Octavian railway in the sense of Adiprasito:** open until the geometric regular-neighbourhood, complement, local-link, and envelope certificates are supplied.

## 5. Current conclusion

The term “octavian” has a precise mathematical meaning in the paper: topological acyclicity/injectivity conditions plus hereditary compatibility. The paper does not explain an etymology linking the word to eight states or to octonions. We therefore do not infer such an etymology.

The Jitterbug pair gives a useful geometric model for Q6, but it is not itself the definition or proof of octavianity.
