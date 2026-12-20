# T276-J — A4 restriction: C60 versus the 60-dimensional Q6 GAP quotient

**Status: EXACT_COMBINATORIAL / EXACT_FIXED-SPACE OBSTRUCTION over GF(2).**

## Result

The proposed isomorphism between the C60 permutation module and the 60-dimensional Q6 GAP quotient is **refuted after restriction to the common A4**:

\[
\boxed{\dim_{\mathbb F_2} Q_{\mathrm{GAP}}^{A_4}=8
\qquad\ne\qquad
\dim_{\mathbb F_2} \mathbb F_2[C_{60}]^{A_4}=5.}
\]

The two modules therefore cannot be isomorphic as \(\mathbb F_2[A_4]\)-modules.

This is a useful negative theorem: the shared dimension 60 and the common A4 subgroup do not identify the two permutation modules.

## 1. The Q6 quotient and the restricted action

Let
\[
G=GL(3,2)_L\times GL(3,2)_R,
\qquad
X=\mathbb F_2^3\times\mathbb F_2^3,
\qquad
R=\mathbb F_2[X].
\]
The product action has four orbits of sizes \(1,7,7,49\). Let \(Inv\le R\) be the four-dimensional span of their indicator vectors and let
\[
Q_{\mathrm{GAP}}=R/Inv,
\qquad \dim Q_{\mathrm{GAP}}=60.
\]

Restrict to the diagonal subgroup
\[
A_4<GL(3,2),\qquad h\cdot(u,v)=(hu,hv).
\]
The exact audit enumerates this order-12 subgroup and its orbits on all 64 states:
\[
\boxed{1^4\;6^6\;12^2.}
\]
Thus
\[
\dim R^{A_4}=4+6+2=12.
\]

The four singleton states, in the encoding \((u,v)\mapsto 8u+v\), are
\[
0,\;5,\;40,\;45.
\]
They are respectively one state in each of the four \(G\)-orbit blocks:
\[
(0,0),\quad(0,w),\quad(w,0),\quad(w,w),
\]
where \(w\ne0\) is the vector fixed by this A4 subgroup.

## 2. Why the quotient has eight A4-fixed vectors

The four product-orbit sizes are odd: \(1,7,7,49\). Therefore the orbit-indicator inclusion has an equivariant orbit-parity retraction over \(\mathbb F_2\), and the short exact sequence splits:
\[
R\cong Inv\oplus Q_{\mathrm{GAP}}.
\]
Equivalently, use the kernel of the projection
\[
\pi:R\longrightarrow\mathbb F_2^4
\]
whose coordinates are the parity sums over the four product-orbit blocks.

The map \(\pi\) is A4-equivariant. On the 12-dimensional fixed space \(R^{A_4}\), its rank is exactly four: the four singleton A4-orbits map to the four coordinate vectors of \(\mathbb F_2^4\). Hence
\[
\dim Q_{\mathrm{GAP}}^{A_4}
=\dim\ker(\pi|_{R^{A_4}})
=12-4
=\boxed8.
\]

This argument is independent of the previously recorded MeatAxe composition series; it uses only the exact permutation action and the orbit-parity splitting.

## 3. The C60 module has five fixed vectors

The rotational icosahedral group \(A_5\) acts regularly on the 60 C60 vertices. Its point stabilizer is
\[
A_4<A_5,\qquad [A_5:A_4]=5.
\]
On restriction to A4, the 60 vertices split into five regular A4 orbits:
\[
60=5\cdot12.
\]
Each regular orbit contributes exactly one invariant vector to the permutation module, so
\[
\dim\mathbb F_2[C_{60}]^{A_4}=5.
\]

## 4. Consequence

An isomorphism of \(\mathbb F_2[A_4]\)-modules preserves the dimension of the fixed subspace. Since 8 and 5 differ,
\[
\boxed{
Q_{\mathrm{GAP}}\not\cong\mathbb F_2[C_{60}]
\quad\text{as }\mathbb F_2[A_4]\text{-modules}.
}
\]

The T276-G rational intertwiners remain valid: they are five nonzero A4-equivariant maps from the five C60 cosets into one regular 12-state orbit of the 64-state Q6 permutation module. They do not give an isomorphism of the 60-dimensional quotient modules. Their target supports coincide, so their linear independence as maps does not imply a 60-dimensional image.

The earlier GAP composition profile
\[
60=8\cdot3+4\cdot9
\]
is not contradicted. It describes the composition factors for the full product group module. T276-J gives a separate invariant of its restriction to the diagonal A4.

## 5. Reproduction

\`\`\`bash
PYTHONPATH=. python3 scripts/audits/t276j_a4_restricted_quotient.py
PYTHONPATH=. python3 -m unittest tests.test_t276j_a4_restricted_quotient -v
\`\`\`

The audit uses only the Python standard library and exact arithmetic over \(\mathbb F_2\).

## Epistemic ledger

- **EXACT_COMBINATORIAL:** order-12 A4 subgroup and its 12 orbits on the 64 Q6 states.
- **EXACT_CERTIFICATE:** orbit-parity splitting of the 64-dimensional permutation module into the four-dimensional invariant submodule and the 60-dimensional quotient.
- **EXACT_FIXED-SPACE OBSTRUCTION:** fixed dimensions 8 versus 5; hence no A4-module isomorphism over GF(2).
- **EXACT_GROUP MODEL:** C60 rotational vertex torsor is regular under A5 and restricts to five regular A4 orbits.
- **OPEN:** geometric C60-to-Q6 map, chain-map compatibility, and any alternative coefficient-field or modified-module correspondence.
- **NOT CLAIMED:** the obstruction rules out all nonzero homomorphisms; it rules out an isomorphism only. Nonzero A4-intertwiners from T276-G still exist.
