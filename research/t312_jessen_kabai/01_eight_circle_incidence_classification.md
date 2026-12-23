# T312 — Jessen eight-circle subfamilies versus the tetrahedral section candidate

**Status:** exhaustive standard-library audit executed successfully. The result is **zero** Jessen eight-circle subsets with the target graph of the T308 tetrahedral section candidate. This is a result about the explicit candidate model, not yet a comparison with the exact source coordinates of Kabai's 2023 Wolfram notebook.

## 1. Source attribution and scope

Sándor Kabai is the documented source of the eight-circle construction: *Eight circles of the sphere* (Wolfram Community, 20 September 2023), with a linked Wolfram Cloud notebook. The Cloud page currently does not expose readable source code. T308 therefore records Kabai's source attribution while marking the exact coordinate match of its rational section model as conditional pending notebook extraction.

A related but distinct paper is T. Tarnai, P. W. Fowler, and S. Kabai, “Packing of regular tetrahedral quartets of circles on a sphere,” *Proceedings of the Royal Society A* 459 (2003), 2847–2859, DOI 10.1098/rspa.2003.1160. It studies N rigid tetrahedral quartets (4N circles), their packing graphs, symmetry, optimization, and rigidity. It is not, without a separate coordinate comparison, proof that the 2023 eight-circle illustration has the same incidence graph as the T308 candidate.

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

### T308 tetrahedral section candidate

The T308 candidate uses |x|^2=3 and four tetrahedral normals u_i=(1,1,1),(1,-1,-1),(-1,1,-1),(-1,-1,1), with sections u_i·x=±1. Its four pairs on the same normal axis are parallel and disjoint; sections on different axes intersect twice. Therefore the candidate's intersection graph is K_{2,2,2,2}, the complete four-partite graph with four parts of size two; its complement is a perfect matching.

**Important boundary:** this graph is proved for the T308 rational candidate equations. It must not be presented as an independently extracted graph of Kabai's 2023 notebook until the notebook equations and curve labels are compared.

## 3. Exhaustive Jessen subset search

There are C(24,8)=735471 candidate eight-element subsets. The script tests each subset using the exact integer predicate above. A subset matches the T308 candidate graph iff every selected Jessen circle has exactly one non-neighbor among the other seven selected circles.

The script then partitions any matches into orbits under the full signed-coordinate-permutation group of order 48.

### Executed result

Command:

    python3 scripts/audits/t312_jessen_kabai_eight_subsets.py

Output:

    T312 exact eight-circle subset classification: PASS
    Jessen oriented circles: 24
    Target graph: K_{2,2,2,2} (T308 candidate only)
    Jessen 8-subsets with target induced graph: 0
    Orbits under signed coordinate permutations (order 48): 0
    Orbit-size distribution: empty

The run completed successfully using the Python standard library. The enumeration considered all 735471 eight-subsets; no subset satisfies the target induced graph. Since the candidate set is empty, the orbit decomposition is empty as well.

## 4. Interpretation

- **PROVED:** no eight-circle subfamily of the 24 Jessen sections defined in T311 has induced intersection graph K_{2,2,2,2}.
- This rules out a graph-isomorphism match between a Jessen eight-subfamily and the T308 candidate family.
- It does **not** rule out a different subset size, a different circle selection, a non-incidence-based correspondence, or a more general mapping of the full Kabai construction.
- It does not prove or disprove Möbius/projective equivalence of Kabai's actual notebook construction, whose source coordinates remain to be extracted.
- Cross-ratios and S4-equivariance are not the next step for this empty candidate search. The next valid step is source extraction from Kabai's Wolfram Cloud notebook, followed by a fresh exact incidence graph computed from the actual source equations.

## 5. Epistemic labels

| Statement | Status |
|---|---|
| Jessen pair-intersection criterion v·w>=-2 | PROVED |
| T308 candidate graph is K_{2,2,2,2} | EXACT_CERTIFICATE |
| Exhaustive enumeration over all 735471 Jessen 8-subsets | EXECUTED / PASS |
| Number of matching Jessen subsets | EXACT_RESULT: 0 |
| Number of signed-permutation orbits | EXACT_RESULT: 0 |
| Equality of the T308 candidate graph with Kabai notebook graph | CONDITIONAL / OPEN |
| Möbius/projective equivalence with Kabai's actual construction | OPEN |
| Equivariant S4 identification with Kabai's notebook | OPEN |

No full geometric equivalence or physical interpretation is asserted.
