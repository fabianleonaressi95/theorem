# Q6 graphic flats: exact enumeration through rank six and Chow degree-one lower bound

**Status:** exact graphic flat counts through rank six; the resulting Chow-ring statement is a rigorous lower bound, not an exact dimension. Graphic ranks seven through 62 and cographic rank-three and higher strata remain open.

## 1. Graphic flats as connected partitions

Let G=Q6 be the one-skeleton of the six-cube, with vertices {0,...,63} and edges v ↔ v XOR 2^i, for 0 ≤ i < 6. A flat of the graphic matroid M(G) is determined uniquely by a partition of the 64 vertices into connected blocks; the flat consists of all cube edges internal to those blocks. For a connected graph, a rank-k flat has 64-k blocks. A block B contributes |B|-1 to the matroid rank.

The implementation uses cutoff-aware canonical connected-partition enumeration for ranks zero through two, then exact connected-block and matching counters for ranks three through six. It does not materialize the enormous flat families.

## 2. Exact graphic strata

| Matroid rank | Number of flats | Method |
|---:|---:|---|
| 0 | 1 | connected partitions |
| 1 | 192 | connected partitions |
| 2 | 18,336 | connected partitions |
| 3 | 1,160,560 | exact connected-block classification |
| 4 | 54,734,880 | connected blocks and 2-matchings |
| 5 | 2,050,433,248 | connected blocks and 3-matchings |
| 6 | 63,513,079,176 | all eleven connected-block types |

### Rank three

The exhaustive block-size types are 4, 3+2, and 2+2+2:
- one connected 4-vertex block: 5,360;
- one connected 3-vertex block and one disjoint edge: 168,960;
- three pairwise vertex-disjoint edges: 986,240.

Their sum is 1,160,560.

### Rank four

The exhaustive types are 5, 4+2, 3+3, 3+2+2, and 2+2+2+2:
- one connected 5-vertex block: 31,680;
- one connected 4-vertex block and a disjoint edge: 916,800;
- two disjoint connected triples: 406,080;
- one connected triple and two disjoint edges: 13,971,840;
- a 4-edge matching: 39,408,480.

Their sum is 54,734,880. Two-matchings in an induced graph with m edges are counted by C(m,2)-Σ_v C(deg(v),2). Four-matchings are counted by summing complementary 2-matching counts over unordered pairs of disjoint selected edges and dividing by six.

### Rank five

The exhaustive types are 6, 5+2, 4+3, 4+2+2, 3+3+2, 3+2+2+2, and 2+2+2+2+2:
- one connected 6-vertex block: 191,104;
- one connected 5-vertex block and a disjoint edge: 5,262,720;
- disjoint connected blocks of sizes 4 and 3: 4,355,520;
- one connected 4-vertex block and a disjoint 2-edge matching: 73,593,120;
- two disjoint connected triples and a disjoint edge: 65,191,680;
- one connected triple and a 3-edge matching in its complement: 722,142,720;
- a 5-edge matching: 1,179,696,384.

Their sum is 2,050,433,248. For a triangle-free induced graph, the 3-matching count is obtained by inclusion-exclusion in its line graph:
C(m,3)-q(m-2)+Σ_e C(deg_L(e),2)-Σ_v C(deg(v),3),
where q=Σ_v C(deg(v),2) and deg_L(uv)=deg(u)+deg(v)-2. The last term counts all line-graph triangles, which are exactly 3-edge stars because Q6 is triangle-free. The formula was checked against direct matching recursion on 1,000 sampled induced subgraphs. Five-matchings are obtained by summing complementary 3-matching counts over unordered disjoint edge pairs and dividing by ten.

### Rank six: complete exact census

The eleven exhaustive block-size types, whose rank contributions sum to six, are:
- one connected 7-vertex block (7): 1,161,984;
- one connected 6-vertex block and a disjoint edge (6+2): 30,808,704;
- disjoint connected blocks of sizes 5 and 3 (5+3): 24,703,680;
- two disjoint connected 4-vertex blocks (4+4): 11,541,960;
- one connected 5-vertex block and a disjoint 2-edge matching (5+2+2): 409,791,360;
- disjoint connected 4- and 3-vertex blocks and a disjoint edge (4+3+2): 678,316,800;
- one connected 4-vertex block and a disjoint 3-edge matching (4+2+2+2): 3,687,744,000;
- three pairwise disjoint connected triples (3+3+3): 100,149,120;
- two disjoint connected triples and a disjoint 2-edge matching (3+3+2+2): 4,899,974,400;
- one connected triple and a disjoint 4-edge matching (3+2+2+2+2): 26,180,501,760;
- a 6-edge matching (2+2+2+2+2+2): 27,488,385,408.

Their sum is 63,513,079,176. Connected-block classes are counted by connected induced-subset growth and disjointness. The 2- and 3-matching classes use the exact degree and triangle-free line-graph formulae above. Four-matchings use complementary 2-matching counts.

The C++17 certificate in scripts/q6_rank6_matching_certificate.cpp independently computes the 6-matching count in two ways:
1. sum complementary 2-matching counts over all 4-edge matchings and divide by 15;
2. sum complementary 3-matching counts over all 3-edge matchings and divide by 20.
It checks that there are exactly 39,408,480 four-edge matchings, verifies both divisibilities, and aborts if the two six-matching totals disagree. The same executable also computes the 3+2+2+2+2 stratum by summing 4-matching counts over the complements of all connected triples.

For the 3+3+3 type, the algorithm selects an unordered pair of connected triples and then a third triple in the complement. Each unordered set of three blocks is therefore counted exactly three times, so the divisor is three.

## 3. Exact consequence for the degree-one Chow dimension

For a connected matroid M on E, the Feichtner--Yuzvinsky/AHK presentation has one degree-one variable x_F for each nonempty proper flat F. Its degree-one linear ideal has rank |E|-1. Therefore

dim A^1(M) = number of nonempty proper flats of M - (|E|-1).

For the graphic matroid M(G), the exact known strata of ranks one through six provide

192 + 18,336 + 1,160,560 + 54,734,880 + 2,050,433,248 + 63,513,079,176
= 65,687,642,720

distinct nonempty proper flats. Since |E|=192, the linear relations have rank 191, and hence

dim A^1(M(G)) ≥ 65,687,642,720 - 191 = 65,687,642,529.

This is a rigorous lower bound, not an equality. Graphic flat strata of ranks seven through 62 remain unenumerated, so the exact degree-one dimension remains OPEN.

## 4. Cographic matroid

The exact chain-space identity gives M_square(Q6)=M(G)*. For S=E\F, the dual rank formula is

r_(M*)(F) = 129 - (|S|-r_M(S)).

Consequently, cographic rank-k flats correspond to complements of graphic edge subsets of nullity 129-k. This is an exact characterization, but it does not by itself enumerate those subsets; the cographic flat strata remain uncomputed here.

For either simple rank-63 graphic or rank-129 cographic matroid on 192 elements, the rank-one and rank-two flat counts alone give 18,528 nonempty proper flats. The resulting cographic lower bound remains

dim A^1(M(G)*) ≥ 18,528 - 191 = 18,337.

The graphic rank-three through rank-six counts must not be transferred to the cographic matroid.

## 5. What remains open

A full count of all proper flats is still required for the exact degree-one dimension. Graphic ranks seven through 62 and cographic rank-three and higher strata remain open. Explicit bases in higher Chow degrees, multiplication matrices, primitive subspaces, and exact Hodge--Riemann signatures have not been computed. The abstract AHK hard Lefschetz and Hodge--Riemann theorems apply to an ample class, but their explicit matroid-specific certificates remain OPEN.

The rank-six Hodge-12 matroid and its permutohedral Chow ring are a separate object; none of its Hilbert numbers or multiplication matrices are transferred to these graphic/cographic matroids.
