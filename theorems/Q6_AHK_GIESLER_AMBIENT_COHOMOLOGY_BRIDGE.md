# Q6 AHK–Giesler bridge: exact ambient restriction to the permutohedral hypersurface

**Status:** PROVED for the universal generic smooth ample permutohedral compactification.

## 1. The smooth ample hypersurface model

Let \(M=\{m\in\mathbb Z^6:\sum_i m_i=0\}\), \(b=(0,1,2,3,4,5)\), and \(\Delta=\Pi_6-b\), where \(\Pi_6\) is the standard five-dimensional permutohedron. Its normal fan is the smooth complete projective type-\(A_5\) braid fan, and let \(X=X_{\Pi_6}\) be the associated smooth projective toric fivefold.

The polytope \(\Delta\) defines an ample torus-invariant Cartier divisor \(D_\Delta\) on \(X\). Let \(f_A\) be the universal Laurent polynomial with algebraically independent coefficients at all 2,932 lattice points of \(\Delta\), over \(K=\mathbb Q(A_x:x\in\Pi_6\cap(b+M))\). The generic point is \(\Delta\)-nondegenerate. Its toric closure
\[
i:Y_A\hookrightarrow X
\]
is therefore a smooth ample divisor in the class \(D=[D_\Delta]\), and \(\dim_\mathbb C Y_A=4\).

This is the smooth ample compactification in the fixed permutohedral variety. It is not silently identified with the distinct Giesler minimal-model compactification \(Y_{\min}\); the birational comparison with that model is listed in §7.

The Q6 full Hodge-12 AHK theorem identifies
\[
A^*(M_{12}^{\rm full})_\mathbb Q
\cong A^*(X)_\mathbb Q
\cong H^{2*}(X,\mathbb Q)
\]
with Hilbert vector
\[
(1,57,302,302,57,1).
\]

## 2. Restriction map

Define the graded ring map
\[
r=i^*:A^*(X)_\mathbb Q\longrightarrow H^{2*}(Y_A,\mathbb Q).
\]
Since \(i\) is a closed embedding, this is a unital graded ring homomorphism. Its kernel \(I_Y\) is a homogeneous ideal, so
\[
Q_Y:=A^*(X)_\mathbb Q/I_Y
\cong\operatorname{im}(r)
\]
is the ambient cohomology subring of \(Y_A\).

## 3. Exact degreewise kernel and image

**Theorem 3.1.** In Chow degrees \(k=0,\ldots,5\), the restriction map has the following exact ranks and kernel dimensions:
\[
\begin{array}{c|rrrrrr}
k&0&1&2&3&4&5\\ \hline
\dim A^k(X)&1&57&302&302&57&1\\
\operatorname{rank}(r_k)&1&57&302&57&1&0\\
\dim I_Y^k&0&0&0&245&56&1\\
\dim Q_Y^k&1&57&302&57&1&0.
\end{array}
\]
In particular,
\[
\boxed{\operatorname{Hilb}(Q_Y)=(1,57,302,57,1).}
\]

**Proof.** Weak Lefschetz for the smooth ample divisor \(Y_A\subset X\), with \(\dim X=5\), says that \(i^*:H^q(X)\to H^q(Y_A)\) is an isomorphism for \(q<4\) and injective for \(q=4\). This gives ranks 1, 57, and 302 in cohomological degrees \(0,2,4\).

For degree \(k=3\), Poincaré duality identifies the transpose of
\[
i^*:H^6(X)\longrightarrow H^6(Y_A)
\]
with the Gysin map
\[
i_*:H^2(Y_A)\longrightarrow H^4(X).
\]
Weak Lefschetz gives \(H^2(Y_A)\cong H^2(X)\). Under this identification,
\[
i_*i^*(\alpha)=D\smile\alpha.
\]
Multiplication \(D:H^2(X)\to H^4(X)\) is injective: if \(D\alpha=0\), then \(D^3\alpha=0\), contradicting hard Lefschetz \(D^3:H^2(X)\xrightarrow{\sim}H^8(X)\) unless \(\alpha=0\). Thus \(i_*\) has rank 57, and by duality \(r_3\) has rank 57. Since \(\dim H^6(X)=302\), its kernel has dimension 245.

For degree \(k=4\), the transpose of \(i^*:H^8(X)\to H^8(Y_A)\) is \(i_*:H^0(Y_A)\to H^2(X)\), which sends \(1\) to \(D\). Since \(D\ne0\), this map has rank one, hence \(r_4\) has rank one and kernel dimension 56. Finally \(H^{10}(Y_A)=0\), so \(r_5=0\) and its one-dimensional source is the kernel. This proves the table. \(\square\)

The table is exact; it does not merely give upper bounds from the dimension of \(Y_A\).

## 4. The quotient is a Poincaré-duality algebra and satisfies Lefschetz

The quotient \(Q_Y\) has top degree four. Its degree functional is
\[
\deg_Y(\bar a)=\int_{Y_A}i^*a
=\int_X aD,\qquad a\in A^4(X).
\]
The product pairing
\[
Q_Y^k\times Q_Y^{4-k}\longrightarrow\mathbb Q,
\qquad
(\bar a,\bar b)\longmapsto\deg_Y(\bar a\bar b)
\]
is nondegenerate. For \(k=0,1\), this follows from the Gysin/weak-Lefschetz argument above and Poincaré duality; for \(k=2\), it follows because \(D:H^4(X)\to H^6(X)\) is an isomorphism by hard Lefschetz. Thus \(Q_Y\) is a graded Artinian Gorenstein algebra with Hilbert vector \((1,57,302,57,1)\).

Let \(\bar D=i^*D\in Q_Y^1\). It is ample on \(Y_A\). The maps
\[
\bar D^4:Q_Y^0\xrightarrow{\sim}Q_Y^4,\qquad
\bar D^2:Q_Y^1\xrightarrow{\sim}Q_Y^3,\qquad
\bar D^0:Q_Y^2\xrightarrow{\sim}Q_Y^2
\]
are isomorphisms. For the middle map, if \(\bar D^2 i^*\alpha=0\), pairing with every \(i^*\beta\in Q_Y^1\) gives
\[
\int_X \alpha\beta D^3=0\quad\text{for all }\beta\in H^2(X),
\]
and hard Lefschetz \(D^3:H^2(X)\to H^8(X)\) forces \(\alpha=0\). Equal dimensions then give the isomorphism. The Hodge–Riemann relations on \(Y_A\) restrict to the primitive subspaces of \(Q_Y\), since \(Q_Y\) is a subalgebra of the cohomology of the smooth projective \(Y_A\).

This is an ordinary geometric Lefschetz package for this quotient. It is not yet Adiprasito's biased Poincaré statement for all squarefree monomial ideals.

## 5. What the map says about AHK and Giesler

The exact ambient contribution is now determined:
\[
A^*(M_{12}^{\rm full})\twoheadrightarrow Q_Y
\hookrightarrow H^{2*}(Y_A),
\qquad
\operatorname{Hilb}(Q_Y)=(1,57,302,57,1).
\]
The lost dimensions are exactly \(245\) in degree three, \(56\) in degree four, and \(1\) in degree five. In particular, the AHK top degree five is necessarily killed, but the calculation also determines the higher kernel in degrees three and four.

Giesler's Batyrev Jacobian and interior module describe the variable/mixed-Hodge side and the infinitesimal period map. They are not the ambient Chow ring. For a smooth ample hypersurface, the middle cohomology has the orthogonal ambient/primitive decomposition
\[
H^4(Y_A,\mathbb Q)
=i^*H^4(X,\mathbb Q)\ \perp\ P^4(Y_A,\mathbb Q),
\qquad
P^4(Y_A):=\ker\!\left(i_*:H^4(Y_A)\to H^6(X)\right).
\]
The ambient summand has dimension 302. The exact boundary-kernel theorem in Q6_AHK_GIESLER_TORUS_RESTRICTION_OBSTRUCTION.md proves that the kernel of compact-to-torus restriction on middle cohomology is exactly this ambient summand. Consequently
\[
P^4(Y_A)\xrightarrow{\sim}W_4H^4(Z_f)
\]
and Giesler's mixed-Hodge identification gives
\[
P^4(Y_A)^{5-k,k-1}\cong R^k_{\mathrm{Int},f_A},\qquad k=1,\ldots,5.
\]
This is an isomorphism of Hodge-graded vector spaces, not a ring isomorphism between \(Q_Y\) and the interior module. The separate comparison of \(Y_A\) with Giesler's chosen minimal-model resolution remains to be checked.

## 6. The Adiprasito boundary

The normal fan's underlying simplicial complex is the order complex of the proper nonempty subsets of \([6]\), hence the barycentric subdivision of \(\partial\Delta^5\), a PL \(4\)-sphere. Its Stanley–Reisner ring modulo a linear system of parameters is the permutohedral Chow ring. This gives a direct sphere-level face-ring realization of the AHK source.

It does **not** make \(Q_Y\) an Artinian/socle reduction of the face ring of a non-spherical manifold, and it does not construct an Adiprasito métro. Theorem 9.2 applies to a triangulated rational \((d-1)\)-manifold with its own Artinian/socle reductions and generic Lefschetz elements; its métro conditions (1)–(3), (5′), (6′) are separate topological input. The Q6 three-manifold double target and its required \(H_0/H_1\) inclusion maps remain a distinct route. Thus this theorem supplies an exact ambient Lefschetz algebra and a clean primitive complement, but not yet the desired Theorem 9.2 application.

## 7. Remaining bridge obligations

1. Compare the smooth ample compactification \(Y_A\subset X_{\Pi_6}\) with the Giesler minimal-model hypersurface and its chosen resolution; determine whether the induced birational maps preserve the relevant primitive Hodge pieces.
2. Write the explicit residue maps from the graded pieces of \(R_{\mathrm{Int},f_A}\) to the primitive Hodge components, with exact degree indexing and pairings.
3. Compute the rational AHK degree vector in a fixed monomial basis using the exact functional \(a\mapsto\deg_X(aD)\); the rank theorem above determines the quotient Hilbert vector but not the individual coordinates in an arbitrary basis.
4. For the Adiprasito route, keep the 3-manifold double target separate and construct its métro, including the homology inclusions through \(H_1\). Then test whether its Artinian/socle algebra receives a map from, or a controlled degeneration of, \(Q_Y\).

## References

- Q6 full Hodge-12 AHK/permutohedral theorem: theorems/Q6_FULL_HODGE12_AHK_PERMUTOHEDRAL_THEOREM.md.
- Q6 Giesler/Kodaira–Spencer and infinitesimal Torelli theorem: theorems/Q6_PERMUTOHEDRAL_KODAIRA_SPENCER_TORELLI_THEOREM.md.
- Exact universal-field Batyrev dimensions: theorems/Q6_PERMUTOHEDRAL_BATYREV_INTERIOR_JACOBIAN_DIMENSIONS.md.
- Giesler, *The Kodaira–Spencer map for minimal toric hypersurfaces*, arXiv:2203.01092.
- Giesler, *Jacobian rings and the infinitesimal Torelli Theorem*, arXiv:2601.17765.
- Adiprasito, *Combinatorial Lefschetz Theorems Beyond Positivity*, Theorems 9.1–9.2, §§9.3–9.4, arXiv:1812.10454.
