# Jitterbug cycle count and Wyler's fine-structure expression

**Status:** exact bookkeeping audit; no physical derivation of the fine-structure constant is claimed.

## 1. Wyler expression and the origin of its prefactor

The historical Wyler expression is
\[
\alpha_W=\frac{9}{8\pi^4}
\left(\frac{\pi^5}{2^4\,5!}\right)^{1/4}
\approx \frac{1}{137.0360824}.
\]

Using the volume factors appearing in this construction,
\[
V(D^5)=\frac{\pi^5}{2^4\,5!},\qquad
V(Q^5)=\frac{8\pi^3}{3},\qquad
V(S^4)=\frac{8\pi^2}{3},
\]
one obtains
\[
\frac{8\pi}{V(Q^5)V(S^4)}
=\frac{8\pi}{(8\pi^3/3)(8\pi^2/3)}
=\frac{9}{8\pi^4}.
\]
Thus the integer 9 is exactly the product \(3\cdot3\) from the two volume normalizations. In this formula it is not introduced as a loop count.

The numerical agreement is not by itself a physical derivation. The historical status and objections must remain attached to any use of \(\alpha_W\); the physical justification of Wyler's construction is not settled.

## 2. What the current Gray/Jitterbug implementation actually counts

The repository's Jitterbug kinematics defines:
- 12 joints (cuboctahedron vertices);
- 24 rigid struts (the framework edge set);
- 8 rigid triangular panels, indexed by sign triples in \(\{\pm1\}^3\).

For the connected strut graph, the graph cycle rank is
\[
\beta_1(G)=E-V+1=24-12+1=13.
\]
This is the dimension of the graph's cycle space. It is not the number of visually traceable closed walks, and it is not the count of triangular panels. The eight panels are a separate geometric family.

Consequently, the current implementation does **not** contain a canonical count of nine independent Jitterbug loops. It would be mathematically incorrect to identify its cycle rank 13, its eight panels, or its continuation path with the prefactor 9 in Wyler's formula.

## 3. Falsifiable bridge condition

A proposed “nine-loop” bridge must first specify:
1. the underlying graph or cell complex;
2. what counts as one loop (simple cycle, independent homology generator, oriented panel boundary, or closed trajectory);
3. the equivalence relation used to avoid counting the same loop multiple times;
4. why the resulting nine objects carry the same normalization role as the factor \(3\cdot3\) in the Wyler volume ratio.

Only then can one test whether a canonical map sends those nine objects to the two factors of three in
\[
8\pi/[V(Q^5)V(S^4)].
\]
A numerical coincidence \(9=3^2\), without such a map and an invariant measure, is not a derivation.

## 4. Relation to the Vesica operator programme

This audit is deliberately separate from the paired Vesica \(P_1\) operator in PR #936. It does not alter the derived spectrum \(\{0,4\}\), does not manufacture the missing eigenvalue 6, and does not derive the coefficients \(1/120\) or \(1/240\). The \(5!=120\) in Wyler's \(D^5\) volume is an exact factorial in that formula; identifying it with the \(1/120\) coefficient in the Vesica response requires an independent operator/geometric derivation.

## 5. Epistemic classification

- **Exact:** the algebraic reduction of the Wyler prefactor to \(9/(8\pi^4)\).
- **Exact for the repository's graph:** \(V=12\), \(E=24\), connected cycle rank \(13\), and 8 triangular panels.
- **Not established:** a canonical set of nine Jitterbug loops; a map from such loops to the two factors of three in Wyler's formula; a physical derivation of \(\alpha\); any identification of \(5!=120\) with the Vesica response coefficient.
