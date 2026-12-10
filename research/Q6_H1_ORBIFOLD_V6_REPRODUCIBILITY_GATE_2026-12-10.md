# H1 fixed-vertex V6 audit: exact certificate and scope boundary

**Date:** 2026-12-10  
**Parent:** #1230; work package #1231  
**Status:** **EXACT_CERTIFICATE for the finite fixed-vertex permutation model; OPEN for age-graded fixed-subtorus/orbifold cohomology.**

## 1. Three carriers that must not be conflated

1. **Torus cohomology (T216):** the \(G\)-modules \(H^k(T^6;\mathbb Q)\cong\Lambda^k\mathbb Q^6\), in which T216 reports zero \(V_6\)-multiplicity in every degree.
2. **Fixed subtori (T217):** \(X^g\subset T^6\), with the centralizer action on \(H^*(X^g)\). T217 explicitly labels its earlier all-elements calculation a screen; degree-resolved induction and age data remain open.
3. **Fixed cube vertices (this certificate):** \(X=V(Q_6)=\{0,1\}^6\), a 64-point permutation set, and its subsets \(X^g\). This is the carrier certified here.

The identity fixed-vertex sector is \(\mathbb Q[V(Q_6)]\), not \(H^*(T^6)\). Its \(V_6\)-multiplicity one therefore does not contradict T216's zero.

## 2. Exact representation and multiplicity formula

The group is \(G=(B_3\times B_3)\rtimes C_2\), with block swap, order 4608. Its action on the 64 vertices is faithful; the audit verifies a generating set, the full group order and the 65-class partition.

T201 identifies the relevant \(G_0=B_3\times B_3\) constituents \(1'x-\) and \(3x+\). The six-dimensional \(G\)-representation used here is
\[
V_6=\operatorname{Ind}_{G_0}^{G}(A\boxtimes B),
\]
where \(A=1'\otimes\det\) and \(B\) is the standard three-dimensional rational \(S_4\)-module. The audit constructs explicit integral \(6\times6\) matrices, checks the representation law on all group elements against generators, and verifies exactly:
\[
\frac{1}{|G|}\sum_{g\in G}\chi_{V_6}(g)^2=1,\qquad
\frac{1}{|G|}\sum_{g\in G}\chi_{V_6}(g^2)=1.
\]
Thus the character is irreducible and has Frobenius–Schur indicator \(+1\), with no floating-point tolerance.

For \(C=C_G(g)\) and \(W_g=\mathbb Q[X^g]\), the centralizer acts by permutation and
\[
\chi_{W_g}(h)=|X^g\cap X^h|,\qquad h\in C.
\]
The two distinct exact quantities are
\[
\dim W_g^C=\frac1{|C|}\sum_{h\in C}|X^g\cap X^h|,
\quad
m_g=\dim\operatorname{Hom}_{C}(\operatorname{Res}V_6,W_g)
=\frac1{|C|}\sum_{h\in C}\chi_{V_6}(h)|X^g\cap X^h|.
\]
The latter is the multiplicity in \(\operatorname{Ind}_{C}^{G}W_g\), by Frobenius reciprocity.


The exact 7D contrast character on one 8-vertex factor splits as \(A+B+C\), where \(A=1'x-\), \(B=3x+\), and \(C=3'x-\). The mixed 49D character is the tensor product of these two contrast characters (with the block-swap trace on the swapped coset). The exact inner product of the induced 6D character with the full mixed-sector character is one. Thus this rational module occurs exactly once in T201's mixed 49D carrier. The six-coordinate permutation-sign twist restricts to \(\operatorname{sgn}_4\otimes\operatorname{sgn}_4\) on \(G_0\) and maps the A/B pair to the kernel-side pair \(1x-\otimes3'x+\) and \(3'x+\otimes1x-\) in T201.

## 3. Exact result

The audit finds 65 conjugacy classes: nine with nonempty fixed-vertex sets and 56 with empty fixed-vertex sets. Each nonempty sector has centralizer-invariant dimension one. Sorted by class size, the exact rows are:

| Class size | Order | Centralizer | \(\chi_{V_6}(g)\) | Fixed vertices | \(m_g\) |
|---:|---:|---:|---:|---:|---:|
| 1 | 1 | 4608 | 6 | 64 | 1 |
| 12 | 2 | 384 | 4 | 32 | 3 |
| 16 | 3 | 288 | 3 | 16 | 2 |
| 36 | 2 | 128 | 2 | 16 | 2 |
| 48 | 2 | 96 | 0 | 8 | 1 |
| 64 | 3 | 72 | 0 | 4 | 1 |
| 96 | 6 | 48 | 1 | 8 | 3 |
| 288 | 4 | 16 | 0 | 4 | 2 |
| 384 | 6 | 12 | 0 | 2 | 1 |

The eight nonidentity sectors sum to **15**; all nine sectors sum to **16**. All 4,608 class members are checked against explicit conjugators, including the induced bijection on fixed-vertex sets. The audit and regression tests use exact integer arithmetic throughout.

## 4. Interpretation and limits

The values 15 and 16 are now independently reproduced as exact multiplicities in the direct sum of induced **fixed-vertex permutation modules**. They are not multiplicities in \(H^*(T^6)\), age-graded orbifold cohomology, or Borel equivariant cohomology.

Consequently, this closes the discrete fixed-vertex representation-theory diagnostic in H1. It does **not** close the geometric fixed-subtorus version of H1, H2, H3 or H4, and it does not prove a hypothesis or conclusion of Adiprasito 9.2. The two Q6 railway targets remain distinct: the 3-manifold double has an \(H_0\)-only gate, while the \(S^6\) target with cubical 2-skeleton requires \(H_0+H_1\). Neither is certified by this character calculation.
