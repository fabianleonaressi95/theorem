# Q6: Hard Lefschetz scope for the permutohedral AHK Chow ring

**Status:** PROVED (theorem-level AHK consequence for the Boolean-matroid Chow ring); **EXACT_CERTIFICATE** for the standard ample class's top self-intersection; explicit multiplication matrices and any transfer to the separate ambient S6 Artinian reduction remain **OPEN**.

## 1. Identify the ring before claiming Lefschetz

Let (B_6) be the rank-six Boolean (free) matroid on ([6]). Every subset is a flat. Its fine Bergman fan is the braid/permutohedral fan, whose rays are indexed by nonempty proper subsets (S\subsetneq[6]), and whose cones are chains of such subsets.

The matroid Chow presentation is
[
A^*(B_6)=
\mathbb Z[x_S:\varnothing\ne S\subsetneq[6]]
\Big/
\left(
 x_Sx_T\ (S,T\text{ incomparable}), \sum_{S\ni i}x_S-\sum_{S\ni j}x_S
\right).
]
It is graded of top degree (d=5). This is the permutohedral Chow ring already used by the exact degree-five computation. It is **not** the Artinian reduction of the 538-vertex simplicial sphere (\Delta_6\).

## 2. Fix the ample class, rather than choosing a generic one

Use the support-function class of the standard centered permutohedron:
[
\ell=D_{\Pi_6}
=\sum_{\varnothing\ne S\subsetneq[6]}
\frac{|S|(6-|S|)}2x_S.
]
The coefficients are exact rationals. The standard permutohedron is a simple lattice polytope with normal fan the braid fan; its support function is strictly convex, so this is an ample class on the permutohedral toric variety (equivalently, an ample class in the matroid Chow ring).

## 3. Hard Lefschetz statement

The Adiprasito–Huh–Katz Hard Lefschetz theorem for matroid Chow rings applies to (B_6). Consequently multiplication by the fixed ample class gives isomorphisms
[
\ell^{5}:A^0(B_6)\xrightarrow{\sim}A^5(B_6),\qquad
\ell^{3}:A^1(B_6)\xrightarrow{\sim}A^4(B_6),\qquad
\ell:A^2(B_6)\xrightarrow{\sim}A^3(B_6).
]
This is a theorem-level result, not a numerical inference from the top intersection.

The associated Hodge–Riemann bilinear relations hold for the primitive subspaces with respect to the same ample class, under the AHK theorem's standard sign convention.

## 4. Exact repository check already available

The committed exact degree functional computes the 126 orbit-sum coordinates in degree five using integer recursion, and checks
[
\deg(\ell^5)=5!\,6^4=155520.
]
The independent top-intersection contraction is rational and exact. The regression test added with this card reruns that calculation and verifies the fixed class coefficients.

This check is a reproducibility witness for the selected ample class and its top degree. It is **not** a computation of the matrices of
(\ell^3:A^1\to A^4) or (\ell:A^2\to A^3), nor a determinant certificate for those maps.

## 5. Separate open problem: the ambient simplicial S6 Artinian algebra

The other object is
[
A_{\Delta_6,\Theta}
=\mathbb Q[\Delta_6]/(\theta_0,\ldots,\theta_6),
\qquad
\theta_j=\sum_{v=0}^{537}(v+1)^j x_v.
]
It has socle degree seven and Hilbert vector
((1,531,6081,16427,16427,6081,531,1)).
Its candidate generic Lefschetz maps are
[
L^7:A^0\to A^7,\quad L^5:A^1\to A^6,\quad
L^3:A^2\to A^5,\quad L:A^3\to A^4.
]
The Gorenstein theorem and the Hilbert vector do **not** imply these maps are isomorphisms. No canonical (L\in A^1), multiplication matrices, or nonzero Lefschetz determinants have yet been certified for this algebra. The AHK theorem for (A^*(B_6)) cannot be transferred to it without a product-compatible ring map and a proof that the relevant ample class and hypotheses are preserved.

## 6. Next exact obligations

1. For the permutohedral ring, materialize bases in degrees 1–4 and exact multiplication matrices for the three displayed maps; the theorem already guarantees their ranks, while the matrices provide an independent finite certificate.
2. For the ambient (\Delta_6) reduction, first specify a canonical candidate linear form (not an arbitrary six/seven-operator family), then construct the quotient bases in degrees 1 and 3–7 and compute the four multiplication maps. A generic-Lefschetz claim requires a nonzero exact minor or a theorem whose hypotheses are verified for this particular sphere.
3. Keep the two rings, their dimensions (socle degrees 5 and 7), and their Lefschetz claims separate until an explicit graded ring comparison is proved.

## References

- K. Adiprasito, J. Huh, E. Katz, *Hodge theory for combinatorial geometries*, Annals of Mathematics 188 (2018), 381–452.
- The repository's exact degree-five data: `data/q6_ahk_degree5_chow_vector.csv`, `data/q6_ahk_degree5_chow_vector.json`.
- Exact generator: `scripts/q6_ahk_degree5_chow_vector.py`.
- Ambient Artinian sphere theorem: `theorems/Q6_S6_ARTINIAN_GORENSTEIN_LSOP_THEOREM.md`.
