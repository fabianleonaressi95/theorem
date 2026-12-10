# Q6 permutohedral Batyrev interior-Jacobian dimension theorem

**Status:** proved exactly over the universal coefficient field in degrees one, two, and three. The degree-three relation rank is computed by Giesler's exact face-resolution, not by a floating-point or specialized generic matrix rank.

## 1. Lattice polytope and generic hypersurface

Let
\[
M=\{m\in\mathbb Z^6:\sum_{i=1}^6m_i=0\},\qquad
b=(0,1,2,3,4,5),
\]
and
\[
\Pi_6=\operatorname{conv}\{\sigma(b):\sigma\in S_6\},
\qquad \Delta=\Pi_6-b\subset M_\mathbb R.
\]
Write \(\mathcal P=\Pi_6\cap(b+M)\). Exact enumeration gives
\[
|\mathcal P|=2932,\qquad
\ell^*(\Delta)=560,\qquad
\#\{\text{facets of }\Delta\}=62.
\]

For each \(x\in\mathcal P\), let \(A_x\) be algebraically independent over \(\mathbb Q\), and set
\[
K=\mathbb Q(A_x:x\in\mathcal P),\qquad
f_A(y)=\sum_{x\in\mathcal P}A_x y^{x-b}.
\]
We work at the universal generic point over \(K\), in the nondegenerate locus.

For each nonempty proper subset \(S\subset[6]\), the facet form is
\[
\lambda_S(x)=\sum_{i\in S}x_i-\frac{|S|(|S|-1)}2,
\]
and its Giesler generator is
\[
g_S(f_A)=x_0\sum_{x\in\mathcal P}A_x\lambda_S(x)y^{x-b}.
\]

## 2. Theorem

**Theorem.** For the universal generic Laurent polynomial \(f_A\), the following dimensions hold over \(K\):
\[
\dim R_{f_A}^{1}=2926,\qquad
\dim R_{\mathrm{Int},f_A}^{1}=560,
\]
\[
\boxed{\dim R_{\mathrm{Int},f_A}^{2}=23289,}
\qquad
\boxed{\dim R_{f_A}^{2}=45106,}
\]
and
\[
\boxed{\dim R_{\mathrm{Int},f_A}^{3}=67984.}
\]
Equivalently, the degree-three relation space in the interior lattice-point component has the exact rank
\[
\boxed{\operatorname{rank}_K U_{f_A,3}
=238292-67984=170308.}
\]

The value 5199 previously attached to \(R_{\mathrm{Int},f_A}^{2}\) is withdrawn: it arose from using \(\ell^*(2\Gamma)\) where the degree-two presentation requires \(\ell^*(\Gamma)\).

## 3. Proof

### 3.1 Degree one

The degree-one semigroup component has dimension 2932. The six logarithmic Jacobian generators are independent because the support affinely spans \(M_\mathbb R\). An exact unimodular witness is \(b\) and its five adjacent transpositions; their difference matrix in the first five coordinates has determinant \(+1\). Hence
\[
\dim R_{f_A}^{1}=2932-6=2926.
\]
By Giesler's definition, \(R_{\mathrm{Int},f_A}^{1}\cong L^*(\Delta)\), giving dimension 560.

### 3.2 Degree two: correction and exact dimension

Put
\[
D_{\Delta,f}^{k}:=
L^*(k\Delta)\big/
(F_0,\ldots,F_5)L^*((k-1)\Delta).
\]
The degree-two Hilbert count of the length-six logarithmic Jacobian sequence is
\[
\dim D_{\Delta,f_A}^{2}
=\ell^*(2\Delta)-6\ell^*(\Delta)
=27281-6(560)=23921.
\]
For \(k=2\), Giesler's exact sequence is
\[
0\longrightarrow\bigoplus_{\Gamma\text{ facet}}L^*(\Gamma)
\longrightarrow D_{\Delta,f_A}^{2}
\longrightarrow R_{\mathrm{Int},f_A}^{2}
\longrightarrow0.
\]
A facet of type \(|S|=k\) is the product of permutohedra
\(\Pi_k\times\Pi_{6-k}\). Let
\[
I_m:=\ell^*(\Pi_m),\qquad
(I_1,I_2,I_3,I_4,I_5,I_6)=(1,0,1,6,51,560).
\]
Thus
\[
\ell^*(\Gamma_S)=I_{|S|}I_{6-|S|},
\]
and summing over the 62 facets gives
\[
\sum_\Gamma\ell^*(\Gamma)
=12(51)+20(1)=632.
\]
Therefore
\[
\dim R_{\mathrm{Int},f_A}^{2}=23921-632=23289.
\]

The numbers 1281, 79, and 49 are instead the relative-interior counts \(\ell^*(2\Gamma_S)\), according as \(|S|=1,5\), \(|S|=2,4\), or \(|S|=3\). They belong to the degree-three face-resolution calculation below, not to the degree-two exact sequence.

### 3.3 Degree three: exact face-resolution computation

Giesler's resolution for \(k=3\) gives an exact complex
\[
\bigoplus_{F\,\mathrm{codim}=2}D_{F,f_A}^{1}
\longrightarrow
\bigoplus_{\Gamma\,\mathrm{facet}}D_{\Gamma,f_A}^{2}
\longrightarrow
D_{\Delta,f_A}^{3}
\longrightarrow R_{\mathrm{Int},f_A}^{3}
\longrightarrow0.
\]
Here \(D_{F,f_A}^{1}=L^*(F)\). Since \(\Delta\) has dimension 5 and each facet has dimension 4, the regular-sequence Hilbert counts are
\[
\dim D_{\Delta,f_A}^{3}
=\ell^*(3\Delta)-6\ell^*(2\Delta)+15\ell^*(\Delta)
\]
\[
=238292-6(27281)+15(560)=83006,
\]
and
\[
\dim D_{\Gamma,f_A}^{2}
=\ell^*(2\Gamma)-5\ell^*(\Gamma).
\]
The exact facet enumeration gives
\[
\sum_\Gamma\ell^*(2\Gamma)
=12(1281)+30(79)+20(49)=18722.
\]
Together with \(\sum_\Gamma\ell^*(\Gamma)=632\), this yields
\[
\sum_\Gamma\dim D_{\Gamma,f_A}^{2}
=18722-5(632)=15562.
\]

A codimension-two face of the standard permutohedron is indexed by an ordered partition of \([6]\) into three nonempty blocks of sizes \((a,b,c)\); it is the product
\(\Pi_a\times\Pi_b\times\Pi_c\). Its relative-interior lattice count is
\[
\ell^*(F)=I_aI_bI_c.
\]
There are
\[
\frac{6!}{a!b!c!}
\]
ordered partitions of a fixed ordered size triple. Using
\((I_1,I_2,I_3,I_4,I_5,I_6)=(1,0,1,6,51,560)\), only the size pattern \((4,1,1)\) and its three placements contribute. There are 90 such faces, each with 6 relative-interior lattice points. Hence
\[
\#\{F:\operatorname{codim}F=2\}=540,
\qquad
\sum_{F\,\mathrm{codim}=2}\ell^*(F)=540.
\]

Taking the Euler characteristic of the exact resolution gives
\[
\dim R_{\mathrm{Int},f_A}^{3}
=83006-15562+540
=67984.
\]
Since \(\ell^*(3\Delta)=238292\), the relation-space rank is
\[
\operatorname{rank}_K U_{f_A,3}
=238292-67984=170308.
\]
This computes the exact rank without assuming that the displayed generators in Proposition 3.4 are independent. In particular, compared with the 182408 listed generators, the resolution accounts for 12100 dependencies.

### 3.4 Full Batyrev Jacobian degree two

For nondegenerate \(f_A\), the six logarithmic Jacobian generators form a regular sequence in the Cohen–Macaulay semigroup ring. Therefore
\[
\dim R_{f_A}^{2}
=|2\Delta\cap M|-6|\Delta\cap M|+\binom62
=62683-6(2932)+15=45106.
\]

## 4. Reproducibility and proof boundary

The degree-two facet contributions are also serialized one facet per row in
`data/q6_giesler_degree2_facet_resolution.csv`. The table records
\(\ell^*(\Gamma)\), \(\ell^*(2\Gamma)\), and
\(\dim D_{\Gamma,f_A}^{2}=\ell^*(2\Gamma)-5\ell^*(\Gamma)\)
for all 62 facets. Its regression test checks the five subset-size orbits,
the exact totals 632 and 15,562, and the final dimension 23,289:
`tests/test_q6_giesler_degree2_facet_resolution.py`.

This is a facet-resolution certificate, **not** an explicit basis of
\(R_{\mathrm{Int},f_A}^{2}\). Constructing a coefficient-level basis in
the universal field, or a certified rational specialization attaining the
generic rank, remains OPEN. The duality theorem gives an abstract dual basis
of degree five from any chosen degree-one basis, but explicit Laurent
representatives and the residue-pairing matrix remain OPEN.


Exact lattice enumeration and the face-product counts are implemented in:
- scripts/q6_permutohedral_batyrev_jacobian.py
- tests/test_q6_permutohedral_batyrev_jacobian.py

The degree-three rank is obtained from the exact resolution and integer face counts, not from numerical rank sampling. The theorem does not identify \(R_{\mathrm{Int},f_A}\) with the Q6 AHK Chow ring; that comparison remains a separate problem.

## References

- J. Giesler, *Jacobian rings and the infinitesimal Torelli Theorem*, arXiv:2601.17765v5 (2026), Proposition 3.4, especially the exact resolution following equation (14).
- V. V. Batyrev, *Variations of the mixed Hodge structure of affine hypersurfaces in algebraic tori* (1993), cited by Giesler for the Jacobian-ring Hilbert counts.
- V. V. Batyrev and D. A. Cox, *On the Hodge Structure of Projective Hypersurfaces in Toric Varieties* (1994), Theorem 4.8.
