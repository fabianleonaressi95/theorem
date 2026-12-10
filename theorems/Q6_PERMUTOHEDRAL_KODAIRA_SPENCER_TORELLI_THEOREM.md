# Q6 permutohedral Kodaira–Spencer and infinitesimal Torelli theorem

> The exact generic Batyrev Jacobian dimensions in degrees two and three are stated separately, with the corrected face-resolution proof, in [Q6 permutohedral Batyrev interior-Jacobian dimension theorem](Q6_PERMUTOHEDRAL_BATYREV_INTERIOR_JACOBIAN_DIMENSIONS.md).

**Status:** exact polytope hypotheses verified; application of Giesler's theorems is conditional only on choosing a nondegenerate Laurent polynomial with Newton polytope the standard permutohedron. No explicit coefficient vector, Jacobian-ring matrix, or AHK degree vector is claimed.

## 1. Lattice model

Let
\[
M=\{(m_1,\ldots,m_6)\in\mathbb Z^6:\sum_i m_i=0\},\qquad \operatorname{rank}M=5.
\]
In the affine lattice \(\sum_i x_i=15\), let
\[
\Pi_6=\operatorname{conv}\{\sigma(0,1,2,3,4,5):\sigma\in S_6\}.
\]
Translate by an integral point of that affine lattice to regard $\Pi_6$ as a lattice polytope in $M_\mathbb R$. Translation does not change its normal fan or the lattice-point counts used below.

For explicit inequalities and point witnesses we keep affine representatives with coordinate sum 15. Fix $b=(0,1,2,3,4,5)$ and write $\Delta:=\Pi_6-b\subset M_\mathbb R$. The corresponding points of $M$ are $x-b$. Thus every displayed affine representative $x$ is translated by $-b$ when used as a Laurent exponent; the degree-$k$ lattice points of the unshifted polytope lie in $kb+M$.

The normal fan of \(\Pi_6\) is the type-\(A_5\) braid fan. Its 62 rays are indexed by the nonempty proper subsets \(S\subsetneq[6]\), with primitive ray represented in \(\mathbb R^6/\mathbb R(1,\ldots,1)\) by \(\mathbf 1_S\). Its toric variety is the smooth five-dimensional permutohedral variety \(X_{\Pi_6}\).

This is the same toric variety identified in the Q6 full Hodge-12 AHK theorem from the simplification \(U_{6,6}\) of the full Q6 Hodge-12 matroid. The six-dimensional Q6 eigenspace and its coexact five-dimensional \(A_5\)-module are not being identified with the five-dimensional toric variety itself; the identification here is at the level of the braid fan and its toric Chow ring.

## 2. Fine-interior certificate

For every nonempty proper \(S\subset[6]\), with \(k=|S|\), the facet inequality of \(\Pi_6\) is
\[
\sum_{i\in S}x_i\geq \frac{k(k-1)}2.
\]
The Fine interior is therefore described by the shifted inequalities
\[
\sum_{i\in S}x_i\geq \frac{k(k-1)}2+1
\quad(\varnothing\ne S\subsetneq[6]).
\]

Set \(p=(1,1,2,3,4,4)\). It has coordinate sum 15. For \(k=1,\ldots,5\), the sums of its \(k\) smallest coordinates are respectively \(1,2,4,7,11\), strictly greater than \(0,1,3,6,10\), the corresponding minima on \(\Pi_6\). The complementary upper inequalities are strict as well. Hence \(p\) is an interior lattice point and \(F(\Pi_6)\ne\varnothing\).

More strongly, for each fixed subset \(S\) of cardinality \(k\), permute \(p\) so that its \(k\) smallest coordinates occupy \(S\). The resulting interior lattice point lies on the shifted hyperplane
\[
\sum_{i\in S}x_i=\frac{k(k-1)}2+1.
\]
Thus every one of the 62 facet normals belongs to the Fine support \(S_F(\Pi_6)\).

Giesler's canonical-closure criterion says that \(\Delta\) is canonically closed when all rays of its normal fan belong to \(S_F(\Delta)\). Consequently \(C(\Pi_6)=\Pi_6\).

In Giesler's minimal-model construction, the auxiliary simplicial fan has ray set $S_F(\Delta)$ and refines the normal fan of $\widetilde\Delta=C(\Delta)+F(\Delta)$. The 62 braid-fan rays are all contained in $S_F(\Pi_6)$, as proved above; this support set may contain additional rays, so we do not assert that the minimal-model fan equals the braid fan. The resulting ambient model $P$ has a toric birational morphism to $X_{\Pi_6}$. This distinction is retained in the automorphism argument below.

## 3. Interior points are not contained in a hyperplane

Giesler's 2026 infinitesimal-Torelli theorem requires, in addition to nondegeneracy and \(n\geq4\), that the interior lattice points of \(\Delta\) are not contained in an affine hyperplane.

The following six interior lattice points certify this condition:
\[
\begin{aligned}
p_0&=(1,1,2,3,4,4),&
p_1&=(1,1,2,4,3,4),\\
p_2&=(1,1,2,4,4,3),&
p_3&=(1,1,3,2,4,4),\\
p_4&=(1,2,1,3,4,4),&
p_5&=(2,1,1,3,4,4).
\end{aligned}
\]
Each is a permutation of \(p\), so the strict-inequality check in §2 applies. Taking differences from \(p_0\) gives
\[
D=\begin{pmatrix}
0&0&0&1&-1&0\\
0&0&0&1&0&-1\\
0&0&1&-1&0&0\\
0&1&-1&0&0&0\\
1&0&-1&0&0&0
\end{pmatrix}.
\]
The minor in the first five columns has determinant \(-1\). Hence \(\operatorname{rank}_{\mathbb Q}D=5\), and these six points affinely span the full five-dimensional affine lattice. In particular the interior lattice points are not contained in any affine hyperplane.

This is an exact unimodular witness, not a floating-point rank computation. The theorem only needs the six-point witness above.

## 4. Demazure roots: the connected automorphism group is the torus

For each braid-fan ray indexed by $S$, the pairing is
\[
\langle m,v_S\rangle=\sum_{i\in S}m_i.
\]
There are no Demazure roots for the braid fan. Indeed, if the exceptional subset $S$ had at least two elements, all singleton subsets would be nonexceptional, so every $m_i\geq0$, contradicting $\sum_i m_i=0$ and $\sum_{i\in S}m_i=-1$. Thus $S=\{i\}$, $m_i=-1$, and all other coordinates are nonnegative integers summing to 1. Exactly one coordinate $m_j$, $j\ne i$, is 1. Since there is a third index $k\notin\{i,j\}$, the subset $\{i,k\}$ is nonexceptional but has sum $-1$, a contradiction.

The Giesler fan $\Sigma$ contains all 62 braid-fan rays. Any Demazure root for $\Sigma$ would have to satisfy the root inequalities on those rays. If its exceptional ray were one of them, the preceding contradiction applies. If its exceptional ray were an additional ray, all 62 braid-fan rays would be nonexceptional; their singleton inequalities give $m_i\geq0$ for every $i$, and $\sum_i m_i=0$ forces $m=0$, also impossible. Hence $\Sigma$ has no Demazure roots and
\[
\operatorname{Lie}\operatorname{Aut}(P)=\operatorname{Lie}(T),\qquad \dim T=5.
\]

## 5. Kodaira–Spencer conclusion (Giesler 2022)

Let
\[
f=\sum_{m\in\Delta\cap M}a_my^m
\]
be a nondegenerate Laurent polynomial with Newton polytope exactly \(\Pi_6\), and let \(Y_f\) be its closure in the Giesler minimal toric model. Since \(n=5\) and \(\ell^*(\Pi_6)>0\), Theorem 1.1 / Theorem 6.1 of Giesler applies:
\[
\ker(\kappa_{P,f})\cong\operatorname{Lie}\operatorname{Aut}(P).
\]
By §§2–4, the Giesler fan contains all braid-fan rays and has no Demazure roots, so there are no Demazure-root summands. Hence
\[
\boxed{\dim\ker(\kappa_{P,f})=5,\qquad
\ker(\kappa_{P,f})=\operatorname{Lie}(T)\cdot f.}
\]
Equivalently, the only first-order polynomial variations killed by the Kodaira–Spencer map are the five logarithmic torus directions. There are no additional root-automorphism directions.

This is a statement about the kernel, not a computation of the full image or cokernel. In dimension five the older paper also gives the exact sequence
\[
0\longrightarrow\operatorname{Im}\kappa_{P,f}
\longrightarrow\operatorname{Ext}^1_{\mathcal O_Y}(\Omega_Y^1,\mathcal O_Y)
\longrightarrow\operatorname{Ext}^1_{\mathcal O_P}(\Omega_P^1,\mathcal O_P)
\longrightarrow0.
\]
It separates hypersurface-induced deformations from ambient toric deformations.

## 6. Infinitesimal Torelli conclusion (Giesler 2026)

Theorem 11.1 of Giesler's *Jacobian rings and the infinitesimal Torelli Theorem* applies to an \(n\)-dimensional lattice polytope with \(n\geq4\), provided its interior lattice points are not contained in a hyperplane and \(f\) is nondegenerate. Sections 3 and 5 verify the polytope hypotheses for \(n=5\). Therefore, for every such \(f\), after the functorial toric resolution specified in the theorem (the identity if the ambient model is already smooth), the smooth birational model \(Y\) satisfies
\[
\boxed{
\Phi_f:H^1(Y,T_Y)\longrightarrow
\bigoplus_p\operatorname{Hom}\!\left(
H^{4-p}(Y,\Omega_Y^p),
H^{5-p}(Y,\Omega_Y^{p-1})
\right)
\text{ is injective}.}
\]
Thus the full infinitesimal deformation space is detected by the differential of the period map. In particular, after quotienting the coefficient space by its five-dimensional torus orbit, the induced hypersurface deformations are Torelli-detectable.

The 2026 paper's mechanism is not the AHK Chow ring: it uses Batyrev's Jacobian ring and interior module \(R_{\mathrm{Int},f}\), identifies the relevant mixed-Hodge pieces with graded components of that module, and factors the period-map differential through the Kodaira–Spencer map and cup-product/contraction maps. It also treats the part of \(H^1(Y,T_Y)\) arising from ambient deformations, i.e. the cokernel of \(\kappa_{P,f}\), which is precisely what the 2022 paper leaves as a separate issue in dimensions \(n\geq4\).


### Consequence from Giesler's 2021 Fine-interior paper

The six affinely independent points in §3 lie in the Fine interior, so
\[
\dim F(\Pi_6)=5.
\]
Giesler's 2021 plurigenera theorem therefore places this hypersurface in the full-dimensional Fine-interior case. Its minimal model has Kodaira dimension
\[
\kappa(Y)=5-1=4,
\]
and, for every integer $m\geq1$,
\[
P_m(Y)=h^0(Y,mK_Y)
=\ell(mF(\Pi_6))-\ell^*((m-1)F(\Pi_6)),
\]
where $\ell$ counts lattice points and $\ell^*$ counts relative-interior lattice points. The canonical volume is
\[
K_Y^4=\operatorname{Vol}_{\mathbb Z}(F(\Pi_6))
+\sum_{Q\text{ facet of }F(\Pi_6)}
\operatorname{Vol}_{\mathbb Z}(Q).
\]
These are exact combinatorial formulae, not numerical evaluations: the rational Fine interior and its facet volumes have not yet been enumerated. This is a useful independent invariant of the same toric hypersurface, but it is not the AHK degree functional.

## 7. Exact boundary with the Q6–AHK calculation

The established Q6–AHK result identifies
\[
A^\ast(M_{12}^{\mathrm{full}})\cong A^\ast(X_{\Pi_6})
\]
with Hilbert vector \((1,57,302,302,57,1)\) and top degree five. The present application supplies a compatible toric hypersurface and a Torelli theorem in the same ambient permutohedral geometry.

It does **not** calculate the degree-five spline functional, the rational Chow vector \(t\), the Gram matrix \(G\), or \(c=G^{-1}t\). Nor does it identify Giesler's Jacobian ring \(R_{\mathrm{Int},f}\) with the matroid Chow ring. Those would require an additional comparison theorem (including a specified \(f\), a map of graded algebras, and compatibility of the degree/pairing). No such identification is asserted here.

## 8. Universal generic Laurent polynomial and first Jacobian layer

The affine lattice representative is fixed by \(b=(0,1,2,3,4,5)\). The lattice points of the permutohedron are exactly the integer vectors
\[
\mathcal P=\left\{x\in\{0,\ldots,5\}^6:
\sum_i x_i=15,\quad
\sum_{j=1}^k x_{(j)}\geq\frac{k(k-1)}2\ (1\leq k\leq5)
\right\},
\]
where \(x_{(1)}\leq\cdots\leq x_{(6)}\). Exact enumeration gives
\[
|\mathcal P|=2932,\qquad
|\operatorname{Int}(\Pi_6)\cap(b+M)|=560.
\]

Introduce 2932 algebraically independent indeterminates \(A_x\), one for each \(x\in\mathcal P\), and set
\[
K=\mathbb Q(A_x:x\in\mathcal P),\qquad
f_A(y)=\sum_{x\in\mathcal P} A_x
y_1^{x_1-b_1}\cdots y_5^{x_5-b_5}.
\]
This is an exact universal generic polynomial over the rational function field \(K\), with Newton polytope exactly \(\Pi_6\). It is not a claimed rational numerical specialization. Nondegeneracy is an open algebraic condition on the coefficient space; the generic point of the full coefficient space lies in the nondegenerate locus \(U_{\mathrm{reg}}(\Pi_6)\). Thus \(f_A\) is a valid generic input for Giesler's theorem over \(K\).

For the Batyrev ring use \(F_0=x_0f_A\) and the five logarithmic derivatives
\[
F_j=x_0\left(y_j\frac{\partial f_A}{\partial y_j}\right)
=x_0\sum_{x\in\mathcal P}A_x(x_j-b_j)y^{x-b},
\quad j=1,\ldots,5.
\]
The degree-one part \(S_{\Pi_6}^1\) has the 2932 monomials \(x_0y^{x-b}\). The six Jacobian generators \(F_0,\ldots,F_5\) are linearly independent over \(K\): a linear relation would give an affine-linear function on the support \(\mathcal P-b\) vanishing identically, but that support affinely spans \(M_\mathbb R\). An explicit unimodular witness is \(b\) together with its five adjacent transpositions; the \(5\times5\) difference matrix in the first five coordinates has determinant \(+1\). Consequently
\[
\boxed{\dim_K R_{f_A}^1=2932-6=2926.}
\]
By the definition of the interior module, its first graded piece is independent of \(f\):
\[
\boxed{\dim_K R_{\mathrm{Int},f_A}^1=560.}
\]

The following 62 expressions are the repository's affine facet-slack family; they are **not** the additional Laurent polynomials \(w_{-\alpha}(f)\) in Giesler's Corollary 8.4. For each nonempty proper subset \(S\subset[6]\), put \(k=|S|\). Then
\[
g_S(f_A)=x_0\sum_{x\in\mathcal P}
A_x\left(\sum_{i\in S}x_i-\frac{k(k-1)}2\right)y^{x-b}.
\]
Every coefficient is an integer multiple of one \(A_x\); the multiplier is nonnegative on \(\mathcal P\), and it vanishes precisely on the lattice points of the corresponding facet.

These expressions satisfy the exact identity
\[
g_S(f_A)=
\left(\sum_{i\in S}b_i-\frac{k(k-1)}2\right)F_0+
\sum_{j=1}^5(\mathbf1_{j\in S}-\mathbf1_{6\in S})F_j,
\]
where \(F_0=x_0f_A\) and \(F_j=x_0y_j\partial f_A/\partial y_j\). Hence their span is contained in the six-dimensional span of \(F_0,\ldots,F_5\); modulo the scalar direction \(\mathbb C f_A\), they lie in the five torus logarithmic-derivative directions. They are not 62 independent Giesler kernel generators and are not an AHK divisor-to-Jacobian map.

Giesler's actual additional kernel vectors are
\[
w_{-\alpha}(f_A)=
\sum_{m\in C(\Pi_6)\cap M}
\operatorname{ht}_{-\alpha}(m)A_m y^{m-\alpha},
\qquad \alpha\in R(N,\Sigma_{C(\Pi_6)}),
\]
with the height function and root set defined in his §8. The Q6 fan audit proves that this Demazure-root set is empty. Thus the Giesler 2022 kernel on this minimal model has only the five torus logarithmic directions, in agreement with the five-dimensional torus Lie algebra. See the exact facet-span audit in the companion theorem Q6_GIESLER_AHK_DEGREE1_OBSTRUCTION.md.

The executable Batyrev dimension audit is scripts/q6_permutohedral_batyrev_jacobian.py; its regression tests are tests/test_q6_permutohedral_batyrev_jacobian.py. The separate facet-span audit is scripts/q6_giesler_ahk_degree1_obstruction.py, with regression test tests/test_q6_giesler_ahk_degree1_obstruction.py. Both use exact integer/rational arithmetic, not floating-point rank estimates.

**Boundary:** the companion dimension card now computes \(R_{\mathrm{Int},f_A}^{2}\), \(R_{\mathrm{Int},f_A}^{3}\), and the degree-three relation rank exactly over the universal coefficient field. It does not yet provide a rational coefficient specialization with an explicit discriminant certificate, explicit period-map matrices, or an identification with the AHK Chow ring.


## 9. Second interior Jacobian layer: corrected exact degree-two dimension

Giesler's degree-two exact sequence is
\[
0\longrightarrow\bigoplus_{\Gamma\text{ facet}}L^*(\Gamma)
\longrightarrow D_{\Delta,f_A}^{2}
\longrightarrow R_{\mathrm{Int},f_A}^{2}
\longrightarrow0,
\]
where
\[
D_{\Delta,f_A}^{2}
=L^*(2\Delta)/(F_0,\ldots,F_5)L^*(\Delta).
\]
The degree-two regular-sequence count gives
\[
\dim D_{\Delta,f_A}^{2}=27281-6(560)=23921.
\]
A facet of type \(|S|=k\) is the product \(\Pi_k\times\Pi_{6-k}\). The relative-interior lattice counts of the standard permutohedra are
\[
(I_1,I_2,I_3,I_4,I_5,I_6)
=(1,0,1,6,51,560).
\]
Consequently
\[
\sum_{\Gamma\text{ facet}}\ell^*(\Gamma)
=12(51)+20(1)=632,
\]
and
\[
\boxed{\dim_KR_{\mathrm{Int},f_A}^{2}=23921-632=23289.}
\]

**Correction.** The former value 5199 is withdrawn. It resulted from inserting the relative-interior counts of the *doubled* facets \(2\Gamma\) into the degree-two sequence. Those doubled-facet counts belong to the degree-three face-resolution computation, not the degree-two formula.

## 10. Full Batyrev degree two and exact third interior layer

### 10.1 Full Jacobian ring in degree two

For a \(\Delta\)-nondegenerate Laurent polynomial, the six homogeneous logarithmic derivatives form a regular sequence in the Cohen–Macaulay semigroup ring. Hence
\[
H_{R_{f_A}}(t)=H_{S_\Delta}(t)(1-t)^6.
\]
Using
\[
|\Delta\cap M|=2932,\qquad |2\Delta\cap M|=62683,
\]
we obtain
\[
\boxed{\dim_KR_{f_A}^{2}
=62683-6(2932)+15=45106.}
\]

### 10.2 Exact face resolution in degree three

For \(k=3\), Giesler's resolution (Remark 3.6, following Proposition 3.4) is
\[
\bigoplus_{F\,\mathrm{codim}=2}D_{F,f_A}^{1}
\longrightarrow
\bigoplus_{\Gamma\,\mathrm{facet}}D_{\Gamma,f_A}^{2}
\longrightarrow D_{\Delta,f_A}^{3}
\longrightarrow R_{\mathrm{Int},f_A}^{3}\longrightarrow0.
\]
The ambient term has dimension
\[
\dim D_{\Delta,f_A}^{3}
=238292-6(27281)+15(560)=83006.
\]
For each 4-dimensional facet,
\[
\dim D_{\Gamma,f_A}^{2}
=\ell^*(2\Gamma)-5\ell^*(\Gamma).
\]
The exact doubled-facet enumeration gives
\[
\sum_\Gamma\ell^*(2\Gamma)
=12(1281)+30(79)+20(49)=18722,
\]
while the undoubled facet count is 632. Thus
\[
\sum_\Gamma\dim D_{\Gamma,f_A}^{2}
=18722-5(632)=15562.
\]

A codimension-two face is a product \(\Pi_a\times\Pi_b\times\Pi_c\), indexed by an ordered partition of \([6]\) into three nonempty blocks. Its relative-interior count is \(I_aI_bI_c\). Only block sizes \((4,1,1)\) and their three placements contribute: there are 90 such faces, each with 6 relative-interior lattice points. Therefore
\[
\#\{F:\operatorname{codim}F=2\}=540,
\qquad
\sum_{F\,\mathrm{codim}=2}\ell^*(F)=540.
\]
Taking the Euler characteristic of the exact resolution,
\[
\boxed{\dim_KR_{\mathrm{Int},f_A}^{3}
=83006-15562+540=67984.}
\]
Since \(\ell^*(3\Delta)=238292\), the degree-three relation space has exact rank
\[
\boxed{\operatorname{rank}_K U_{f_A,3}=238292-67984=170308.}
\]
The 182408 displayed generators therefore have 12100 independent linear dependencies. This is obtained from the exact face resolution, not by assuming generator independence or by numerical rank sampling.

## 11. Proof status and remaining programme

**Proved exactly over the universal coefficient field:** the support counts 2932 and 560; the degree-one dimensions 2926 and 560; the corrected interior degree-two dimension 23289; the full Batyrev degree-two dimension 45106; the interior degree-three dimension 67984; and the exact degree-three relation rank 170308.

**Generic input:** \(f_A\) has 2932 algebraically independent coefficients over \(K=\mathbb Q(A_x)\). The result is a generic-function-field theorem, not a rational numerical specialization.

**Still separate tasks:** an explicit rational specialization with a nondegeneracy certificate; explicit Kodaira–Spencer and period-map matrices; higher interior-module pieces; and a genuine comparison with the Q6 AHK Chow ring and its degree map. The dimensions computed here do not by themselves identify the interior Jacobian module with the AHK Chow ring.
