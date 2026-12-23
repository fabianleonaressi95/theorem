# T312 — Jessen eight-circle subfamilies versus the Kabai graph

**Status:** OPEN pending execution of the exhaustive audit. This module sharpens T311 by testing whether a selected eight-circle Jessen subfamily has the same pairwise-intersection graph as the eight Kabai circles.

## 1. Exact circle-intersection criterion

For a sphere \(|x|^2=R^2\) and two plane sections
\[
n_1\cdot x=d_1,\qquad n_2\cdot x=d_2,
\]
write \(a=d_1/(R|n_1|)\), \(b=d_2/(R|n_2|)\), and \(c=(n_1\cdot n_2)/(|n_1||n_2|)\). For nonparallel planes, the squared distance from the origin to their intersection line, divided by \(R^2\), is
\[
\frac{a^2-2cab+b^2}{1-c^2}.
\]
The two circle sections meet in two points exactly when this quantity is less than 1; equality is tangency; greater than 1 means no real intersection.

### Jessen

The sections are on \(|x|^2=5\), with \(v\cdot x=5/2\), \(|v|^2=5\). Hence \(a=b=1/2\), and for \(c=v\cdot w/5\),
\[
\frac{d(0,\ell)^2}{R^2}=\frac{1}{2(1+c)}.
\]
Thus distinct non-antipodal sections meet in two points iff \(c>-1/2\), equivalently
\[
v\cdot w>-5/2.
\]
Since the dot product is integral, this is exactly \(v\cdot w\ge -2\). Antipodal normals give distinct parallel planes and disjoint circles.

### Kabai

The four tetrahedral normals have pairwise normalized dot product \(-1/3\). For each normal there are two sections \(u_i\cdot x=\pm1\), which are parallel and disjoint. Every pair of sections belonging to different normal axes intersects twice: the normalized squared line-distance is \(1/3\) or \(1/6\), depending on the product of the two plane signs. Therefore the Kabai circle-intersection graph is exactly
\[
K_{2,2,2,2},
\]
the complete four-partite graph with four parts of size two. Equivalently, its complement is a perfect matching.

## 2. Exhaustive Jessen subset search

There are \(\binom{24}{8}=735471\) candidate eight-element subsets. The script tests each subset using the exact integer predicate above. A subset matches the Kabai graph iff every selected circle has exactly one non-neighbor among the other seven selected circles.

The accepted subsets are then partitioned into orbits under the full signed-coordinate-permutation group of order 48, which preserves the Jessen vertex set and the exact intersection predicate.

Run:
\[
\texttt{python3 scripts/audits/t312\_jessen\_kabai\_eight\_subsets.py}
\]

The script reports:
- the number of matching eight-circle subsets;
- the number and sizes of signed-permutation orbits;
- one coordinate representative for each orbit.

## 3. Interpretation limits

- A matching graph is a **necessary combinatorial condition**, not a proof of Möbius equivalence.
- A matching graph is not sufficient for projective equivalence either: the positions of intersection points and higher incidence data matter.
- A projective transformation of the ambient plane need not preserve the Euclidean sphere; a Möbius transformation of the sphere does preserve generalized circles.
- The next stage, if any matching subfamilies exist, is to compute exact intersection points and Möbius cross-ratios, then test whether the induced action is \(S_4\)-equivariant.

## 4. Epistemic labels

| Statement | Status |
|---|---|
| Jessen pair-intersection criterion \(v\cdot w\ge -2\) | PROVED |
| Kabai graph is \(K_{2,2,2,2}\) | PROVED |
| Exhaustive enumeration implementation | EXACT_ALGORITHM (not yet executed here) |
| Existence/count/orbits of matching Jessen subfamilies | OPEN pending execution |
| Möbius/projective equivalence of a matching subfamily | OPEN |
| Equivariant \(S_4\) identification | OPEN |

No full geometric equivalence or physical interpretation is asserted.
