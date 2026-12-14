# T236 — Exact fixed-vertex permutation sectors for the Q6 V6 channel

**Status: EXACT_CERTIFICATE (for the finite fixed-vertex permutation model only).**  
**Related work:** T201, T216, T217; Adiprasito H1 issue #1231.  
**Audit:** `scripts/audits/audit_q6_h1_orbifold_v6.py`  
**Certificate:** `audits/Q6_H1_ORBIFOLD_V6.json`  
**Tests:** `tests/test_q6_h1_orbifold_v6.py`

## The certified object

Let \(G=(B_3\times B_3)\rtimes C_2\), with the last factor swapping the two 3-bit blocks, act on
\(X=V(Q_6)=\{0,1\}^6\). The action is faithful and has order \(4608\). The exact conjugacy partition has 65 classes.

The six-dimensional rational representation is
\[
V_6=\operatorname{Ind}_{B_3\times B_3}^{G}(A\boxtimes B),
\]
where \(A=1'\otimes\det\) is the \(1'x-\) constituent in T201 and \(B\) is the standard three-dimensional rational representation \(3x+\) of \(S_4\). The signed-permutation group \(B_3\) is identified with \(S_4\times C_2\) through its action on the four unoriented body diagonals.

The audit constructs integral \(6\times6\) matrices for \(V_6\), checks the representation law on every group element against a generating set, and obtains exact integer character values. The exact character norm is \(4608/4608=1\), proving irreducibility; the Frobenius–Schur indicator is \(4608/4608=+1\).


The identification with T201's mixed sector is also exact at the character level. The 7D contrast representation on one 8-vertex factor decomposes pointwise as \(A\oplus B\oplus C\), with \(C=3'x-\). Hence the 49D mixed sector has the tensor-product character on \(B_3\times B_3\), with the corresponding block-swap trace on the other coset. The exact inner product \(\langle\chi_{V_6},\chi_{V_{11}}\rangle_G=1\) proves that this induced 6D module occurs exactly once in the mixed sector.

Moreover, the six-coordinate permutation sign restricts on \(G_0=B_3\times B_3\) to \(\operatorname{sgn}_4(g_1)\operatorname{sgn}_4(g_2)\). Its twist sends the two constituents \(1'x-\boxtimes3x+\) and \(3x+\boxtimes1'x-\) to \(1x-\boxtimes3'x+\) and \(3'x+\boxtimes1x-\), respectively, matching the T201 kernel-side pair.

## Fixed-vertex sector modules and multiplicity

For a class representative \(g\), put \(C=C_G(g)\) and \(W_g=\mathbb Q[X^g]\), with \(C\) acting by permutation on the fixed vertices. The exact multiplicity is computed by Frobenius reciprocity:
\[
m_g=\dim\operatorname{Hom}_{C}
(\operatorname{Res}^{G}_{C}V_6,W_g)
=\frac{1}{|C|}\sum_{h\in C}\chi_{V_6}(h)\,|X^g\cap X^h|.
\]
This is computed separately from the invariant dimension
\[
\dim W_g^C=\frac{1}{|C|}\sum_{h\in C}|X^g\cap X^h|.
\]

There are exactly nine conjugacy classes with nonempty fixed sets (and 56 with empty fixed sets). The nine nonempty sectors all have centralizer-invariant dimension one.

| Class size | Order | \(|C_G(g)|\) | \(\chi_{V_6}(g)\) | Fixed vertices | \(m_g\) |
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

Therefore:
- identity fixed-vertex sector: multiplicity \(1\);
- sum over the eight nonidentity fixed-vertex sectors: multiplicity \(15\);
- direct sum over all nine induced fixed-vertex sectors: multiplicity \(16\).

The audit verifies all 4,608 class-member conjugacies and the induced map on fixed-vertex sets, so the sector calculation is independent of the chosen representative.

## Reconciliation with T216 and T217

There is no contradiction with T216. T216 concerns the graded cohomology \(H^k(T^6;\mathbb Q)\), where the \(V_6\)-multiplicity is zero. The identity sector here is instead the 64-dimensional vertex permutation module \(\mathbb Q[V(Q_6)]\), where the multiplicity is one. These are different \(G\)-modules.

T217 concerns fixed subtori \(X^g\subset T^6\) and their cohomology, with age/grading and induction still requiring a separate calculation. The present certificate concerns only the finite fixed-vertex permutation modules \(\mathbb Q[V(Q_6)^g]\). It does not certify the T217 fixed-subtorus orbifold cohomology.

## Boundary of the result

**EXACT_CERTIFICATE:** group action, rational \(V_6\), 65 conjugacy classes, centralizers, fixed-vertex sets, invariant dimensions, induced-sector multiplicities and representative invariance for this finite permutation model.

**OPEN:** age-graded orbifold cohomology of fixed subtori; Borel equivariant cohomology with \(V_6\) coefficients; any Leray–Serre survival claim; a bridge from this diagnostic to the hypotheses of Adiprasito Theorem 9.2; both distinct railway targets and their Artinian face-ring quotients.

This theorem card must not be cited as a proof of Adiprasito 9.2 or as a PSU coupling theorem.
