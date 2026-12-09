# T226 — Mayer–Vietoris homology of the two-sheet Q6 target

**Status:** EXACT CERTIFICATE (integral Mayer–Vietoris chain audit)  
**Depends on:** [T224](T224-relative-two-sheet-target-chain-map.md), [T225](T225-integral-relative-homology-two-sheet.md)  
**Audit:** \`audits/q6_t226_mayer_vietoris.py\`  
**Scope:** the finite cellular union \(D=D_-\cup_I D_+\), with \(I=J(6,3)\). No sphere, torus, or continuum throat is asserted.

## 1. Main theorem

For the T224 two-sheet decomposition,
\[
D=D_-\cup_I D_+,\qquad D_-\cap D_+=I,
\]
the integral homology groups are
\[
H_k(D_\pm;\mathbb Z)\cong
\begin{cases}
\mathbb Z,&k=0,\\
\mathbb Z^{20},&k=2,\\
0,&\text{otherwise},
\end{cases}
\]
and
\[
H_k(D;\mathbb Z)\cong
\begin{cases}
\mathbb Z,&k=0,\\
\mathbb Z^{111},&k=2,\\
0,&\text{otherwise}.
\end{cases}
\]
The interface is a graph with
\[
H_0(I;\mathbb Z)=\mathbb Z,\qquad
H_1(I;\mathbb Z)=\mathbb Z^{71},\qquad H_k(I)=0\quad(k\ge2).
\]

## 2. Exact sheet and union certificates

The sheet cell counts are
\[
(f_0,f_1,f_2)(D_-)=(f_0,f_1,f_2)(D_+)=(42,186,165),
\]
and the glued target has
\[
(f_0,f_1,f_2)(D)=(64,282,330).
\]
The audit constructs the cellular boundary matrices over \(\mathbb Z\), verifies \(\partial_1\partial_2=0\) entrywise, and checks connectedness of each 1-skeleton. Therefore
\[
\operatorname{rank}\partial_1=f_0-1.
\]
It then exhibits, for each of \(D_-\), \(D_+\), and \(D\), a maximal-rank square minor of \(\partial_2\) with determinant \(-1\), using the explicit row and column index sets stored in the audit. Thus the image of \(\partial_2\) is primitive in \(C_1\), and its rank is exactly
\[
f_1-f_0+1.
\]
Because \(\operatorname{im}\partial_2\subseteq\ker\partial_1\), and both are primitive sublattices of the same rank, they are equal. Hence \(H_1=0\) integrally, not just rationally. The remaining ranks give \(H_2\cong\mathbb Z^{f_2-f_1+f_0-1}\), with no torsion because it is a subgroup of the free group \(C_2\).

The resulting ranks are:
\[
\begin{array}{c|ccc}
&\operatorname{rank}\partial_1&
\operatorname{rank}\partial_2&H_2\text{ rank}\\\hline
D_-&41&145&20\\
D_+&41&145&20\\
D&63&219&111
\end{array}
\]

## 3. Interface homology

The common interface has 20 vertices and 90 edges. It is the connected 9-regular Johnson graph \(J(6,3)\). Since it has no 2-cells,
\[
\beta_1(I)=|E|-|V|+1=90-20+1=71.
\]
In particular, \(I\) is not a 2-sphere and carries 71 independent graph cycles.

## 4. Mayer–Vietoris sequence

The cellular pushout in T224 gives the short exact sequence
\[
0\to C_*(I)\to C_*(D_-)\oplus C_*(D_+)\to C_*(D)\to0,
\]
hence the integral Mayer–Vietoris long exact sequence.

Since \(H_2(I)=0\), \(H_2(D_-)\cong H_2(D_+)\cong\mathbb Z^{20}\), and \(H_1(D_-)=H_1(D_+)=0\), its degree-two segment reduces to
\[
0\longrightarrow\mathbb Z^{40}
\longrightarrow H_2(D)
\xrightarrow{\delta}\mathbb Z^{71}
\longrightarrow0.
\]
The connecting homomorphism \(\delta\) is therefore surjective and its kernel is exactly the image of the two sheet homology groups. Since \(\mathbb Z^{71}\) is free, the short exact sequence splits (noncanonically):
\[
H_2(D)\cong\mathbb Z^{40}\oplus\mathbb Z^{71}
\cong\mathbb Z^{111}.
\]

At degree one, the relevant map is
\[
H_0(I)=\mathbb Z\longrightarrow
H_0(D_-)\oplus H_0(D_+)=\mathbb Z^2,\qquad
n\longmapsto(n,-n).
\]
It is injective, so \(H_1(D)=0\); the union is connected and \(H_0(D)=\mathbb Z\).

## 5. Relative sheet pairs

The long exact sequence of each pair \((D_\pm,I)\) gives
\[
0\longrightarrow H_2(D_\pm)\cong\mathbb Z^{20}
\longrightarrow H_2(D_\pm,I)
\longrightarrow H_1(I)\cong\mathbb Z^{71}
\longrightarrow0.
\]
It splits because the quotient is free. Consequently
\[
H_2(D_\pm,I)\cong\mathbb Z^{91},\qquad
H_1(D_\pm,I)=H_0(D_\pm,I)=0.
\]
This is a distinct relative pair from T225's \((D,A_0)\), even though the same rank 91 occurs.

## 6. Interpretation and limits

The two sheets contribute 20 absolute 2-classes each. The 71 independent cycles of the shared Johnson interface account, through the Mayer–Vietoris connecting morphism, for the remaining 71 classes of \(H_2(D)\). Thus the decomposition explains the exact count \(111=20+20+71\) and identifies the algebraic role of the retained equatorial diagonals.

The audit is exercised by `tests/test_q6_t226_mayer_vietoris.py`. The splitting \(H_2(D)\cong\mathbb Z^{40}\oplus\mathbb Z^{71}\) is not canonical. No preferred geometric basis, sphere filling, torus quotient, metric, or continuum PSU throat follows from this homology computation.
