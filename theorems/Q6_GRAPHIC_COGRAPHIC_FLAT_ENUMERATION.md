# Exact low-rank flat enumeration for the Q6 graphic matroid

**Status:** exact for completed strata; higher strata are explicitly cutoff-aware. This is a reproducible combinatorial enumeration, not yet a computation of the full AHK Chow ring.

## 1. Graphic flats as connected partitions

Let (G=Q_6) be the one-skeleton of the six-cube, with vertices
\(\{0,\ldots,63\}\) and edges \(v\leftrightarrow v\oplus 2^i\), for
\(0\le i<6\). A flat of the graphic matroid (M(G)) is a set of edges
closed under adding every edge whose endpoints are already connected in the
selected spanning subgraph.

Equivalently, it is determined uniquely by a partition of the 64 vertices
into connected blocks; the flat consists of all cube edges internal to the
blocks. For a connected graph, a rank-(k) flat has (64-k) blocks.

The implementation in `scripts/q6_graphic_flats.py` starts with the discrete
partition and recursively merges blocks joined by a cube edge. Canonical
first-appearance labels make partition keys unique. Deduplication is exact;
no floating-point arithmetic or random sampling is used.

## 2. Certified strata

The accompanying tests require exact enumeration of the first three strata:

| Matroid rank | Number of flats | Status |
|---:|---:|---|
| 0 | 1 | exact |
| 1 | 192 | exact |
| 2 | 18,336 | exact |

The rank-two count agrees with simplicity and absence of triangles: every
two-element edge set spans a distinct rank-two flat. The implementation
independently obtains this count from connected partitions.

The enumerator accepts a per-stratum cap. If a stratum exceeds the cap, it
returns a strict lower bound and marks `exact: false`; it never labels a
truncated count as complete. The default cap is 50,000, so the first stratum
that exceeds that resource bound terminates the run transparently. This
prevents an accidental memory blow-up when the flat lattice becomes large.

## 3. Cographic matroid

The exact chain-space identity gives
\[
M_{\square}(Q_6)=M(G)^*.
\]
Thus a square-boundary column-matroid flat (F\) is cographic, not a second
independent graphic object. For (S=E\setminus F\), the dual rank formula is
\[
r_{M^*}(F)=|F|-r_M(E)+r_M(S)
          =129-\bigl(|S|-r_M(S)\bigr).
\]
Consequently, cographic rank-(k) flats correspond to complements of
graphic edge subsets of nullity (129-k). This is an exact characterization,
but it does not by itself enumerate those subsets; the cographic flat
strata remain uncomputed here.

## 4. AHK consequence and remaining open work

For either simple rank-63 graphic or rank-129 cographic matroid on 192
elements, the rank-one and rank-two flat counts already give 18,528
nonempty proper flats. The AHK degree-one presentation has one independent
linear relation per connected matroid, hence
\[
\dim A^1(M)\ge 18,528-1=18,527.
\]
**Correction to any earlier shorthand:** this is the bound obtained from
the known rank-one and rank-two flats alone. A full count of all flats, a
basis of each Chow degree, multiplication matrices, and exact
Hodge--Riemann signatures have not been computed. The AHK hard Lefschetz and
Hodge--Riemann theorems apply abstractly to an ample class, but their explicit
matroid-specific certificates remain **OPEN**.

The rank-six Hodge-12 matroid and its permutohedral Chow ring are a separate
object; none of its Hilbert numbers or multiplication matrices are transferred
to these graphic/cographic matroids.
