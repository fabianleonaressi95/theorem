# Exact graphic flat enumeration through rank five and Chow degree-one lower bound for Q6

**Status:** exact graphic flat counts through rank five; the resulting Chow-ring statement is a rigorous lower bound, not an exact dimension. Cographic rank-three and higher strata remain open.

## 1. Graphic flats as connected partitions

Let G=Q6 be the one-skeleton of the six-cube, with vertices {0,...,63} and edges v <-> v XOR 2^i, for 0 <= i < 6. A flat of the graphic matroid M(G) is a set of edges closed under adding every edge whose endpoints are already connected in the selected spanning subgraph.

Equivalently, it is determined uniquely by a partition of the 64 vertices into connected blocks; the flat consists of all cube edges internal to the blocks. For a connected graph, a rank-k flat has 64-k blocks. The rank contribution of a block B is |B|-1.

The implementation in scripts/q6_graphic_flats.py uses canonical connected-partition enumeration with a hard memory cap for the first strata, and exact connected-block/matching counters for ranks three through five. No millions-element flat family is materialized.

## 2. Exact graphic strata

| Matroid rank | Number of flats | Method |
|---:|---:|---|
| 0 | 1 | connected partitions |
| 1 | 192 | connected partitions |
| 2 | 18,336 | connected partitions |
| 3 | 1,160,560 | exact connected-block classification |
| 4 | 54,734,880 | exact connected-block and 2-matching count |
| 5 | 2,050,433,248 | exact connected-block and 3-matching count |

### Rank three

The exhaustive block-size types are 4, 3+2, and 2+2+2:
- one connected 4-vertex block: 5,360;
- one connected 3-vertex block and one disjoint edge: 168,960;
- three pairwise vertex-disjoint edges: 986,240.

Their sum is 1,160,560.

### Rank four

The exhaustive block-size types are 5, 4+2, 3+3, 3+2+2, and 2+2+2+2:
- one connected 5-vertex block: 31,680;
- one connected 4-vertex block and a disjoint edge: 916,800;
- two disjoint connected 3-vertex blocks: 406,080;
- one connected triple and two disjoint edges outside it: 13,971,840;
- four pairwise vertex-disjoint edges: 39,408,480.

Their sum is 54,734,880. For an induced graph with m edges, the number of unordered pairs of disjoint edges is C(m,2) - sum_v C(deg(v),2). Four-edge matchings are counted by summing complementary two-matching counts over all disjoint selected edge pairs and dividing by six.

### Rank five

The exhaustive block-size types are 6, 5+2, 4+3, 4+2+2, 3+3+2, 3+2+2+2, and 2+2+2+2+2:
- one connected 6-vertex block: 191,104;
- one connected 5-vertex block and a disjoint edge: 5,262,720;
- disjoint connected blocks of sizes 4 and 3: 4,355,520;
- one connected 4-vertex block and a disjoint pair of edges: 73,593,120;
- two disjoint connected triples and a disjoint edge: 65,191,680;
- one connected triple and a 3-edge matching in its complement: 722,142,720;
- a 5-edge matching: 1,179,696,384.

Their sum is 2,050,433,248. The 3-matching counter regards cube edges as vertices of the line graph. A 3-matching is an independent triple in that line graph. Inclusion-exclusion over conflict edges gives
[
\binom{m}{3}-q(m-2)+\sum_{e\in E(G)}\binom{\deg_{L(G)}(e)}{2}-\sum_{v\in V(G)}\binom{\deg_G(v)}{3},
]
where q=sum_v C(deg_G(v),2) and deg_L(uv)=deg_G(u)+deg_G(v)-2. The last term is exact because every induced subgraph of Q6 is triangle-free: triangles in its line graph are precisely 3-edge stars. For five-edge matchings, complementary 3-matching counts are summed over unordered pairs of disjoint selected edges and divided by ten, since each 5-matching contains exactly C(5,2)=10 such pairs. The divisibility is checked in code. The formula was independently checked against direct matching recursion on 1,000 sampled induced subgraphs.

The connected-block types are disjoint and exhaustive: they are exactly the integer partitions of the rank contribution 5, with every non-singleton block required to induce a connected subgraph. Differing block sizes give canonical ordering; repeated block sizes are counted as unordered combinations.

## 3. Exact consequence for the degree-one Chow dimension

For a connected matroid M on E, the Feichtner--Yuzvinsky/AHK presentation has one degree-one variable x_F for each nonempty proper flat F. Its degree-one linear ideal has rank |E|-1. Therefore
[
\dim A^1(M)=\#\{\text{nonempty proper flats of }M\}-(|E|-1).
]

For the graphic matroid M(G), the exact known strata of ranks one through five provide
[
192+18,336+1,160,560+54,734,880+2,050,433,248
=2,106,347,216
]
distinct nonempty proper flats. Since |E|=192, the linear relations have rank 191, and hence
[
\boxed{\dim A^1(M(G))\ge 2,106,347,216-191=2,106,347,025.}
]

This is a rigorous lower bound, not an equality. Graphic flat strata of ranks six through 62 remain unenumerated, so the exact degree-one dimension remains OPEN.

## 4. Cographic matroid

The exact chain-space identity gives
[
M_{\square}(Q_6)=M(G)^*.
]
For S=E\\F, the dual rank formula is
[
r_{M^*}(F)=|F|-r_M(E)+r_M(S)=129-(|S|-r_M(S)).
]
Consequently, cographic rank-k flats correspond to complements of graphic edge subsets of nullity 129-k. This is an exact characterization, but it does not by itself enumerate those subsets; the cographic flat strata remain uncomputed here.

For either simple rank-63 graphic or rank-129 cographic matroid on 192 elements, the rank-one and rank-two flat counts alone give 18,528 nonempty proper flats. The resulting cographic lower bound remains
[
\dim A^1(M(G)^*)\ge18,528-191=18,337.
]
The graphic rank-three, rank-four, and rank-five counts must not be transferred to the cographic matroid.

## 5. What remains open

A full count of all proper flats is still required for the exact degree-one dimension. Explicit bases in higher Chow degrees, multiplication matrices, primitive subspaces, and exact Hodge--Riemann signatures have not been computed. The abstract AHK hard Lefschetz and Hodge--Riemann theorems apply to an ample class, but their explicit matroid-specific certificates remain OPEN.

The rank-six Hodge-12 matroid and its permutohedral Chow ring are a separate object; none of its Hilbert numbers or multiplication matrices are transferred to these graphic/cographic matroids.
