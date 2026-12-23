# T312 — Jessen eight-circle subfamilies versus the tetrahedral section candidate

**Status:** exhaustive standard-library audit executed successfully. The result is **zero** Jessen eight-circle subsets with the exact intersection graph derived from Kabai's supplied Wolfram-code extract: the eight face circles of the two interpenetrating tetrahedra. The exact similarity to the rational T308 section equations is certified; independent retrieval of the complete Cloud notebook and final graphics assembly remains pending.

## 1. Source attribution and scope

Sándor Kabai is the documented source of the eight-circle construction: *Eight circles of the sphere* (Wolfram Community, 20 September 2023), with a linked Wolfram Cloud notebook. The Cloud page currently does not expose readable source code. The supplied Wolfram-code extract nevertheless specifies the face-triangle scale, tetrahedral rotation and z-translation. T308 derives the resulting exact similarity to the rational section equations. The remaining source limitation concerns independent retrieval of the full notebook and confirmation of its final graphics assembly.

A related but distinct paper is T. Tarnai, P. W. Fowler, and S. Kabai, “Packing of regular tetrahedral quartets of circles on a sphere,” *Proceedings of the Royal Society A* 459 (2003), 2847–2859, DOI 10.1098/rspa.2003.1160. It studies N rigid tetrahedral quartets (4N circles), their packing graphs, symmetry, optimization, and rigidity. It is a distinct packing problem and is not the source of the 2023 construction's equations.

Primary references:
- https://community.wolfram.com/t/eight-circles-of-the-sphere/22848
- https://www.wolframcloud.com/obj/c9fd2b1f-6e82-4045-a4cb-d76873860326
- https://doi.org/10.1098/rspa.2003.1160

## 2. Exact circle-intersection criterion

For a sphere |x|^2=R^2 and two plane sections n1·x=d1, n2·x=d2, write a=d1/(R|n1|), b=d2/(R|n2|), and c=(n1·n2)/(|n1||n2|). For nonparallel planes, the squared distance from the origin to their intersection line, divided by R^2, is

    (a^2 - 2cab + b^2)/(1-c^2).

The two circle sections meet in two points exactly when this quantity is less than 1; equality is tangency; greater than 1 means no real intersection.

### Jessen

The sections are on |x|^2=5, with v·x=5/2 and |v|^2=5. Hence a=b=1/2, and for c=v·w/5,

    d(0,line)^2/R^2 = 1/[2(1+c)].

Thus distinct non-antipodal sections meet in two points iff c>-1/2, equivalently v·w>=-2 because the dot product is integral. Antipodal normals give distinct parallel planes and disjoint circles.

### Kabai/T308 tetrahedral face-circle model

The exact similarity derived in T308 sends Kabai's unit-edge tetrahedral face construction to |x|^2=3 and four tetrahedral direction vectors u_i=(1,1,1),(1,-1,-1),(-1,1,-1),(-1,-1,1), with the eight face planes u_i·x=±1. The four pairs on the same axis are parallel and disjoint; sections on different axes intersect twice. Therefore the Kabai/T308 source-extract model has intersection graph K_{2,2,2,2}, the complete four-partite graph with four parts of size two; its complement is a perfect matching.

**Source boundary:** the graph is an exact consequence of the geometry in the supplied Wolfram-code extract and its certified T308 similarity. The complete Cloud notebook has not yet been independently retrieved, so the final eight-object graphics assembly and any extra curve labels remain to be checked against the full source.

## 3. Exhaustive Jessen subset search

There are C(24,8)=735471 candidate eight-element subsets. The script tests each subset using the exact integer predicate above. A subset matches the Kabai/T308 source-extract graph iff every selected Jessen circle has exactly one non-neighbor among the other seven selected circles.

The script then partitions any matches into orbits under the full signed-coordinate-permutation group of order 48.

### Executed result

Command:

    python3 scripts/audits/t312_jessen_kabai_eight_subsets.py

Output:

    T312 exact eight-circle subset classification: PASS
    Jessen oriented circles: 24
    Target graph: K_{2,2,2,2} (Kabai/T308 source-extract model)
    Jessen 8-subsets with target induced graph: 0
    Orbits under signed coordinate permutations (order 48): 0
    Orbit-size distribution: empty

The run completed successfully using the Python standard library. The enumeration considered all 735471 eight-subsets; no subset satisfies the target induced graph. Since the candidate set is empty, the orbit decomposition is empty as well.

## 4. Interpretation

- **PROVED:** no eight-circle subfamily of the 24 Jessen sections defined in T311 has induced intersection graph K_{2,2,2,2}; hence no circle-incidence-preserving bijection, including a Möbius map of the sphere, can identify Kabai's eight-circle configuration with a Jessen eight-subfamily.
- This rules out a graph-isomorphism match between a Jessen eight-subfamily and the Kabai/T308 source-extract family. Since Möbius and projective transformations preserve curve intersection incidence, it also rules out such a transformation carrying the full eight-circle family onto a Jessen eight-subfamily.
- It does **not** rule out a different subset size, a different circle selection, a non-incidence-based correspondence, or a more general mapping of the full Kabai construction.
- It does not settle any broader correspondence involving only selected arcs, non-bijective maps, different Jessen objects, or additional structures not represented by the eight-circle incidence graph. Full notebook retrieval remains desirable to verify the complete rendering.
- Cross-ratios and S4-equivariance are not the next step for this empty candidate search. The next valid step is source extraction from Kabai's Wolfram Cloud notebook, followed by a fresh exact incidence graph computed from the actual source equations.

## 5. Epistemic labels

| Statement | Status |
|---|---|
| Jessen pair-intersection criterion v·w>=-2 | PROVED |
| Kabai/T308 source-extract face-circle graph is K_{2,2,2,2} | EXACT_CERTIFICATE |
| Exhaustive enumeration over all 735471 Jessen 8-subsets | EXECUTED / PASS |
| Number of matching Jessen subsets | EXACT_RESULT: 0 |
| Number of signed-permutation orbits | EXACT_RESULT: 0 |
| Exact graph of the supplied Kabai face-circle extract | EXACT_CERTIFICATE |\n| Independent verification against the complete Cloud notebook's final graphics assembly | CONDITIONAL / OPEN |
| Möbius/projective equivalence with Kabai's actual construction | OPEN |
| Equivariant S4 identification with Kabai's notebook | OPEN |

No full geometric equivalence or physical interpretation is asserted.
