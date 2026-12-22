# T303g — Two independent Fano copies and the normal-coupling stabilizer

## Construction from the two Jitterbug parity tetrahedra

For each sign-parity class \(abc=+1\) and \(abc=-1\), the four panel labels map bijectively to the four-point normal cap
\[
C=\{x\in\mathbb F_2^3:x_1+x_2+x_3=1\}.
\]
Within each tetrahedron, its six edges are completed by the three nonzero even-parity vectors
\[
D=\{x\ne0:x_1+x_2+x_3=0\}.
\]
For an edge with cap endpoints \(u,v\), assign the completion point \(u+v\in D\). Each of the three completion points labels two opposite edges. The six edge-completion triples together with \(D\) are exactly the seven Fano lines \(\{u,v,u+v\}\).

Crucially, T303g keeps the two resulting incidence structures tagged:
\[
\mathcal F_+=\{+\}\times PG(2,2),\qquad
\mathcal F_-=\{-\}\times PG(2,2).
\]
They are two copies, not one plane with duplicated labels. Their disjoint incidence sum has 14 tagged points and 14 tagged lines.

## The full panel frames retain a channel datum lost by the normal map

The ordered triangular panel convention in the Jitterbug reconstruction is
\[
p_1=(a,b,0),\quad p_2=(a,0,c),\quad p_3=(0,b,c),
\]
up to the common scale \(1/\sqrt2\). The complementary label \((-a,-b,-c)\) has the ordered vertices \((-p_1,-p_2,-p_3)\). Put \(e=p_2-p_1\) and \(v=p_3-p_1\). Then
\[
e\mapsto-e,\qquad v\mapsto-v,\qquad
(-e)\times(-v)=e\times v.
\]
Thus the oriented normal is unchanged, while the first in-plane axis and its right-handed second axis both reverse. For the complete oriented panel frames,
\[
\boxed{R_{-\epsilon}=R_\epsilon
\begin{pmatrix}-1&0&0\\0&-1&0\\0&0&1\end{pmatrix}.}
\]
This is an exact sign/cross-product identity for the ordered panel construction, not a sampled numerical observation. The normal quotient forgets this in-plane half-turn; the full frame retains it as the channel's relative orientation datum.

The half-turn matrix is \(H=\operatorname{diag}(-1,-1,1)\). A unit-quaternion lift is \(q=(0,0,0,1)\), with scalar-first convention. Exact multiplication gives
\[
q^2=(-1,0,0,0),\qquad q^4=(1,0,0,0).
\]
Thus the complement half-turn has order two in \(SO(3)\), but either Spin lift has order four: two successive half-turns give the central Spin element \(-1\) (a 360-degree turn), and four give \(+1\) (720 degrees). Equivalently, the preimage of this \(C_2\) subgroup under \(Spin(3)\to SO(3)\) is \(C_4\), not \(C_2\times C_2\). This is an exact quaternion certificate for the frame-level involution; it is not a claim that the Jitterbug mechanism physically performs a spinor rotation.

## Independent automorphisms

Each Fano plane has automorphism group \(GL(3,2)\), order 168. Since the two copies are separately tagged and no cross-channel identification is imposed in the incidence sum, the intrinsic automorphism group is
\[
\operatorname{Aut}(\mathcal F_+\sqcup\mathcal F_-)
\supseteq GL(3,2)_+\times GL(3,2)_-,
\]
with product order
\[
168^2=28224.
\]
The audit explicitly checks all 28,224 ordered pairs and verifies preservation of all seven lines in each channel.

## The geometric coupling is additional structure

The panel-normal map is complement-even:
\[
n_{-\epsilon}=n_\epsilon.
\]
It therefore supplies a pointwise matching between the two tagged Fano copies. This matching is not part of the disjoint incidence sum; it is an additional relation. Its stabilizer in the product consists exactly of
\[
g_+=g_-,
\]
the diagonal \(GL(3,2)\), order 168. If the normal-selected diagonal line is also fixed, each channel's stabilizer is \(S_4\), order 24; the product chart group has order 576 and the matching stabilizer is diagonal \(S_4\), order 24.

The complement involution exchanges the two tagged copies. Conjugation by this exchange swaps the factors:
\[
\tau(g_+,g_-)\tau^{-1}=(g_-,g_+).
\]
Thus the abstract two-copy incidence structure has the natural semidirect symmetry
\[
(GL(3,2)_+\times GL(3,2)_-)\rtimes C_2
\]
of order 56,448. The extra normal matching reduces the product subgroup to its diagonal; the exchange still preserves the matching.

## What this establishes — and what remains open

This gives an exact finite two-copy Fano incidence model and its independent product automorphism action. It resolves the apparent contradiction in T303f: the independent product is the automorphism group when the channels are treated as separate tagged incidence copies; the diagonal subgroup is what remains when one additionally requires preservation of the shared normal correspondence.

It does **not** yet prove that every element of the independent product is realized by a continuous physical deformation or frame transformation of the actual Jitterbug mechanism. The present panel-frame field supplies the two tetrahedral sections, their normal matching, and an exact relative in-plane half-turn whose Spin lift has order four. This distinguishes the full frames even though the normals coincide; arbitrary independent continuous realizability remains open.

## Epistemic status

- **EXACT_FINITE_CERTIFICATE:** each parity tetrahedron plus its opposite-edge completion gives one full Fano plane.
- **EXACT_SIGN_AND_CROSS_PRODUCT_CERTIFICATE:** complementary ordered panel frames differ by the exact half-turn diag(-1,-1,1) about their common normal.
- **EXACT_QUATERNION_CERTIFICATE:** a Spin lift of that half-turn squares to -1 and has fourth power +1; the lifted complement has order four.
- **EXACT_FINITE_CERTIFICATE:** the tagged two-copy incidence sum has 14 points and 14 lines.
- **EXACT_FINITE_CERTIFICATE:** independent \(GL(3,2)_+\times GL(3,2)_-\) action, order 28,224.
- **EXACT_FINITE_CERTIFICATE:** the shared normal matching has diagonal stabilizer, order 168 (or diagonal \(S_4\), order 24, in the fixed-line chart).
- **EXACT_FINITE_CERTIFICATE:** complement exchanges the factors.
- **OPEN:** realization of arbitrary independent product elements by the continuous Jitterbug frame field; physical spin interpretation.

## Reproduction

\`\`\`bash
python -m unittest tests.test_t303g_two_fano_copies -v
python scripts/audit_t303g_two_fano_copies.py
\`\`\`
