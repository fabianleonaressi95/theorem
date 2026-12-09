# T222 — The PSU throat class does not descend through the plain torus quotient

**Status:** EXACT FINITE QUOTIENT OBSTRUCTION; SOURCE THROAT CLASS NUMERICALLY AUDITED  
**Depends on:** [T206-W](T206-w-throat-triad-relative-cohomology.md), [T212](T212-torus-lefschetz.md), [T221](T221-hexagrammatic-torus-descent.md)  
**Scope:** the relative throat cohomology class on the Q6 two-skeleton versus the opposite-face cubical quotient. This result does not identify or rule out a different, enriched PSU-to-torus map.

## 1. The source throat pair

Let \(K\) be the 2-skeleton of the six-cube. A vertex \(v\in\{0,1\}^6\) has latitude
\[
\ell(v)=|v|-3.
\]
Let \(K_-\) be the subcomplex of cells whose vertices all have \(\ell\leq0\), \(K_+\) the subcomplex of cells whose vertices all have \(\ell\geq0\), and \(K_0\) the equatorial subcomplex. Since every edge changes Hamming weight by one, \(K_0\) consists of the 20 weight-three vertices and has no positive-dimensional cells.

Set \(A=K_-\cup K_0\). T206-W's crossing-wall indicator \(\alpha_W\), supported on the 90 squares having vertices on both strict sides, is a nonzero class in
\[
H^2(K,A;\mathbb R).
\]
The T206-W audit records \(\dim C^2(K,A)=165\), relative coboundary rank 74, and \(\dim H^2(K,A)=91\). For the wall indicator it reports a least-squares residual of approximately 0.434 (relative to its norm). This is numerical evidence for source-side nontriviality, not an exact augmented-rank certificate. The quotient obstruction proved below is independent of upgrading that numerical source certificate.

## 2. The quotient forgets the side label

Let \(q:K\to T^{(2)}\) be the restriction of the opposite-endpoint quotient \(I^6\to T^6\). A square is indexed by a free-axis pair \(S\subset[6]\), \(|S|=2\), and four fixed bits \(\epsilon\in\{0,1\}^{S^c}\). The quotient identifies all 16 squares with the same free-axis pair:
\[
q(e_{S,\epsilon})=e_S.
\]

For each \(S\), choose \(\epsilon=0000\). Every vertex of that square has Hamming weight at most two, so the square lies in \(K_-\subset A\). Therefore every one of the 15 quotient 2-cells belongs to \(q(A)\):
\[
\boxed{q(A)^{(2)}=T^{(2)}}.
\]
Indeed the same argument works in dimensions \(k\leq3\): all-zero fixed bits give a representative in \(K_-\), while all-one fixed bits give a representative in \(K_+\). Thus both side subcomplexes separately cover the quotient cells through dimension three.

Consequently the quotient pair \((T^{(2)},q(A))\) has no relative 2-cochains:
\[
C^2(T^{(2)},q(A))=0,\qquad
H^2(T^{(2)},q(A))=0.
\]
There is no nonzero degree-two relative class on this quotient pair whose pullback could represent \([\alpha_W]\).

## 3. The wall cochain is not a descended cochain

A cochain on \(T^{(2)}\) pulls back to a cochain on \(K\) that is constant on every fiber of \(q\). But for each free-axis pair \(S\), its 16 square representatives include both:
- a square in \(K_-\), obtained by fixing all four remaining bits to zero, on which \(\alpha_W=0\);
- a square in \(K_+\), obtained by fixing all four remaining bits to one, on which \(\alpha_W=0\);
- crossing squares, on which \(\alpha_W=1\).

The regression audit enumerates all 15 quotient square cells and all 16 source representatives in each fiber, checking that every fiber contains minus, plus, and crossing representatives. Hence \(\alpha_W\) is not in the image of
\[
q^*:C^2(T^{(2)};\mathbb R)\longrightarrow C^2(K;\mathbb R).
\]
This is stronger and more precise than saying that its cohomology class becomes zero: the chosen representative is not a quotient-pullback cochain at all. A cohomological push-forward would require an additional, explicitly defined chain-level transfer and cannot be inferred from the quotient map alone.

## 4. Consequence for the PSU–Q6 identification

The continuous PSU spatial slice \(\Sigma\simeq\mathbb R\times S^2\) has an absolute generator in \(H^2(\Sigma)\cong\mathbb Z\), represented by the throat sphere. The discrete Q6 model has instead the relative class \([\alpha_W]\in H^2(K,A)\). The plain torus quotient erases the side distinction used to define that relative pair.

Therefore:

1. T206-W's candidate throat class and its numerical nonzero-residual evidence remain attached to the original Q6 carrier; the source-side nontriviality is not promoted here to an exact rank certificate.
2. It does **not** descend as the same relative degree-two class under the opposite-face torus quotient.
3. The ordinary torus still has \(H^2(T^6)\cong\mathbb R^{15}\), but T221's \(3+3\) period decomposition does not supply a canonical image for \([\alpha_W]\).
4. The proposed identity “PSU throat = Q6 equator = torus class” is **not established by the plain quotient**. It needs extra structure preserving the two sides.

## 5. What can repair the bridge

The next admissible constructions are not to relabel one of the 15 torus generators as the throat class. They are:

- **Enriched quotient:** retain a sheet/side label (or a mapping-cylinder / double mapping-cylinder model) so \(K_-\) and \(K_+\) remain distinguishable.
- **Relative transfer:** construct an explicit chain map of pairs from \((K,A)\) to a target pair with a nonzero \(H^2\), and verify the induced map on the wall class.
- **Geometric period map:** construct \(F:S^2\to |K|\) or a refinement-compatible replacement and compare the discrete relative pairing with \(4\pi r_0^2\), as required by T206-W W5.

Any such map must preserve the relative boundary data and be tested for chain-map commutation before a period comparison is interpreted geometrically.

## Verdict

\[
\boxed{\text{The plain }T^6\text{ quotient does not carry the T206-W throat class as a relative }H^2\text{ class.}}
\]
This is an exact obstruction to that specific descent, not a no-go theorem for an enriched PSU/Anti-Twin two-sheet construction.
